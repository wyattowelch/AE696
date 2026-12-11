"""Discrete RTN maneuver choices and event-dependent action rules."""

import numpy as np

# Temporarily allow both maneuver directions at each of the four events.
# Set to True to restore the node/apsis direction restrictions.
USE_EVENT_ACTION_MASK = False

# RTN order: radial, along-track (T), cross-track (N), in m/s. Include
# combinations of T and N so the policy can command both in one maneuver.
ALONG_TRACK_M_S = (
    -1.0, -0.5, -0.3, -0.25, 0.0,
    0.25, 0.3, 0.5, 1.0,
    )
CROSS_TRACK_M_S = (
    -2.0, -1.0, -0.8, -0.5, 0.0,
    0.5, 0.8, 1.0, 2.0,
    )

# Keep coast at index 0, as used by the existing test scripts.
ACTIONS_RTN_M_S = ((0.0, 0.0, 0.0),) + tuple(
    (0.0, along_track, cross_track)
    for along_track in ALONG_TRACK_M_S
    for cross_track in CROSS_TRACK_M_S
    if along_track != 0.0 or cross_track != 0.0
    )


def action_mask(event_name, actions_rtn_m_s):
    """
    Identify the actions allowed at an orbital event.

    In:
        event_name (str) - orbital event, coast_midpoint, or other
        actions_rtn_m_s - sequence of RTN delta-v vectors [m/s]
    Out:
        mask (array of bool) - True for each allowed action index
    """
    actions = np.asarray(actions_rtn_m_s, dtype=float)
    if actions.ndim != 2 or actions.shape[1] != 3 or not np.all(np.isfinite(actions)):
        raise ValueError("Actions must be finite RTN vectors with three components")

    radial = actions[:, 0]
    transverse = actions[:, 1]
    normal = actions[:, 2]
    coast = np.all(actions == 0.0, axis=1)

    if event_name == "coast_midpoint":
        allowed = np.ones(len(actions), dtype=bool)
    elif event_name in ("ascending_node", "descending_node", "apogee", "perigee") and not USE_EVENT_ACTION_MASK:
        allowed = np.ones(len(actions), dtype=bool)
    elif event_name in ("ascending_node", "descending_node"):
        allowed = (radial == 0.0) & (transverse == 0.0)
    elif event_name in ("apogee", "perigee"):
        allowed = (radial == 0.0) & (normal == 0.0)
    elif event_name in ("other", "O"):
        allowed = coast
    else:
        raise ValueError(f"Unsupported event: {event_name}")

    if not np.any(coast):
        raise ValueError("Actions must include a coast action")
    return allowed
