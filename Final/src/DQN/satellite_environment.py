"""Satellite environment scaffold: one step runs from one event to the next.

The DQN training loop still needs to be implemented.
"""

import numpy as np
from dataclasses import replace
from numbers import Integral
from scenario import RunConfig
from state import elements_to_state
from propagator import propagate
from .orbit_bounding import orbit_event_observations, closest_ideal_orbit_state
from .actions import action_mask
from .orbit_control import (
    OrbitControlConfig, 
    find_ideal_events,
    propagate_to_next_event,
    _apply_rtn_delta_v
    )

EVENT_TYPES = ("ascending_node", "descending_node", "apogee", "perigee", "coast_midpoint")


def observation_vector(observations):
    """
    Normalize the event observations for the DQN.

    In:
        observations (dict) - physical event values in m, m/s, and s
    Out:
        observation (array) - normalized values for the DQN
    """

    position_error = observations["position_error_rtn_m"]
    velocity_error = observations["velocity_error_rtn_m_s"]
    box_half_width = observations["box_half_width_rtn_m"]
    time_to_event = observations["time_to_next_event_s"]
    event_index = EVENT_TYPES.index(observations["event_type"])

    # Position is measured relative to each box half-width.
    position_normalized = position_error / box_half_width

    # Starting scales to tune based on the values seen in your runs.
    velocity_scale_m_s = np.array([3.0, 1.0, 4.0]) # see docs/scrap_data.py
    time_scale_s = 12_000.0 # see docs/scrap_data.py
    box_scale_m = 4_000.0

    velocity_normalized = velocity_error / velocity_scale_m_s
    box_normalized = box_half_width / box_scale_m
    time_normalized = time_to_event / time_scale_s

    return np.concatenate((
        position_normalized,
        velocity_normalized,
        box_normalized,
        [time_normalized, event_index],
    )).astype(np.float32)


class SatelliteEnv:
    """Future event-driven environment with Lab 3-style reset and step.

    Store the run and control settings, current physical state and event,
    ideal event states, current observation, and episode/reward information.
    """
    def __init__(
            self,
            run_config: RunConfig,
            orbit_control: OrbitControlConfig,
            ):

        """
        Store the satellite and control settings for each episode.

        In:
            run_config (RunConfig) - orbit, forces, and propagation settings
            orbit_control (OrbitControlConfig) - events, actions, and box size
        Out:
            None - settings are saved on the environment
        """
        self.run_config = run_config
        self.orbit_control = orbit_control
        self.action_list = orbit_control.actions_rtn_m_s



    def reset(self, initial_maneuver=None, *, seed=None):
        """
        Reset the environment for a new run

        In:
            self    - run_config and orbit_control
            initial_maneuver (sequence | None) - initial RTN delta-v [m/s]
                None leaves the initial velocity unchanged
            seed (int | None) - reserved for randomized resets; currently unused
        Out:
            observations (vec)- raw event observation, 11 values
            info [dict]       - event_type, time_s, observations
        """

        # Reset episode counters, and accumulated delta-v
        self.decision_cnt = 0
        self.delta_v_tot = 0.0
        self.episode_done = False

        # Build initial state
        initial_state = elements_to_state(self.run_config.orbit)
        # Keep the original orbit as the fixed path for box checks.
        self.reference_initial_state = initial_state

        # Calculate box center
        ideals = find_ideal_events(initial_state, self.orbit_control)

        # The disturbance changes the actual satellite, not the reference orbit.
        # It is a starting condition rather than a DQN action or fuel expense.
        if initial_maneuver is None:
            initial_maneuver = (0.0, 0.0, 0.0)
        initial_maneuver = np.asarray(initial_maneuver, dtype=float)
        if initial_maneuver.shape != (3,) or not np.all(np.isfinite(initial_maneuver)):
            raise ValueError("initial_maneuver must be a finite RTN vector of length 3")
        disturbed_state = _apply_rtn_delta_v(initial_state, initial_maneuver)

        # Coast to first decision event
        event_state, event_name = propagate_to_next_event(
            disturbed_state,
            self.run_config, 
            self.orbit_control,
            )

        # create the observation
        box_shape = self.orbit_control.box_shape
        observations = orbit_event_observations(
            self.reference_initial_state,
            event_state, 
            event_name, 
            box_shape,
            self.run_config,
            self.orbit_control,
            )


        # Build the info dictionary, add to self variable list
        self.ideals = ideals
        self.current_state = event_state
        self.current_event = event_name
        self.observations = observations

        info = {
            "event_type": event_name, 
            "time_s": event_state.t, 
            "observations": observations,
            "initial_delta_v_rtn_m_s": initial_maneuver.copy(),
            "action_mask": action_mask(event_name, self.action_list),
            }
        
        return observation_vector(observations), info

    def step(self, action_index):
        """
        Apply an action and advance to the next decision or box violation.

        In:
            action_index (int) - index into the configured RTN delta-v actions

        Out:
            (observation, reward, terminated, truncated, info) - observation
            vector, reward, episode flags, and diagnostics.
        """
        # Validate the action before changing the episode state.
        if not hasattr(self, "current_state") or self.episode_done:
            raise RuntimeError("Call reset before stepping")
        if (not isinstance(action_index, Integral) or isinstance(action_index, bool)
                or not 0 <= action_index < len(self.action_list)):
            raise ValueError("action_index must select a configured action")

        allowed_actions = action_mask(self.current_event, self.action_list)
        if not allowed_actions[action_index]:
            raise ValueError("Action is not allowed at the current event")

        action = np.asarray(self.action_list[action_index], dtype=float)
        if action.shape != (3,) or not np.all(np.isfinite(action)):
            raise ValueError("Selected RTN action must contain three finite values")

        # Apply the maneuver, then predict the next orbital event.
        old_state = self.current_state
        new_state = _apply_rtn_delta_v(old_state, action)
        event_state, event_name = propagate_to_next_event(
            new_state,
            self.run_config,
            self.orbit_control,
            )

        # After an orbital event, place one extra decision halfway through the
        # predicted post-maneuver coast. After that decision, go to the next
        # orbital event instead of repeatedly halving the remaining interval.
        if (self.orbit_control.coast_midpoint_enabled
                and self.current_event != "coast_midpoint"):
            midpoint_t = new_state.t + 0.5 * (event_state.t - new_state.t)
            midpoint_states, _ = propagate(new_state, midpoint_t, self.run_config)
            event_state = midpoint_states[-1]
            event_name = "coast_midpoint"

        # Sample four interior times and the next event. The box center is the
        # closest point on the fixed ideal path, regardless of orbital timing.
        interval_s = (event_state.t - old_state.t) / 5.0
        sample_config = replace(self.run_config, dt=interval_s)
        actual_samples, _ = propagate(
            new_state,
            event_state.t,
            sample_config,
            )
        
        # set box size in m not km
        box_m = np.broadcast_to(
            np.asarray(self.orbit_control.box_shape, dtype=float), (3,)
        ) * 1000.0
        if not np.all(np.isfinite(box_m)) or np.any(box_m <= 0):
            raise ValueError("Box half-widths must be finite and positive")

        # check if its in the box at the steps
        violation = None
        # Include the refined event state, not the interpolated end sample.
        check_states = actual_samples[1:5] + [event_state]
        for actual in check_states:
            ideal_r, ideal_v = closest_ideal_orbit_state(
                self.reference_initial_state, actual.r
                )
            radial = ideal_r / np.linalg.norm(ideal_r)
            normal = np.cross(ideal_r, ideal_v)
            normal = normal / np.linalg.norm(normal)

            transverse = np.cross(normal, radial)
            basis = np.column_stack((radial, transverse, normal))

            error_rtn = basis.T @ (actual.r - ideal_r)
            if np.any(np.abs(error_rtn) > box_m):
                violation = (actual, ideal_r, ideal_v, error_rtn)
                break

        # define next observation if theres no box-leaving
        if violation is None:
            observations = orbit_event_observations(
                self.reference_initial_state,
                event_state,
                event_name,
                self.orbit_control.box_shape,
                self.run_config,
                self.orbit_control,
                )
            
            # Both the observation and box check use the nearest path point.
            terminated = False
            current_state = event_state
            current_event = event_name
            sample_error = None
        else:
            current_state, ideal_r, ideal_v, sample_error = violation
            # Use the next event label if the violation occurs at that event;
            # otherwise retain the last event label as terminal context.
            current_event = event_name if current_state is event_state else self.current_event
            observations = orbit_event_observations(
                self.reference_initial_state,
                current_state,
                current_event,
                self.orbit_control.box_shape,
                self.run_config,
                self.orbit_control,
                )
            
            terminated = True

        # Time limits are checked at events and failure takes precedence.
        truncated = bool(not terminated and current_state.t >= self.run_config.dt_End)
        self.decision_cnt += 1
        self.delta_v_tot += float(np.linalg.norm(action))
        self.current_state = current_state
        self.current_event = current_event
        self.observations = observations
        self.episode_done = terminated or truncated


        # reward = - sum((RTN position error / box half-width)^2)
        #  - 0.1 × magnitude of this maneuver’s delta-v in m/s
        #  - 100 if the satellite leaves the box

        # Starting weights: keep box failure more costly than routine errors
        # or maneuvers. Tune these after comparing policy performance.
        normalized_error = observations["position_error_rtn_m"] / box_m

        error_cost = float(np.sum(normalized_error ** 2))
        maneuver_cost = float(np.linalg.norm(action)) * 0.1 # modifier to diminish the cost
        failure_cost_reward = -100.0 if terminated else 10.0
        completion = 250 if truncated else 0.0

        reward = -error_cost - 0.1 * maneuver_cost + failure_cost_reward + completion

        info = {
            "event_type": current_event,
            "at_event": (violation is None or current_state is event_state)
                        and current_event != "coast_midpoint",
            "time_s": current_state.t,
            "observations": observations,
            "delta_v_rtn_m_s": action.copy(),
            "total_delta_v_m_s": self.delta_v_tot,
            "decision_count": self.decision_cnt,
            "box_violation": terminated,
            "sample_position_error_rtn_m": sample_error,
            "action_mask": (
                np.zeros(len(self.action_list), dtype=bool)
                if terminated
                else action_mask(current_event, self.action_list)
            ),
        }

        return observation_vector(observations), reward, terminated, truncated, info
