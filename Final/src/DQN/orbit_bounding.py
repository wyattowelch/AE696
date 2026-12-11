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


def closest_ideal_orbit_state(initial_state, position):
    """
    Find the closest point on the fixed initial Keplerian orbit.

    In:
        initial_state (State) - unperturbed initial GCRF orbit [m, m/s]
        position (array) - satellite GCRF position to compare [m]
    Out:
        ideal_r, ideal_v (arrays) - nearest ideal GCRF position [m] and
            its prograde Keplerian velocity [m/s]
    """
    elements = sk.kepler.from_pv(initial_state.r, initial_state.v, mu=EARTH.mu)
    a = float(elements.a)
    e = float(elements.eccen)
    if not np.isfinite(a) or a <= 0 or not 0 <= e < 1:
        raise ValueError("Closest-point calculation requires a bound elliptical orbit")

    # The ideal ellipse is fixed in GCRF; its center is offset from Earth.
    x_axis, y_axis = _perifocal_to_gcrf(
        [1, 0, 0], [0, 1, 0], elements.argp, elements.inclination, elements.raan
        )
    position = np.asarray(position, dtype=float)
    if position.shape != (3,) or not np.all(np.isfinite(position)):
        raise ValueError("position must be a finite three-component vector")

    b = a * math.sqrt(1.0 - e**2)
    x = (np.dot(position, x_axis) + a * e) / a
    y = np.dot(position, y_axis) / a
    b_ratio = b / a

    # Stationary distances on the ellipse form a quartic in tan(E / 2).
    # Compare every real root and E=pi so the chosen point is the global
    # minimum, including positions far from the orbit or near the ellipse center.
    shape_term = b_ratio**2 - 1.0
    coefficients = np.array([
        -b_ratio * y,
        2.0 * (shape_term + x),
        0.0,
        2.0 * (x - shape_term),
        b_ratio * y,
        ])
    coefficients = np.trim_zeros(coefficients, "b")
    anomalies = [0.0, math.pi]
    if len(coefficients) > 1:
        roots = np.polynomial.polynomial.polyroots(coefficients)
        anomalies.extend(2.0 * math.atan(root.real) for root in roots
                         if abs(root.imag) < 1e-8 * (1.0 + abs(root.real)))

    def distance_squared(anomaly):
        """
        Calculate the scaled in-plane distance to an ellipse point.

        In:
            anomaly (float) - eccentric anomaly [rad]
        Out:
            distance_squared (float) - squared distance divided by a²
        """
        return ((math.cos(anomaly) - x) ** 2
                + (b_ratio * math.sin(anomaly) - y) ** 2)

    anomaly = min(anomalies, key=distance_squared)
    cosine = math.cos(anomaly)
    sine = math.sin(anomaly)
    ideal_r = a * (cosine - e) * x_axis + b * sine * y_axis
    velocity_scale = math.sqrt(EARTH.mu / a) / (1.0 - e * cosine)
    ideal_v = velocity_scale * (-sine * x_axis + b_ratio * cosine * y_axis)
    return ideal_r, ideal_v


# SatelliteEnv.reset and step will call this when building an event observation.
# Add coast time and event type, then pass the result to observation_vector.
def orbit_event_observations(
        reference_initial_state,
        event_state, 
        event_name, 
        box_shape,
        run_config,
        control_config,
        ):
    """
    Compare the current state to the nearest point on the fixed ideal orbit.

    In:
        reference_initial_state (State) - unperturbed initial orbit [m, m/s]
        event_state     Current satellite state [m, m/s]
        event_name      Event label for the DQN observation
        box_shape       Scalar or three RTN half-widths in kilometres
        run_config      \
        control_config  / used for propagate_to_next_event()

    Out:
        Dictionary with position and inertial velocity differences projected
        onto the nearest ideal point's RTN axes, box half-widths in metres,
        and no-action time to the next decision in seconds. The time is stored
        under the existing key "time_to_next_event_s" for compatibility.
    """

    ideal_r, ideal_v = closest_ideal_orbit_state(reference_initial_state, event_state.r)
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

    # A no-action prediction from an orbital event reaches a midpoint decision
    # first. From a midpoint, the next decision is the next orbital event.
    time_to_decision = next_event_state.t - event_state.t
    if control_config.coast_midpoint_enabled and event_name != "coast_midpoint":
        time_to_decision *= 0.5
    
    return {
        "position_error_rtn_m": basis.T @ (event_state.r - ideal_r),
        # Inertial velocity difference projected onto RTN, not d(delta_r_RTN)/dt.
        "velocity_error_rtn_m_s": basis.T @ (event_state.v - ideal_v),
        "box_half_width_rtn_m": box * 1000.0,
        "time_to_next_event_s": time_to_decision,
        "event_type": event_name,
    }
