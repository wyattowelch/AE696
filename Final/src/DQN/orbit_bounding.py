import numpy as np
import math
import satkit as sk
from scenario import EARTH


def _perifocal_to_gcrf(r_j_pf, v_j_pf, omega, inclination, raan):
    """
    Convert position and velocity from perifocal coordinates to GCRF.

    Angles must be in radians. Position and velocity vectors must each
    contain three components. SatKit's Keplerian angles are in radians.
    """

    def R1(angle):
        c = np.cos(angle)
        s = np.sin(angle)

        return np.array([
            [1.0, 0.0, 0.0],
            [0.0, c,  -s],
            [0.0, s,   c],
        ])

    def R3(angle):
        c = np.cos(angle)
        s = np.sin(angle)

        return np.array([
            [ c, -s, 0.0],
            [ s,  c, 0.0],
            [0.0, 0.0, 1.0],
        ])

    # Perifocal -> GCRF rotation
    Q_pf_to_gcrf = (
        R3(raan)
        @ R1(inclination)
        @ R3(omega)
    )

    r_j_gcrf = Q_pf_to_gcrf @ np.asarray(r_j_pf, dtype=float).reshape(3)
    v_j_gcrf = Q_pf_to_gcrf @ np.asarray(v_j_pf, dtype=float).reshape(3)

    return r_j_gcrf, v_j_gcrf

# SatelliteEnv.reset will call this once to establish the episode's box centers.
def find_ideal_events(init, control_config):
    """
    Map each configured orbital event to its ideal GCRF (position, velocity).

    Out: r, v of the optimal event locations for the orbit
    """
    elements = sk.kepler.from_pv(init.r, init.v, mu=EARTH.mu)
    omega = elements.argp
    e = elements.eccen
    a = elements.a
    inclination = elements.inclination
    raan = elements.raan
    event_anomalies = {
        "ascending_node": -omega,
        "descending_node": math.pi - omega,
        "apogee": math.pi,
        "perigee": 0.0,
    }

    p = a * (1.0 - e**2)
    ideals = {}
    for event_name in control_config.events:
        try:
            nu = event_anomalies[event_name]
        except KeyError:
            raise ValueError(f"Unsupported orbital event: {event_name}") from None

        r_mag = p / (1.0 + e * np.cos(nu))
        r_pf = np.array([r_mag * np.cos(nu), r_mag * np.sin(nu), 0.0])
        v_pf = math.sqrt(EARTH.mu / p) * np.array(
            [-np.sin(nu), e + np.cos(nu), 0.0]
        )

        ideals[event_name] = _perifocal_to_gcrf(
            r_pf, v_pf, omega, inclination, raan
        )

    return ideals


# SatelliteEnv.reset and step will call this when building an event observation.
# Add coast time and event type, then pass the result to observation_vector.
def orbit_event_observations(
        ideals, 
        event_state, 
        event_name, 
        box_shape,
        run_config,
        control_config,
        ):
    """
    Compare the ideal and current event states, and relate it to the box.

    In:
        ideals          Dictionary of ideal position and velocity per event
        event_state     Current state at the event
        event_name      Key selecting the matching ideal event
        box_shape       Scalar or three RTN half-widths in kilometres
        run_config      \
        control_config  / used for propagate_to_next_event()

    Out:
        Dictionary with position and inertial velocity differences projected
        onto the ideal event's RTN axes, and box half-widths in metres.
    """

    ideal_r, ideal_v = ideals[event_name]
    radial = ideal_r / np.linalg.norm(ideal_r)
    angular_momentum = np.cross(ideal_r, ideal_v)

    if np.linalg.norm(angular_momentum) == 0:
        raise ValueError("Cannot define RTN axes for zero angular momentum")
    
    normal = angular_momentum / np.linalg.norm(angular_momentum)
    transverse = np.cross(normal, radial)
    basis = np.column_stack((radial, transverse, normal))
    box = np.broadcast_to(np.asarray(box_shape, dtype=float), (3,)).copy()
    
    if not np.all(np.isfinite(box)) or np.any(box <= 0):
        raise ValueError("Box half-widths must be finite and positive")

    # Local import avoids a circular dependency with orbit_control.
    from .orbit_control import propagate_to_next_event
    next_event_state, _ = propagate_to_next_event(event_state, run_config, control_config)
    
    return {
        "position_error_rtn_m": basis.T @ (event_state.r - ideal_r),
        # Inertial velocity difference projected onto RTN, not d(delta_r_RTN)/dt.
        "velocity_error_rtn_m_s": basis.T @ (event_state.v - ideal_v),
        "box_half_width_rtn_m": box * 1000.0,
        "time_to_next_event_s": next_event_state.t - event_state.t,
        "event_type": event_name,
    }
