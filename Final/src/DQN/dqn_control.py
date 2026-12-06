"""DQN training scaffold and policy interface for the satellite simulation."""

import numpy as np

from .satellite_environment import observation_vector


def choose_action(observations, actions_rtn_m_s, policy=None):
    """Existing standalone-run policy interface; coast when no policy is set.

    A future Lab 3 PyTorch Q-network needs a greedy-action adapter here; the
    current optional policy interface expects a predict method.
    """
    if policy is None:
        for index, action in enumerate(actions_rtn_m_s):
            if np.all(np.asarray(action) == 0):
                return index
        raise ValueError("A zero-delta-v action is required when no policy is set")
    action, _ = policy.predict(observation_vector(observations), deterministic=True)
    return int(np.asarray(action).reshape(-1)[0])


def train_dqn():
    # 1. Create SatelliteEnv with the run and control settings.
    # 2. Create the Lab 3 Q-network, target network, replay buffer, and optimizer.
    # 3. For each episode, call env.reset() to get the initial observation.
    # 4. Until the episode ends:
    #    - Choose an action using epsilon-greedy selection.
    #    - Call env.step(action) for next_observation, reward, terminated,
    #      truncated, and info.
    #    - replay.push(observation, action, reward, next_observation, terminated).
    #    - Sample replay and optimize the Q-network when enough samples exist.
    #    - Periodically update the target network.
    #    - Set observation = next_observation; stop on terminated or truncated.
    # 5. Return the trained network and training history.
    raise NotImplementedError("Implement the Lab 3-style DQN training loop")
