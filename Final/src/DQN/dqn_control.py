"""DQN training scaffold and policy interface for the satellite simulation."""

import random
import math
import hashlib
from dataclasses import asdict
from pathlib import Path
from collections import deque, namedtuple
import numpy as np
import torch
import torch.nn as nn
import torch.nn.functional as F
import torch.optim as optim

from .satellite_environment import observation_vector, SatelliteEnv, EVENT_TYPES
from .actions import action_mask, ACTIONS_RTN_M_S
from . import actions as action_settings
from . import satellite_environment
from . import orbit_bounding, orbit_control
import propagator
import scenario
import state



# Initialize
SEED = 42

def set_seed(seed=SEED):
    random.seed(seed)
    np.random.seed(seed)
    torch.manual_seed(seed)




# define a NN that maps batches of states to one Q val per action
class QNetwork(nn.Module):
    def __init__(self, state_dim, action_dim, hidden_dim=64):
        super().__init__()
        self.net = nn.Sequential(
            nn.Linear(state_dim, hidden_dim),
            nn.ReLU(),
            nn.Linear(hidden_dim, hidden_dim),
            nn.ReLU(),
            nn.Linear(hidden_dim, action_dim)
        )

    def forward(self, x):
        return self.net(x)



# Replay Buffer
Transition = namedtuple(
    "Transition", ["state", "action", "reward", "next_state", "terminated"]
)

class ReplayBuffer:
    def __init__(self, capacity):
        self.buffer = deque(maxlen=capacity)

    def push(self, state, action, reward, next_state, terminated):
        self.buffer.append(Transition(
            state, 
            action, 
            reward, 
            next_state, 
            terminated
            ))

    def sample(self, batch_size):
        sampled_list = random.sample(self.buffer, k=batch_size)

        States, Actions, Rewards, Next_states, Terminates = zip(*sampled_list)

        return States, Actions, Rewards, Next_states, Terminates


    def __len__(self):
        return len(self.buffer)



def choose_action(
        observations,
        actions_rtn_m_s,
        policy=None,
        epsilon=0.0,
        device=None,
        mask=None,
        ):
    """
    Choose an allowed action with epsilon-greedy selection.

    In:
        observations (dict | array) - event observation or state vector
        actions_rtn_m_s (tuple) - configured RTN action vectors [m/s]
        policy (nn.Module | None) - PyTorch Q-network; None selects coast
        epsilon (float) - probability of a random valid action [0, 1]
        device (torch.device | None) - network device; inferred if omitted
        mask (array | None) - valid actions; required for a state vector
    Out:
        action_index (int) - selected index into actions_rtn_m_s
    """

    # Validate before starting
    if not np.isfinite(epsilon) or not 0.0 <= epsilon <= 1.0:
        raise ValueError("epsilon must be between 0 and 1")

    # Define the actions allowed based on the event
    if isinstance(observations, dict):
        allowed_actions = action_mask(observations["event_type"], actions_rtn_m_s)
        state = observation_vector(observations)
    else:
        if mask is None:
            raise ValueError("mask is needed for the action decision")
        allowed_actions = np.asarray(mask, dtype=bool)
        state = np.asarray(observations, dtype=np.float32)

    if allowed_actions.shape != (len(actions_rtn_m_s),) or not np.any(allowed_actions):
        raise ValueError("no available actions")

    # Standalone simulations without a policy continue to coast.
    if policy is None:
        if epsilon != 0.0:
            raise ValueError("A Q-network is required for epsilon-greedy selection")
        for index, action in enumerate(actions_rtn_m_s):
            if allowed_actions[index] and np.all(np.asarray(action) == 0):
                return index
        
        raise ValueError("A valid coast action is required when no policy is set")

    # Exploration chooses only from actions allowed at this event.
    valid_indices = np.flatnonzero(allowed_actions)
    if epsilon > 0.0 and np.random.rand() < epsilon:
        return int(random.choice(valid_indices))

    # Exploitation selects the largest Q-value among the valid actions.
    if device is None:
        try:
            device = next(policy.parameters()).device
        except StopIteration:
            device = torch.device("cpu")

    with torch.no_grad():
        state_tensor = torch.as_tensor(state, dtype=torch.float32, device=device)
        q_values = policy(state_tensor.unsqueeze(0))

        if q_values.shape != (1, len(actions_rtn_m_s)):
            raise ValueError("Q-network must output one value per configured action")
        
        mask_tensor = torch.as_tensor(allowed_actions, dtype=torch.bool, device=q_values.device)
        valid_q_values = q_values[0].masked_fill(~mask_tensor, -torch.inf)
       
        return int(valid_q_values.argmax().item())



def compute_dqn_targets(rewards, next_states, terminated, target_net, gamma,
                        actions_rtn_m_s=ACTIONS_RTN_M_S):
    """
    Calculate DQN targets using valid actions at each next event.

    In:
        rewards (tensor) - rewards [batch, 1]
        next_states (tensor) - raw next observations [batch, state_dim]
        terminated (tensor) - true termination flags [batch, 1]
        target_net (nn.Module) - network used to calculate target Q values
        gamma (float) - discount factor per event
        actions_rtn_m_s (tuple) - configured RTN actions [m/s]
    Out:
        targets (tensor) - detached target values [batch, 1]
    """
    with torch.no_grad():
        targets = rewards.clone()
        continuing = terminated.reshape(-1) == 0

        # Terminal transitions do not have a next action to bootstrap from.
        if torch.any(continuing):
            continuing_states = next_states[continuing]
            event_indices = continuing_states[:, -1].cpu().numpy()
            masks = []
            for event_index in event_indices:
                if (not np.isfinite(event_index) or event_index != int(event_index)
                        or not 0 <= int(event_index) < len(EVENT_TYPES)):
                    raise ValueError("Invalid event index in next observation")
                masks.append(action_mask(EVENT_TYPES[int(event_index)], actions_rtn_m_s))

            q_values = target_net(continuing_states)
            if q_values.shape != (len(masks), len(actions_rtn_m_s)):
                raise ValueError("Target network output must match the action list")
            valid_actions = torch.as_tensor(
                np.asarray(masks), dtype=torch.bool, device=q_values.device
                )
            valid_q_values = q_values.masked_fill(~valid_actions, -torch.inf)
            best_next = valid_q_values.max(dim=1, keepdim=True).values
            targets[continuing] += gamma * best_next

        return targets


def optimize_model(
        online_net,
        target_net,
        replay,
        optimizer,
        batch_size,
        gamma,
        device,
        actions_rtn_m_s=ACTIONS_RTN_M_S,
        ):
    """
    Update the online network once using a random replay batch.

    In:
        online_net (nn.Module) - network being trained
        target_net (nn.Module) - network used to calculate targets
        replay (ReplayBuffer) - stored satellite transitions
        optimizer (torch optimizer) - updates the online network
        batch_size (int) - number of transitions per update
        gamma (float) - discount factor per event
        device (torch.device) - device for tensors and networks
        actions_rtn_m_s (tuple) - configured RTN actions [m/s]
    Out:
        loss (float | None) - Huber loss, or None if replay is too small
    """
    if len(replay) < batch_size:
        return None

    states, actions, rewards, next_states, terminated = replay.sample(batch_size)
    states_tensor = torch.as_tensor(np.asarray(states), dtype=torch.float32, device=device)
    actions_tensor = torch.as_tensor(actions, dtype=torch.long, device=device).unsqueeze(1)
    rewards_tensor = torch.as_tensor(rewards, dtype=torch.float32, device=device).unsqueeze(1)
    next_states_tensor = torch.as_tensor(np.asarray(next_states), dtype=torch.float32, device=device)
    terminated_tensor = torch.as_tensor(terminated, dtype=torch.float32, device=device).unsqueeze(1)

    # Select the online-network Q value for each action that was taken.
    predicted = online_net(states_tensor).gather(1, actions_tensor)
    targets = compute_dqn_targets(
        rewards_tensor,
        next_states_tensor,
        terminated_tensor,
        target_net,
        gamma,
        actions_rtn_m_s,
        )

    # Huber loss and gradient clipping follow the Lab 3 update.
    loss = F.smooth_l1_loss(predicted, targets)
    optimizer.zero_grad()
    loss.backward()
    torch.nn.utils.clip_grad_norm_(online_net.parameters(), max_norm=10.0)
    optimizer.step()

    return loss.item()



def evaluate_policy(online_net, run_config, control_config, initial_maneuver,
                    seed, max_steps_per_episode, device):
    """
    Evaluate the current network without exploration or training updates.

    In:
        online_net (nn.Module) - current PyTorch policy
        run_config (RunConfig) - orbit, forces, and duration [s]
        control_config (OrbitControlConfig) - actions and box settings
        initial_maneuver (sequence | None) - initial RTN disturbance [m/s]
        seed (int) - seed passed to reset
        max_steps_per_episode (int) - maximum decisions
        device (torch.device) - network device
    Out:
        metrics (dict) - survival time, decisions, failure axes, delta-v,
            reward, and reason for ending
    """
    env = SatelliteEnv(run_config, control_config)
    observation, info = env.reset(initial_maneuver, seed=seed)
    first_event_time_s = info["time_s"]
    episode_return = 0.0
    terminated = False
    truncated = False
    was_training = online_net.training
    online_net.eval()

    try:
        for decision in range(max_steps_per_episode):
            action = choose_action(
                observation,
                env.action_list,
                policy=online_net,
                epsilon=0.0,
                device=device,
                mask=info["action_mask"],
                )
            observation, reward, terminated, truncated, info = env.step(action)
            episode_return += reward
            if terminated or truncated:
                break
    finally:
        online_net.train(was_training)

    failure_axes = []
    if terminated:
        error = np.asarray(info["observations"]["position_error_rtn_m"])
        box = np.asarray(info["observations"]["box_half_width_rtn_m"])
        failure_axes = [axis for axis, outside in zip(("R", "T", "N"), np.abs(error) > box)
                        if outside]

    if terminated:
        end_reason = "box violation"
    elif truncated:
        end_reason = "time limit"
    else:
        end_reason = "decision limit"

    return {
        "survival_time_s": float(info["time_s"]),
        "first_event_time_s": float(first_event_time_s),
        "decisions": decision + 1,
        "failure_axes": failure_axes,
        "total_delta_v_m_s": float(info["total_delta_v_m_s"]),
        "return": float(episode_return),
        "end_reason": end_reason,
        "event_type": info["event_type"],
        "at_event": bool(info["at_event"]),
    }


def train_dqn(
        run_config,
        control_config,
        initial_maneuver=None,
        seed=SEED,
        num_episodes=200,
        max_steps_per_episode=500,
        hidden_dim=64,
        learning_rate=1e-3,
        replay_capacity=20_000,
        gamma=0.99,
        batch_size=64,
        warmup_steps=500,
        target_update_steps=250,
        epsilon_start=1.0,
        epsilon_end=0.05,
        epsilon_decay_steps=8_000,
        evaluation_interval_episodes=25,
        device=None,
        checkpoint_path=None,
        resume_path=None,
        checkpoint_interval_episodes=100,
        ):
    """
    Train the satellite DQN using event-to-event transitions.

    In:
        run_config (RunConfig) - orbit, forces, and episode duration [s]
        control_config (OrbitControlConfig) - events, actions, and box [km]
        initial_maneuver (sequence | None) - initial RTN delta-v [m/s]
        seed (int) - random seed for exploration and network initialization
        num_episodes (int) - number of training episodes
        max_steps_per_episode (int) - maximum decisions in each episode
        hidden_dim (int) - width of the Q-network hidden layers
        learning_rate (float) - Adam learning rate
        replay_capacity (int) - maximum number of stored transitions
        gamma (float) - discount factor per event
        batch_size (int) - replay transitions per optimization update
        warmup_steps (int) - steps before starting optimization
        target_update_steps (int) - steps between target-network copies
        epsilon_start, epsilon_end (float) - exploration limits [0, 1]
        epsilon_decay_steps (float) - exponential exploration decay scale
        evaluation_interval_episodes (int) - episodes between greedy evaluations
        device (str | torch.device | None) - training device, or automatic
        checkpoint_path (str | Path | None) - save full training state here
        resume_path (str | Path | None) - resume a trusted full checkpoint
        checkpoint_interval_episodes (int) - episodes between checkpoint saves
    Out:
        online_net (QNetwork) - trained online network
        episode_returns (list[float]) - total reward for each episode
        losses (list[float]) - optimizer losses for each update
        evaluations (list[dict]) - greedy evaluation results
    """
    if num_episodes <= 0 or max_steps_per_episode <= 0 or hidden_dim <= 0:
        raise ValueError("Episode count, step limit, and hidden width must be positive")
    if batch_size <= 0 or replay_capacity < batch_size or warmup_steps < 0:
        raise ValueError("Replay capacity must cover a positive batch size; warmup must be nonnegative")
    if target_update_steps <= 0 or epsilon_decay_steps <= 0 or learning_rate <= 0 or evaluation_interval_episodes <= 0 or checkpoint_interval_episodes <= 0:
        raise ValueError("Update interval, epsilon decay, and learning rate must be positive")
    if not 0 <= gamma <= 1 or not 0 <= epsilon_end <= epsilon_start <= 1:
        raise ValueError("Gamma and epsilon limits must be between 0 and 1")

    set_seed(seed)
    if device is None:
        device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    else:
        device = torch.device(device)

    # Reset once to obtain the observation and action dimensions.
    env = SatelliteEnv(run_config, control_config)
    observation, info = env.reset(initial_maneuver, seed=seed)
    state_dim = observation.shape[0]
    action_dim = len(env.action_list)
    print(f"State dim: {state_dim}")
    print(f"Action dim: {action_dim}")
        

    online_net = QNetwork(state_dim, action_dim, hidden_dim=hidden_dim).to(device)
    target_net = QNetwork(state_dim, action_dim, hidden_dim=hidden_dim).to(device)
    target_net.load_state_dict(online_net.state_dict())
    target_net.eval()

    replay = ReplayBuffer(capacity=replay_capacity)
    optimizer = optim.Adam(online_net.parameters(), lr=learning_rate)
    episode_returns = []
    losses = []
    evaluations = []
    total_steps = 0
    completed_episodes = 0

    # Resume only with the same environment, action order, reward and scaling.
    # Code fingerprints prevent mixing replay with changed observation/reward code.
    code_files = (
        __file__, satellite_environment.__file__, action_settings.__file__,
        orbit_bounding.__file__, orbit_control.__file__, propagator.__file__,
        scenario.__file__, state.__file__,
        )
    environment_hash = hashlib.sha256(
        b"".join(Path(filename).read_bytes() for filename in code_files)
        ).hexdigest()
    settings = {
        "run_config": asdict(run_config),
        "control_config": asdict(control_config),
        "initial_maneuver": None if initial_maneuver is None else tuple(initial_maneuver),
        "seed": seed,
        "max_steps_per_episode": max_steps_per_episode,
        "hidden_dim": hidden_dim,
        "learning_rate": learning_rate,
        "replay_capacity": replay_capacity,
        "gamma": gamma,
        "batch_size": batch_size,
        "warmup_steps": warmup_steps,
        "target_update_steps": target_update_steps,
        "epsilon_start": epsilon_start,
        "epsilon_end": epsilon_end,
        "epsilon_decay_steps": epsilon_decay_steps,
        "evaluation_interval_episodes": evaluation_interval_episodes,
        "device_type": device.type,
        "environment_hash": environment_hash,
        }

    if resume_path is not None:
        # Full checkpoints contain Python objects; only load trusted files.
        checkpoint = torch.load(resume_path, map_location="cpu", weights_only=False)
        if not isinstance(checkpoint, dict) or checkpoint.get("format") != "satellite_dqn_checkpoint_v1":
            raise ValueError("Expected a full training checkpoint, not model weights")
        if checkpoint["settings"] != settings:
            raise ValueError("Checkpoint settings or environment code differ from this run")

        online_net.load_state_dict(checkpoint["online_net"])
        target_net.load_state_dict(checkpoint["target_net"])
        optimizer.load_state_dict(checkpoint["optimizer"])
        replay.buffer.extend(Transition(*item) for item in checkpoint["replay"])
        episode_returns = checkpoint["episode_returns"]
        losses = checkpoint["losses"]
        evaluations = checkpoint["evaluations"]
        completed_episodes = checkpoint["completed_episodes"]
        total_steps = checkpoint["total_steps"]
        random.setstate(checkpoint["python_random_state"])
        np.random.set_state(checkpoint["numpy_random_state"])
        torch.set_rng_state(checkpoint["torch_random_state"])
        if device.type == "cuda":
            torch.cuda.set_rng_state_all(checkpoint["cuda_random_states"])
        print(f"Resuming after {completed_episodes} episodes and {total_steps} decisions.")

    for episode in range(completed_episodes, completed_episodes + num_episodes):
        # Reuse the first reset; subsequent episodes reset the same environment.
        if episode > 0:
            observation, info = env.reset(initial_maneuver, seed=seed + episode)
        episode_return = 0.0

        for step in range(max_steps_per_episode):
            epsilon = epsilon_end + (epsilon_start - epsilon_end) * math.exp(
                -total_steps / epsilon_decay_steps
                )
            action = choose_action(
                observation,
                env.action_list,
                policy=online_net,
                epsilon=epsilon,
                device=device,
                mask=info["action_mask"],
                )
            next_observation, reward, terminated, truncated, next_info = env.step(action)

            # Only a true termination masks the next-state target. A time or
            # decision limit ends the rollout but keeps the bootstrap target.
            replay.push(observation, action, reward, next_observation, terminated)
            observation = next_observation
            info = next_info
            episode_return += reward
            total_steps += 1

            if total_steps >= warmup_steps:
                loss = optimize_model(
                    online_net,
                    target_net,
                    replay,
                    optimizer,
                    batch_size,
                    gamma,
                    device,
                    env.action_list,
                    )
                if loss is not None:
                    losses.append(loss)

            if total_steps % target_update_steps == 0:
                target_net.load_state_dict(online_net.state_dict())

            if terminated or truncated:
                break

        episode_returns.append(episode_return)
        if ((episode + 1) % evaluation_interval_episodes == 0
                or episode + 1 == completed_episodes + num_episodes):
            metrics = evaluate_policy(
                online_net, run_config, control_config, initial_maneuver,
                seed, max_steps_per_episode, device,
                )
            metrics["episode"] = episode + 1
            metrics["training_steps"] = total_steps
            evaluations.append(metrics)
            print(
                f"Greedy evaluation after episode {episode + 1}: "
                f"{metrics['survival_time_s']:.1f} s, {metrics['decisions']} decisions, "
                f"{metrics['end_reason']}, axes={metrics['failure_axes']}, "
                f"delta-v={metrics['total_delta_v_m_s']:.3f} m/s"
                )

        # Save only at episode boundaries, so resume starts with a fresh reset.
        if checkpoint_path is not None and (
                (episode + 1) % checkpoint_interval_episodes == 0
                or episode + 1 == completed_episodes + num_episodes):
            checkpoint = {
                "format": "satellite_dqn_checkpoint_v1",
                "settings": settings,
                "online_net": online_net.state_dict(),
                "target_net": target_net.state_dict(),
                "optimizer": optimizer.state_dict(),
                "replay": list(replay.buffer),
                "episode_returns": episode_returns,
                "losses": losses,
                "evaluations": evaluations,
                "completed_episodes": episode + 1,
                "total_steps": total_steps,
                "python_random_state": random.getstate(),
                "numpy_random_state": np.random.get_state(),
                "torch_random_state": torch.get_rng_state(),
                "cuda_random_states": torch.cuda.get_rng_state_all() if device.type == "cuda" else None,
                }
            checkpoint_file = Path(checkpoint_path)
            checkpoint_file.parent.mkdir(parents=True, exist_ok=True)
            temporary_file = checkpoint_file.with_name(checkpoint_file.name + ".tmp")
            torch.save(checkpoint, temporary_file)
            temporary_file.replace(checkpoint_file)
        if (episode + 1) % 100 == 0:
            recent_mean = np.mean(episode_returns[-25:])
            print(
                f"Episode {episode + 1:3d} out of {num_episodes}, "
                f"mean return over last 25 = {recent_mean:6.1f}, "
                f"epsilon = {epsilon:.3f}"
                )

    return online_net, episode_returns, losses, evaluations
