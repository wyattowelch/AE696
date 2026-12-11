"""
Test each allowed action at the second decision event.

Run from Final:
PYTHONPATH=.:src python scripts/test_second_action.py
"""

import numpy as np

from scenario import RunConfig
from src.DQN.orbit_control import OrbitControlConfig
from src.DQN.satellite_environment import SatelliteEnv
from scripts.train_satellite_dqn import (
    ORBIT,
    SATELLITE,
    FORCES,
    OUTPUT_INTERVAL_S,
    EPISODE_DURATION_S,
    CHECK_INTERVAL_S,
    BOX_HALF_WIDTH_KM,
    EVENTS,
    ACTIONS_RTN_M_S,
)


def main():
    """
    Compare the actions available at the second decision event.

    In:
        None - uses the settings from train_satellite_dqn.py
    Out:
        None - prints the outcome of each allowed second action
    """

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
        )

    initial_maneuver = ACTIONS_RTN_M_S
    coast_action = 0

    for i, initial_maneuver in enumerate(initial_maneuver):
        print(f"Testing action #{i}: {initial_maneuver}.")
        # Find the actions allowed at the second event.
        env = SatelliteEnv(run_config, control_config)
        observation, info = env.reset(initial_maneuver)

        print(f"First decision: {info['event_type']}")

        observation, reward, terminated, truncated, info = env.step(coast_action)

        if terminated or truncated:
            print("The satellite did not reach a second decision.")
            print(f"Ended at {info['time_s']:.1f} s")
            continue

        print(f"Second decision: {info['event_type']}")
        print(f"Time: {info['time_s']:.1f} s")
        print(f"Path error [R, T, N] m: "
            f"{info['observations']['position_error_rtn_m']}")
        print()

        allowed_actions = np.flatnonzero(info["action_mask"])

        for action_index in allowed_actions:
            # Start over so every action is tested from the same node state.
            env = SatelliteEnv(run_config, control_config)
            env.reset(initial_maneuver)
            env.step(coast_action)

            next_observation, reward, terminated, truncated, next_info = env.step(
                int(action_index)
                )

            print(f"Action {action_index}: {ACTIONS_RTN_M_S[action_index]} m/s")
            print(f"  Reached next event inside box: "
                f"{not terminated and next_info['at_event']}")
            print(f"  Event/context: {next_info['event_type']}")
            print(f"  Time: {next_info['time_s']:.1f} s")
            print(f"  Path error [R, T, N] m: "
                f"{next_info['observations']['position_error_rtn_m']}")
            print(f"  Reward: {reward:.2f}")
            print(f"  Terminated: {terminated}; truncated: {truncated}")
            print()


if __name__ == "__main__":
    main()