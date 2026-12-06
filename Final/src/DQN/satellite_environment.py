"""Satellite environment scaffold: one step runs from one event to the next.

The methods below contain pseudocode, not a working training environment yet.
"""

import numpy as np
from scenario import RunConfig
from state import elements_to_state
from .orbit_bounding import orbit_event_observations
from .orbit_control import (
    OrbitControlConfig, 
    find_ideal_events,
    propagate_to_next_event,
    )

EVENT_TYPES = ("ascending_node", "descending_node", "apogee", "perigee")


def observation_vector(observations):
    """Return raw RTN errors, box half-widths, coast time, and event index.

    Position and box units are m, velocity is m/s, and time is s. Decide on
    normalization before training and use the same scales during inference.
    """
    return np.concatenate((
        observations["position_error_rtn_m"],
        observations["velocity_error_rtn_m_s"],
        observations["box_half_width_rtn_m"],
        [observations["time_to_next_event_s"],
         EVENT_TYPES.index(observations["event_type"])],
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

        self.run_config = run_config
        self.orbit_control = orbit_control



    def reset(self, *, seed=None):
        """
        1. Clear episode counters and accumulated delta-v.
        2. Build the initial physical state from the configured orbit.
        3. Call orbit_bounding.find_ideal_events for the box centers.
        4. Call the future orbit_control.propagate_to_next_event to coast
           to the first decision event. Decide how to handle an initial
           state that already lies on an event.
        5. Build the event observation using orbit_event_observations,
           time_to_next_event, the event type, and observation_vector.
        6. Save the current state/event/observation and return (observation, info).
        """

        # Reset episode counters, and accumulated delta-v
        self.decision_cnt = 0
        self.delta_v_tot = 0.0

        # Build initial state
        initial_state = elements_to_state(self.run_config.orbit)

        # Calculate box center
        ideals = find_ideal_events(initial_state, self.orbit_control)

        # Coast to first decision event
        event_state, event_name = propagate_to_next_event(
            initial_state, 
            self.run_config, 
            self.orbit_control,
            )

        # 
        box_shape = self.orbit_control.box_shape
        observations = orbit_event_observations(
            ideals, 
            event_state, 
            event_name, 
            box_shape,
            self.run_config,
            self.orbit_control,
            )


        self.ideals = ideals
        self.current_state = event_state
        self.current_event = event_name
        self.observations = observations
        info = {"event_type": event_name, "time_s": event_state.t, "observations": observations}
        return observation_vector(observations), info

    def step(self, action_index):
        # 1. Validate the action and save the previous observation and time.
        # 2. Look up the RTN delta-v and call orbit_control._apply_rtn_delta_v.
        # 3. Call the future propagate_to_next_event from the post-maneuver
        #    state, using the configured forces and enabled events.
        # 4. Build the next observation from the new event state.
        # 5. Calculate reward from the transition and selected action.
        # 6. Set terminated for a task-ending condition and truncated for a
        #    time or decision limit; decide whether to check the box between events.
        # 7. Save the new state/event/observation and return
        #    (next_observation, reward, terminated, truncated, info).

        self.decision_cnt += 1
        self.delta_v_tot += np.linalg.norm(delta_v_rtn)
        raise NotImplementedError("Implement satellite event-to-event step")
