"""
Configure satellite DQN training. 

Run from Final with: (example, fill in the model if needed)
PYTHONPATH=.:src python scripts/train_satellite_dqn.py \
  --seed 42 \
  --episodes 2000 \
  --resume results/models/satellite_dqn/checkpoint_run.pt
"""

import argparse
import torch
from pathlib import Path
from datetime import datetime, timezone
from time import perf_counter
from src.scenario import OrbitConfig, SatelliteConfig, ForceConfig, RunConfig
from src.DQN.actions import ACTIONS_RTN_M_S, USE_EVENT_ACTION_MASK
from src.DQN.orbit_control import OrbitControlConfig
from src.DQN.dqn_control import train_dqn
from src.DQN.dqn_plots import moving_average_plot

# Initial orbit and satellite properties
ORBIT = OrbitConfig(
    a=20_000_000.0, 
    e=0.4, 
    i=45.0, 
    Omega=60.0, 
    w=90.0, 
    v=359.0             # Start just before perigee [deg]
    )
SATELLITE = SatelliteConfig(
    mass_kg=12.0, 
    area_m2=1.0, 
    drag_coef=2.2, 
    refl_coef=1.3
    )

# 2-body is on for the starting runs
FORCES = ForceConfig(
    use_sun_gravity=True,
    use_moon_gravity=True,
    use_drag=True,
    use_solar_radiation_pressure=True,
    use_spaceweather=True,
    use_solid_tides=True,
    use_relativistic_correction=True,
    gravity_deg_ord=2,
    )

OUTPUT_INTERVAL_S = 900.0
EPISODE_DURATION_S = 86_400.0 * 5 # 86_400 s = 1 day
CHECK_INTERVAL_S = 900.0
BOX_HALF_WIDTH_KM = 4.0
EVENTS = ("ascending_node", "descending_node", "apogee", "perigee")
COAST_MIDPOINT_ENABLED = True  # One additional decision halfway to each event

# Optional initial disturbance in RTN [radial, along-track, cross-track] m/s.
# Set to None for no disturbance, or ex. (0.0, 0.01, 0.0)
INITIAL_MANEUVER_RTN_M_S = (0.0, 0.0, 1.0)

# Training settings
RUN_NAME = "added_midpoint_maneuvers"  # Change for each experiment
SEED = 42
NUM_EPISODES = 10_000
MAX_STEPS_PER_EPISODE = 1_000
HIDDEN_DIM = 64
LEARNING_RATE = 1e-3
REPLAY_CAPACITY = 20_000
GAMMA = 0.99
BATCH_SIZE = 128
WARMUP_STEPS = 500
TARGET_UPDATE_STEPS = 250
EPSILON_START = 1.0
EPSILON_END = 0.05
EPSILON_DECAY_STEPS = 4_000
EVALUATION_INTERVAL_EPISODES = 25
CHECKPOINT_INTERVAL_EPISODES = 100
# Set to a trusted checkpoint path to resume. leave None for a new run.
RESUME_CHECKPOINT = None


def append_run_log(run_config, control_config, seed, episode_returns, losses, evaluations,
                   elapsed_s, model_path, plot_path, checkpoint_path, resume_path,
                   log_path=None):
    """
    Append a completed training run and a notes section to the run log.

    In:
        run_config (RunConfig) - orbit, spacecraft, force, and timing settings
        control_config (OrbitControlConfig) - events, actions, and box settings
        seed (int) - training seed
        episode_returns (list) - total reward for each completed episode
        losses (list) - loss from each optimizer update
        evaluations (list) - periodic greedy evaluation results
        elapsed_s (float) - elapsed training time [s]
        model_path, plot_path (Path) - saved output paths
        checkpoint_path (Path) - saved full training checkpoint
        resume_path (str | None) - checkpoint used to resume
        log_path (str | Path | None) - destination; None uses the shared run log
    Out:
        log_path (Path) - Markdown file containing the appended entry
    """
    log_path = Path(log_path) if log_path is not None else Path("docs") / "dqn_run_log.md"
    log_path.parent.mkdir(parents=True, exist_ok=True)
    mean_return = sum(episode_returns) / len(episode_returns) if episode_returns else None
    last_loss = losses[-1] if losses else None
    evaluation_lines = []
    for result in evaluations:
        axes = ", ".join(result["failure_axes"]) or "none"
        evaluation_lines.append(
            f"- Episode {result['episode']} (training steps {result['training_steps']}): "
            f"survival {result['survival_time_s']:.1f} s from initial epoch; "
            f"{result['decisions']} decisions; {result['end_reason']}; "
            f"failure axes {axes}; delta-v {result['total_delta_v_m_s']:.3f} m/s; "
            f"return {result['return']:.2f}"
            )
    evaluation_text = "\n".join(evaluation_lines) if evaluation_lines else "- No evaluations."

    entry = f"""
## {RUN_NAME}

- Seed: {seed}
- Episodes completed: {len(episode_returns)}
- Training time: {elapsed_s:.2f} s ({elapsed_s / 60.0:.2f} min)
- Optimizer updates: {len(losses)}
- Mean episode return: {mean_return}
- Final optimizer loss: {last_loss}
- Model: `{model_path}`
- Plot: `{plot_path}`
- Checkpoint: `{checkpoint_path}`
- Resumed from: {resume_path if resume_path is not None else 'new training run'}

**Simulation settings**

- Orbit: a={run_config.orbit.a} m, e={run_config.orbit.e}, i={run_config.orbit.i} deg, RAAN={run_config.orbit.Omega} deg, argument of periapsis={run_config.orbit.w} deg, true anomaly={run_config.orbit.v} deg
- Spacecraft: mass={run_config.satellite.mass_kg} kg, area={run_config.satellite.area_m2} m², drag coefficient={run_config.satellite.drag_coef}, reflectivity coefficient={run_config.satellite.refl_coef}
- Forces: {run_config.forces}
- Start epoch: {run_config.start_epoch_utc.isoformat()}
- Episode duration: {run_config.dt_End} s; output interval: {run_config.dt} s
- Events: {', '.join(control_config.events)}
- Coast midpoint decisions enabled: {control_config.coast_midpoint_enabled}
- Event check interval: {control_config.check_interval_s} s; box half-width: {control_config.box_shape} km
- RTN actions [m/s]: {control_config.actions_rtn_m_s}
- Event action restrictions enabled: {USE_EVENT_ACTION_MASK}
- Initial RTN disturbance [m/s]: {INITIAL_MANEUVER_RTN_M_S}

**Training settings**

- Maximum decisions per episode: {MAX_STEPS_PER_EPISODE}; hidden width: {HIDDEN_DIM}
- Learning rate: {LEARNING_RATE}; discount per event: {GAMMA}
- Replay capacity: {REPLAY_CAPACITY}; batch size: {BATCH_SIZE}; warmup steps: {WARMUP_STEPS}
- Target update interval: {TARGET_UPDATE_STEPS} steps
- Epsilon: start={EPSILON_START}, end={EPSILON_END}, decay steps={EPSILON_DECAY_STEPS}
- Greedy evaluation interval: {EVALUATION_INTERVAL_EPISODES} episodes
- Checkpoint interval: {CHECKPOINT_INTERVAL_EPISODES} episodes

**Greedy evaluations**

{evaluation_text}

**Notes**

- Add notes here.

--------------------------------------------------------------------------------
"""
    with log_path.open("a", encoding="utf-8") as log_file:
        log_file.write(entry)

    return log_path


def main():
    """
    Build the configurations and start DQN training.

    In:
        Command-line seed and episode count; other settings above
    Out:
        None - reports the number of episodes and optimizer updates
    """
    parser = argparse.ArgumentParser(description="Train the satellite DQN")
    parser.add_argument("--seed", type=int, default=SEED)
    parser.add_argument("--episodes", type=int, default=NUM_EPISODES,
                        help="Number of additional episodes to train")
    resume_group = parser.add_mutually_exclusive_group()
    resume_group.add_argument("--resume", default=RESUME_CHECKPOINT,
                              help="Path to a trusted full training checkpoint")
    resume_group.add_argument("--fresh", dest="resume", action="store_const", const=None,
                              help="Start a fresh run, ignoring RESUME_CHECKPOINT")
    parser.add_argument("--log-path", default=None,
                        help="Write run details to this file instead of the shared run log")
    parser.add_argument("--output-dir", type=Path, default=None,
                        help="Directory for this run's models, checkpoints, and plot")
    args = parser.parse_args()

    run_config = RunConfig(
        orbit=ORBIT,
        satellite=SATELLITE,
        forces=FORCES,
        dt=OUTPUT_INTERVAL_S,
        dt_End=EPISODE_DURATION_S,
        )
    control_config = OrbitControlConfig(
        enabled=True,
        check_interval_s=CHECK_INTERVAL_S,
        events=EVENTS,
        actions_rtn_m_s=ACTIONS_RTN_M_S,
        box_shape=BOX_HALF_WIDTH_KM,
        coast_midpoint_enabled=COAST_MIDPOINT_ENABLED,
        )

    # A new checkpoint file is created for each invocation, including resumes.
    run_timestamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S_%fZ")
    run_id = f"{RUN_NAME}_seed_{args.seed}_{run_timestamp}"
    model_dir = args.output_dir if args.output_dir is not None else Path("results") / "models" / "satellite_dqn"
    checkpoint_path = model_dir / f"checkpoint_{run_id}.pt"

    training_start = perf_counter()
    online_net, episode_returns, losses, evaluations = train_dqn(
        run_config,
        control_config,
        initial_maneuver=INITIAL_MANEUVER_RTN_M_S,
        seed=args.seed,
        num_episodes=args.episodes,
        max_steps_per_episode=MAX_STEPS_PER_EPISODE,
        hidden_dim=HIDDEN_DIM,
        learning_rate=LEARNING_RATE,
        replay_capacity=REPLAY_CAPACITY,
        gamma=GAMMA,
        batch_size=BATCH_SIZE,
        warmup_steps=WARMUP_STEPS,
        target_update_steps=TARGET_UPDATE_STEPS,
        epsilon_start=EPSILON_START,
        epsilon_end=EPSILON_END,
        epsilon_decay_steps=EPSILON_DECAY_STEPS,
        evaluation_interval_episodes=EVALUATION_INTERVAL_EPISODES,
        checkpoint_path=checkpoint_path,
        resume_path=args.resume,
        checkpoint_interval_episodes=CHECKPOINT_INTERVAL_EPISODES,
        )
    training_time_s = perf_counter() - training_start
    print(f"Completed {len(episode_returns)} episodes and {len(losses)} updates.")

    model_dir.mkdir(parents=True, exist_ok=True)

    model_path = model_dir / f"dqn_{run_id}.pt"
    torch.save(online_net.state_dict(), model_path)

    print(f"Trained network saved to {model_path}")
    print(f"Training checkpoint saved to {checkpoint_path}")

    image_dir = args.output_dir if args.output_dir is not None else Path("results") / "images" / "satellite_dqn"
    output_path = image_dir / f"{run_id}.png"
    plot_path = moving_average_plot(episode_returns, losses, output_path=output_path)
    print(f"Training plot saved to {plot_path}")

    log_path = append_run_log(
        run_config,
        control_config,
        args.seed,
        episode_returns,
        losses,
        evaluations,
        training_time_s,
        model_path,
        plot_path,
        checkpoint_path,
        args.resume,
        args.log_path,
        )
    print(f"Run details appended to {log_path}")


if __name__ == "__main__":
    main()
