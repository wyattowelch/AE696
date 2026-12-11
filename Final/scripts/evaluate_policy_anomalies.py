"""Compare saved satellite DQN policies at different starting true anomalies.

Run from Final, for example:
PYTHONPATH=.:src python scripts/evaluate_policy_anomalies.py \
    --model final=results/models/satellite_dqn/model.pt \
    --anomalies 350 355 359 0 5 10

Add another --model label=path to compare two policies. Model files must be
saved Q-network state dictionaries using the current observations and actions.
"""

import argparse
import csv
from dataclasses import replace
from datetime import datetime, timezone
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import torch

from src.scenario import RunConfig
from src.DQN.actions import ACTIONS_RTN_M_S
from src.DQN.dqn_control import QNetwork, choose_action
from src.DQN.orbit_control import OrbitControlConfig
from src.DQN.satellite_environment import SatelliteEnv
from train_satellite_dqn import (
    ORBIT, SATELLITE, FORCES, OUTPUT_INTERVAL_S, EPISODE_DURATION_S,
    CHECK_INTERVAL_S, EVENTS, BOX_HALF_WIDTH_KM, COAST_MIDPOINT_ENABLED,
    INITIAL_MANEUVER_RTN_M_S, MAX_STEPS_PER_EPISODE,
    )


DEFAULT_MODEL = Path('results/models/satellite_dqn/dqn_added_midpoint_maneuvers_seed_42_20261210T115726_798145Z.pt')
DEFAULT_ANOMALIES = (350.0, 355.0, 359.0, 0.0, 5.0, 10.0)


def load_policy(path):
    """Load a saved Q-network with the currently configured action order.

    In:
        path (Path) - saved PyTorch network state dictionary
    Out:
        policy (QNetwork) - network in evaluation mode on the CPU
    """
    weights = torch.load(path, map_location='cpu', weights_only=True)
    if 'net.0.weight' not in weights or 'net.4.weight' not in weights:
        raise ValueError(f'{path} is not a saved Q-network state dictionary')
    hidden_dim, state_dim = weights['net.0.weight'].shape
    action_dim = weights['net.4.weight'].shape[0]
    if state_dim != 11 or action_dim != len(ACTIONS_RTN_M_S):
        raise ValueError(f'{path} does not match the current observation/action dimensions')
    policy = QNetwork(state_dim, action_dim, hidden_dim)
    policy.load_state_dict(weights)
    policy.eval()
    return policy


def run_policy(policy, anomaly, seed, max_decisions):
    """Run one greedy policy on an orbit with the selected starting anomaly.

    In:
        policy (QNetwork) - network selecting actions without exploration
        anomaly (float) - initial true anomaly [degrees]
        seed (int) - reset seed (currently does not randomize the environment)
        max_decisions (int) - maximum actions before stopping
    Out:
        result (dict) - survival metrics and decision-point histories
    """
    orbit = replace(ORBIT, v=anomaly)
    run_config = RunConfig(orbit=orbit, satellite=SATELLITE, forces=FORCES,
                           dt=OUTPUT_INTERVAL_S, dt_End=EPISODE_DURATION_S)
    control = OrbitControlConfig(enabled=True, check_interval_s=CHECK_INTERVAL_S,
                                 events=EVENTS, actions_rtn_m_s=ACTIONS_RTN_M_S,
                                 box_shape=BOX_HALF_WIDTH_KM,
                                 coast_midpoint_enabled=COAST_MIDPOINT_ENABLED)
    env = SatelliteEnv(run_config, control)
    observation, info = env.reset(INITIAL_MANEUVER_RTN_M_S, seed=seed)
    times = [float(info['time_s'])]
    errors = [np.asarray(info['observations']['position_error_rtn_m']) / 1000.0]
    action_times = []
    actions = []
    events = []
    total_reward = 0.0
    terminated = truncated = False

    for _ in range(max_decisions):
        action_index = choose_action(observation, env.action_list, policy=policy,
                                     epsilon=0.0, mask=info['action_mask'])
        action_times.append(float(info['time_s']))
        events.append(info['event_type'])
        actions.append(np.asarray(env.action_list[action_index]))
        observation, reward, terminated, truncated, info = env.step(action_index)
        total_reward += reward
        times.append(float(info['time_s']))
        errors.append(np.asarray(info['observations']['position_error_rtn_m']) / 1000.0)
        if terminated or truncated:
            break

    final_error = np.asarray(info['observations']['position_error_rtn_m'])
    box = np.asarray(info['observations']['box_half_width_rtn_m'])
    failure_axes = ''.join(axis for axis, outside in zip('RTN', np.abs(final_error) > box)
                           if outside) if terminated else ''
    return {
        'anomaly_deg': anomaly,
        'survival_s': float(info['time_s']),
        'decisions': len(actions),
        'total_delta_v_m_s': float(info['total_delta_v_m_s']),
        'return': total_reward,
        'end_reason': 'box violation' if terminated else 'time limit' if truncated else 'decision limit',
        'failure_axes': failure_axes,
        'times_s': np.asarray(times),
        'errors_km': np.asarray(errors),
        'action_times_s': np.asarray(action_times),
        'actions_m_s': np.asarray(actions),
        'events': events,
        }


def save_detail_plot(result, label, output_path):
    """Plot sampled RTN error and chosen maneuvers for one rollout.

    In:
        result (dict) - rollout metrics and histories
        label (str) - policy name for the plot title
        output_path (Path) - destination PNG
    Out:
        None - writes the plot
    """
    fig, axes = plt.subplots(2, 1, figsize=(10, 7), sharex=True)
    for index, axis in enumerate('RTN'):
        axes[0].plot(result['times_s'] / 3600, result['errors_km'][:, index],
                     marker='.', label=axis)
    axes[0].axhline(BOX_HALF_WIDTH_KM, color='black', linestyle='--', linewidth=1)
    axes[0].axhline(-BOX_HALF_WIDTH_KM, color='black', linestyle='--', linewidth=1,
                    label='Box limits')
    axes[0].set_ylabel('RTN position error [km]')
    axes[0].set_title('Error at decisions and final checked point')
    axes[0].legend()
    for index, axis in enumerate('RTN'):
        axes[1].step(result['action_times_s'] / 3600, result['actions_m_s'][:, index],
                     where='post', marker='.', label=axis)
    axes[1].set_xlabel('Time from initial epoch [hours]')
    axes[1].set_ylabel('Commanded delta-v [m/s]')
    axes[1].set_title('Actions at decision opportunities')
    axes[1].legend()
    for axis in axes:
        axis.grid(alpha=0.25)
    fig.suptitle(f'{label} | starting anomaly {result["anomaly_deg"]:g}° | '
                 f'{result["decisions"]} decisions | {result["end_reason"]}')
    fig.tight_layout()
    fig.savefig(output_path, dpi=160)
    plt.close(fig)


def save_summary_plot(results, output_path):
    """Plot survival, decisions and fuel use versus starting anomaly.

    In:
        results (dict) - policy labels mapped to rollout result lists
        output_path (Path) - destination PNG
    Out:
        None - writes the plot
    """
    fig, axes = plt.subplots(3, 1, figsize=(9, 9), sharex=True)
    for label, runs in results.items():
        runs = sorted(runs, key=lambda run: run['anomaly_deg'])
        anomalies = [run['anomaly_deg'] for run in runs]
        axes[0].plot(anomalies, [run['survival_s'] / 3600 for run in runs], 'o-', label=label)
        axes[1].plot(anomalies, [run['decisions'] for run in runs], 'o-', label=label)
        axes[2].plot(anomalies, [run['total_delta_v_m_s'] for run in runs], 'o-', label=label)
    axes[0].set_ylabel('Survival [hours]')
    axes[1].set_ylabel('Decisions')
    axes[2].set_ylabel('Total delta-v [m/s]')
    axes[2].set_xlabel('Starting true anomaly [degrees]')
    axes[0].legend()
    for axis in axes:
        axis.grid(alpha=0.25)
    fig.suptitle('Greedy policy performance by starting anomaly')
    fig.tight_layout()
    fig.savefig(output_path, dpi=160)
    plt.close(fig)


def main():
    """Evaluate each requested model and save plots and rollout data.

    In:
        Command-line model paths, anomalies, seed, and output directory
    Out:
        None - writes summary and decision-level CSV files and PNG plots
    """
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--model', action='append', metavar='LABEL=PATH',
                        help='Saved network state dictionary; repeat to compare policies')
    parser.add_argument('--anomalies', nargs='+', type=float, default=DEFAULT_ANOMALIES)
    parser.add_argument('--seed', type=int, default=42)
    parser.add_argument('--max-decisions', type=int, default=MAX_STEPS_PER_EPISODE)
    parser.add_argument('--output-dir', type=Path, default=None)
    args = parser.parse_args()
    if args.max_decisions <= 0 or not all(np.isfinite(a) and 0 <= a < 360 for a in args.anomalies):
        parser.error('Anomalies must be finite and in [0, 360); max decisions must be positive')
    if len(set(args.anomalies)) != len(args.anomalies):
        parser.error('Each anomaly must be unique')
    model_args = args.model or [f'final={DEFAULT_MODEL}']
    models = {}
    for model_arg in model_args:
        label, separator, path = model_arg.partition('=')
        if not separator or not label or not path or label in models or not all(c.isalnum() or c in '-_' for c in label):
            parser.error('Each model must have a unique label=path; labels use letters, digits, _ or -')
        models[label] = Path(path)

    policies = {label: load_policy(path) for label, path in models.items()}
    timestamp = datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S_%fZ')
    output_dir = args.output_dir or Path('results') / 'policy_anomaly_sweeps' / timestamp
    output_dir.mkdir(parents=True, exist_ok=True)
    results = {}
    summary_fields = ('policy', 'model', 'anomaly_deg', 'survival_s', 'decisions',
                      'total_delta_v_m_s', 'return', 'end_reason', 'failure_axes')
    with (output_dir / 'summary.csv').open('w', newline='', encoding='utf-8') as summary_file, \
         (output_dir / 'decisions.csv').open('w', newline='', encoding='utf-8') as decision_file:
        summary = csv.DictWriter(summary_file, fieldnames=summary_fields)
        details = csv.writer(decision_file)
        summary.writeheader()
        details.writerow(['policy', 'anomaly_deg', 'decision', 'time_s', 'event',
                          'delta_v_R_m_s', 'delta_v_T_m_s', 'delta_v_N_m_s'])
        for label, policy in policies.items():
            results[label] = []
            for anomaly in args.anomalies:
                print(f'Evaluating {label} at {anomaly:g} degrees...', flush=True)
                result = run_policy(policy, anomaly, args.seed, args.max_decisions)
                results[label].append(result)
                summary.writerow({'policy': label, 'model': str(models[label]),
                                  **{key: result[key] for key in summary_fields[2:]}})
                summary_file.flush()
                for index, (time_s, event, action) in enumerate(zip(
                        result['action_times_s'], result['events'], result['actions_m_s']), 1):
                    details.writerow([label, anomaly, index, time_s, event, *action])
                decision_file.flush()
                save_detail_plot(result, label, output_dir / f'{label}_{anomaly:g}_deg.png')
                print(f"  {result['decisions']} decisions, {result['survival_s'] / 3600:.2f} hours, "
                      f"{result['end_reason']} {result['failure_axes']}", flush=True)
    save_summary_plot(results, output_dir / 'summary.png')
    print(f'Results saved to {output_dir}')


if __name__ == '__main__':
    main()
