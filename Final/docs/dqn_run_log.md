# Satellite DQN training runs

Completed runs are appended below by `scripts/train_satellite_dqn.py`.
Add notes under each entry. Training time excludes saving the model and plot.
New model and plot filenames include the run name, seed, and completion time.
Older entries may point to files overwritten by earlier runs.

## satellite_dqn_test — 2026-12-09 08:46:25 UTC

- Seed: 42
- Episodes completed: 2000
- Training time: 78.11 s (1.30 min)
- Optimizer updates: 2429
- Mean episode return: -109.58546767293488
- Final optimizer loss: 4.057103633880615
- Model: `results/models/satellite_dqn/dqn_seed_42.pt`
- Plot: `results/images/satellite_dqn/satellite_dqn_test_seed_42.png`

**Simulation settings**

- Orbit: a=20000000.0 m, e=0.4, i=45.0 deg, RAAN=60.0 deg, argument of periapsis=90.0 deg, true anomaly=0.0 deg
- Spacecraft: mass=12.0 kg, area=1.0 m², drag coefficient=2.2, reflectivity coefficient=1.3
- Forces: ForceConfig(use_sun_gravity=False, use_moon_gravity=False, use_drag=False, use_solar_radiation_pressure=False, use_spaceweather=False, use_solid_tides=False, use_relativistic_correction=False, gravity_deg_ord=0)
- Start epoch: 2025-01-01T00:00:00+00:00
- Episode duration: 432000.0 s; output interval: 900.0 s
- Events: ascending_node, descending_node, apogee, perigee
- Event check interval: 900.0 s; box half-width: 4.0 km
- RTN actions [m/s]: ((0.0, 0.0, 0.0), (0.0, 0.0, 1.0), (0.0, 0.0, -1.0), (0.0, 0.0, 2.0), (0.0, 0.0, -2.0), (0.0, 0.0, 4.0), (0.0, 0.0, -4.0), (0.0, 0.05, 0.0), (0.0, -0.05, 0.0), (0.0, 0.1, 0.0), (0.0, -0.1, 0.0), (0.0, 0.25, 0.0), (0.0, -0.25, 0.0))

**Training settings**

- Maximum decisions per episode: 500; hidden width: 64
- Learning rate: 0.001; discount per event: 0.99
- Replay capacity: 20000; batch size: 256; warmup steps: 1000
- Target update interval: 500 steps
- Epsilon: start=1.0, end=0.05, decay steps=8000

**Notes**

- This was the first foundational run. It showed that despite huber loss dropping to a converged line, the reward is still not very good.
1. the results showed that no delta V was used, meaning it never is getting close to leaving the box
    a. fix by adding more forces?
2. my reward subtracts 10 for every non failure step. this was meant to be positive so just flip the sign. ill probably also decrease the value.
3. lack of logging info about if/why runs dropped

actions: next test "fixed_negative_reward" reversed the sign on the reward for +10 for finishing a step, and dropped it from 10-5. also episodes dropped from 2000->1000 for faster checks

## fixed_negative_reward — 2026-12-09 08:56:32 UTC

- Seed: 42
- Episodes completed: 2000
- Training time: 78.98 s (1.32 min)
- Optimizer updates: 2484
- Mean episode return: -98.74080887742407
- Final optimizer loss: 7.702241897583008
- Model: `results/models/satellite_dqn/dqn_seed_42.pt`
- Plot: `results/images/satellite_dqn/fixed_negative_reward_seed_42.png`

**Simulation settings**

- Orbit: a=20000000.0 m, e=0.4, i=45.0 deg, RAAN=60.0 deg, argument of periapsis=90.0 deg, true anomaly=0.0 deg
- Spacecraft: mass=12.0 kg, area=1.0 m², drag coefficient=2.2, reflectivity coefficient=1.3
- Forces: ForceConfig(use_sun_gravity=False, use_moon_gravity=False, use_drag=False, use_solar_radiation_pressure=False, use_spaceweather=False, use_solid_tides=False, use_relativistic_correction=False, gravity_deg_ord=0)
- Start epoch: 2025-01-01T00:00:00+00:00
- Episode duration: 432000.0 s; output interval: 900.0 s
- Events: ascending_node, descending_node, apogee, perigee
- Event check interval: 900.0 s; box half-width: 4.0 km
- RTN actions [m/s]: ((0.0, 0.0, 0.0), (0.0, 0.0, 1.0), (0.0, 0.0, -1.0), (0.0, 0.0, 2.0), (0.0, 0.0, -2.0), (0.0, 0.0, 4.0), (0.0, 0.0, -4.0), (0.0, 0.05, 0.0), (0.0, -0.05, 0.0), (0.0, 0.1, 0.0), (0.0, -0.1, 0.0), (0.0, 0.25, 0.0), (0.0, -0.25, 0.0))

**Training settings**

- Maximum decisions per episode: 500; hidden width: 64
- Learning rate: 0.001; discount per event: 0.99
- Replay capacity: 20000; batch size: 256; warmup steps: 1000
- Target update interval: 500 steps
- Epsilon: start=1.0, end=0.05, decay steps=8000

**Notes**

This one started to grow very slightly. I'm going to bump the reward +5 a bit more (back to 10) and turn on some of the forces before I start fiddling with anything of detail.

## forces_turned_on — 2026-12-09 09:00:54 UTC

- Seed: 42
- Episodes completed: 2000
- Training time: 55.53 s (0.93 min)
- Optimizer updates: 1001
- Mean episode return: -105.40101059895908
- Final optimizer loss: 0.0
- Model: `results/models/satellite_dqn/dqn_seed_42.pt`
- Plot: `results/images/satellite_dqn/forces_turned_on_seed_42.png`

**Simulation settings**

- Orbit: a=20000000.0 m, e=0.4, i=45.0 deg, RAAN=60.0 deg, argument of periapsis=90.0 deg, true anomaly=0.0 deg
- Spacecraft: mass=12.0 kg, area=1.0 m², drag coefficient=2.2, reflectivity coefficient=1.3
- Forces: ForceConfig(use_sun_gravity=True, use_moon_gravity=True, use_drag=True, use_solar_radiation_pressure=True, use_spaceweather=True, use_solid_tides=True, use_relativistic_correction=True, gravity_deg_ord=8)
- Start epoch: 2025-01-01T00:00:00+00:00
- Episode duration: 432000.0 s; output interval: 900.0 s
- Events: ascending_node, descending_node, apogee, perigee
- Event check interval: 900.0 s; box half-width: 4.0 km
- RTN actions [m/s]: ((0.0, 0.0, 0.0), (0.0, 0.0, 1.0), (0.0, 0.0, -1.0), (0.0, 0.0, 2.0), (0.0, 0.0, -2.0), (0.0, 0.0, 4.0), (0.0, 0.0, -4.0), (0.0, 0.05, 0.0), (0.0, -0.05, 0.0), (0.0, 0.1, 0.0), (0.0, -0.1, 0.0), (0.0, 0.25, 0.0), (0.0, -0.25, 0.0))

**Training settings**

- Maximum decisions per episode: 500; hidden width: 64
- Learning rate: 0.001; discount per event: 0.99
- Replay capacity: 20000; batch size: 256; warmup steps: 1000
- Target update interval: 500 steps
- Epsilon: start=1.0, end=0.05, decay steps=8000

**Notes**

it got worse :(
Going forward I need to get more data about if/when/how stuff is truncating)

I added an initial movement to the sim to encourage maneuvers, dropped the cost of moving, and raised the survival cost a bit back to 10.
## added_initial_pertubation

- Seed: 42
- Episodes completed: 2000
- Training time: 94.64 s (1.58 min)
- Optimizer updates: 1001
- Mean episode return: -105.8948895862512
- Final optimizer loss: 0.0
- Model: `results/models/satellite_dqn/dqn_seed_42.pt`
- Plot: `results/images/satellite_dqn/added_initial_pertubation_seed_42.png`

**Simulation settings**

- Orbit: a=20000000.0 m, e=0.4, i=45.0 deg, RAAN=60.0 deg, argument of periapsis=90.0 deg, true anomaly=0.0 deg
- Spacecraft: mass=12.0 kg, area=1.0 m², drag coefficient=2.2, reflectivity coefficient=1.3
- Forces: ForceConfig(use_sun_gravity=True, use_moon_gravity=True, use_drag=True, use_solar_radiation_pressure=True, use_spaceweather=True, use_solid_tides=True, use_relativistic_correction=True, gravity_deg_ord=8)
- Start epoch: 2025-01-01T00:00:00+00:00
- Episode duration: 432000.0 s; output interval: 900.0 s
- Events: ascending_node, descending_node, apogee, perigee
- Event check interval: 900.0 s; box half-width: 4.0 km
- RTN actions [m/s]: ((0.0, 0.0, 0.0), (0.0, 0.0, 1.0), (0.0, 0.0, -1.0), (0.0, 0.0, 2.0), (0.0, 0.0, -2.0), (0.0, 0.0, 4.0), (0.0, 0.0, -4.0), (0.0, 0.05, 0.0), (0.0, -0.05, 0.0), (0.0, 0.1, 0.0), (0.0, -0.1, 0.0), (0.0, 0.25, 0.0), (0.0, -0.25, 0.0))
- Initial RTN disturbance [m/s]: (0.0, 0.5, 1.0)

**Training settings**

- Maximum decisions per episode: 500; hidden width: 64
- Learning rate: 0.001; discount per event: 0.99
- Replay capacity: 20000; batch size: 256; warmup steps: 1000
- Target update interval: 500 steps
- Epsilon: start=1.0, end=0.05, decay steps=8000

**Notes**

- Add notes here.

## smaller initial move test

- Seed: 42
- Episodes completed: 2000
- Training time: 94.41 s (1.57 min)
- Optimizer updates: 1001
- Mean episode return: -105.37546565004115
- Final optimizer loss: 0.0
- Model: `results/models/satellite_dqn/dqn_seed_42.pt`
- Plot: `results/images/satellite_dqn/smaller initial move test_seed_42.png`

**Simulation settings**

- Orbit: a=20000000.0 m, e=0.4, i=45.0 deg, RAAN=60.0 deg, argument of periapsis=90.0 deg, true anomaly=0.0 deg
- Spacecraft: mass=12.0 kg, area=1.0 m², drag coefficient=2.2, reflectivity coefficient=1.3
- Forces: ForceConfig(use_sun_gravity=True, use_moon_gravity=True, use_drag=True, use_solar_radiation_pressure=True, use_spaceweather=True, use_solid_tides=True, use_relativistic_correction=True, gravity_deg_ord=8)
- Start epoch: 2025-01-01T00:00:00+00:00
- Episode duration: 432000.0 s; output interval: 900.0 s
- Events: ascending_node, descending_node, apogee, perigee
- Event check interval: 900.0 s; box half-width: 4.0 km
- RTN actions [m/s]: ((0.0, 0.0, 0.0), (0.0, 0.0, 1.0), (0.0, 0.0, -1.0), (0.0, 0.0, 2.0), (0.0, 0.0, -2.0), (0.0, 0.0, 4.0), (0.0, 0.0, -4.0), (0.0, 0.05, 0.0), (0.0, -0.05, 0.0), (0.0, 0.1, 0.0), (0.0, -0.1, 0.0), (0.0, 0.25, 0.0), (0.0, -0.25, 0.0))
- Initial RTN disturbance [m/s]: (0.0, 0.1, 0.0)

**Training settings**

- Maximum decisions per episode: 500; hidden width: 64
- Learning rate: 0.001; discount per event: 0.99
- Replay capacity: 20000; batch size: 256; warmup steps: 1000
- Target update interval: 500 steps
- Epsilon: start=1.0, end=0.05, decay steps=8000

**Notes**

- Add notes here.

## smaller initial move test

- Seed: 42
- Episodes completed: 500
- Training time: 28.13 s (0.47 min)
- Optimizer updates: 0
- Mean episode return: -97.94024170667214
- Final optimizer loss: None
- Model: `results/models/satellite_dqn/dqn_seed_42.pt`
- Plot: `results/images/satellite_dqn/smaller initial move test_seed_42.png`

**Simulation settings**

- Orbit: a=20000000.0 m, e=0.4, i=45.0 deg, RAAN=60.0 deg, argument of periapsis=90.0 deg, true anomaly=359.0 deg
- Spacecraft: mass=12.0 kg, area=1.0 m², drag coefficient=2.2, reflectivity coefficient=1.3
- Forces: ForceConfig(use_sun_gravity=True, use_moon_gravity=True, use_drag=True, use_solar_radiation_pressure=True, use_spaceweather=True, use_solid_tides=True, use_relativistic_correction=True, gravity_deg_ord=8)
- Start epoch: 2025-01-01T00:00:00+00:00
- Episode duration: 432000.0 s; output interval: 900.0 s
- Events: ascending_node, descending_node, apogee, perigee
- Event check interval: 900.0 s; box half-width: 4.0 km
- RTN actions [m/s]: ((0.0, 0.0, 0.0), (0.0, 0.0, 1.0), (0.0, 0.0, -1.0), (0.0, 0.0, 2.0), (0.0, 0.0, -2.0), (0.0, 0.0, 4.0), (0.0, 0.0, -4.0), (0.0, 0.05, 0.0), (0.0, -0.05, 0.0), (0.0, 0.1, 0.0), (0.0, -0.1, 0.0), (0.0, 0.25, 0.0), (0.0, -0.25, 0.0))
- Initial RTN disturbance [m/s]: (0.0, 0.5, 1.0)

**Training settings**

- Maximum decisions per episode: 500; hidden width: 64
- Learning rate: 0.001; discount per event: 0.99
- Replay capacity: 20000; batch size: 256; warmup steps: 1000
- Target update interval: 500 steps
- Epsilon: start=1.0, end=0.05, decay steps=8000

**Notes**

- Add notes here.

--------------------------------------------------------------------------------

## smaller initial move test

- Seed: 42
- Episodes completed: 500
- Training time: 32.16 s (0.54 min)
- Optimizer updates: 17
- Mean episode return: -93.49523901015264
- Final optimizer loss: 56.26787567138672
- Model: `results/models/satellite_dqn/dqn_seed_42.pt`
- Plot: `results/images/satellite_dqn/smaller initial move test_seed_42.png`

**Simulation settings**

- Orbit: a=20000000.0 m, e=0.4, i=45.0 deg, RAAN=60.0 deg, argument of periapsis=90.0 deg, true anomaly=359.0 deg
- Spacecraft: mass=12.0 kg, area=1.0 m², drag coefficient=2.2, reflectivity coefficient=1.3
- Forces: ForceConfig(use_sun_gravity=True, use_moon_gravity=True, use_drag=True, use_solar_radiation_pressure=True, use_spaceweather=True, use_solid_tides=True, use_relativistic_correction=True, gravity_deg_ord=8)
- Start epoch: 2025-01-01T00:00:00+00:00
- Episode duration: 432000.0 s; output interval: 900.0 s
- Events: ascending_node, descending_node, apogee, perigee
- Event check interval: 900.0 s; box half-width: 4.0 km
- RTN actions [m/s]: ((0.0, 0.0, 0.0), (0.0, 0.0, 1.0), (0.0, 0.0, -1.0), (0.0, 0.0, 2.0), (0.0, 0.0, -2.0), (0.0, 0.0, 4.0), (0.0, 0.0, -4.0), (0.0, 0.05, 0.0), (0.0, -0.05, 0.0), (0.0, 0.1, 0.0), (0.0, -0.1, 0.0), (0.0, 0.25, 0.0), (0.0, -0.25, 0.0))
- Initial RTN disturbance [m/s]: (0.0, 0.0, 1.0)

**Training settings**

- Maximum decisions per episode: 1000; hidden width: 64
- Learning rate: 0.001; discount per event: 0.99
- Replay capacity: 20000; batch size: 256; warmup steps: 1000
- Target update interval: 500 steps
- Epsilon: start=1.0, end=0.05, decay steps=8000

**Notes**

- Add notes here.

--------------------------------------------------------------------------------

## large_action_set_test

- Seed: 42
- Episodes completed: 2000
- Training time: 76.35 s (1.27 min)
- Optimizer updates: 2299
- Mean episode return: -96.38552960046893
- Final optimizer loss: 1.5259251594543457
- Model: `results/models/satellite_dqn/dqn_seed_42.pt`
- Plot: `results/images/satellite_dqn/large_action_set_test_seed_42.png`

**Simulation settings**

- Orbit: a=20000000.0 m, e=0.4, i=45.0 deg, RAAN=60.0 deg, argument of periapsis=90.0 deg, true anomaly=359.0 deg
- Spacecraft: mass=12.0 kg, area=1.0 m², drag coefficient=2.2, reflectivity coefficient=1.3
- Forces: ForceConfig(use_sun_gravity=True, use_moon_gravity=True, use_drag=True, use_solar_radiation_pressure=True, use_spaceweather=True, use_solid_tides=True, use_relativistic_correction=True, gravity_deg_ord=8)
- Start epoch: 2025-01-01T00:00:00+00:00
- Episode duration: 432000.0 s; output interval: 900.0 s
- Events: ascending_node, descending_node, apogee, perigee
- Event check interval: 900.0 s; box half-width: 4.0 km
- RTN actions [m/s]: ((0.0, 0.0, 0.0), (0.0, -2.0, -4.0), (0.0, -2.0, -2.0), (0.0, -2.0, -1.0), (0.0, -2.0, -0.5), (0.0, -2.0, -0.25), (0.0, -2.0, -0.1), (0.0, -2.0, 0.0), (0.0, -2.0, 0.1), (0.0, -2.0, 0.25), (0.0, -2.0, 0.5), (0.0, -2.0, 1.0), (0.0, -2.0, 2.0), (0.0, -2.0, 4.0), (0.0, -1.0, -4.0), (0.0, -1.0, -2.0), (0.0, -1.0, -1.0), (0.0, -1.0, -0.5), (0.0, -1.0, -0.25), (0.0, -1.0, -0.1), (0.0, -1.0, 0.0), (0.0, -1.0, 0.1), (0.0, -1.0, 0.25), (0.0, -1.0, 0.5), (0.0, -1.0, 1.0), (0.0, -1.0, 2.0), (0.0, -1.0, 4.0), (0.0, -0.5, -4.0), (0.0, -0.5, -2.0), (0.0, -0.5, -1.0), (0.0, -0.5, -0.5), (0.0, -0.5, -0.25), (0.0, -0.5, -0.1), (0.0, -0.5, 0.0), (0.0, -0.5, 0.1), (0.0, -0.5, 0.25), (0.0, -0.5, 0.5), (0.0, -0.5, 1.0), (0.0, -0.5, 2.0), (0.0, -0.5, 4.0), (0.0, -0.3, -4.0), (0.0, -0.3, -2.0), (0.0, -0.3, -1.0), (0.0, -0.3, -0.5), (0.0, -0.3, -0.25), (0.0, -0.3, -0.1), (0.0, -0.3, 0.0), (0.0, -0.3, 0.1), (0.0, -0.3, 0.25), (0.0, -0.3, 0.5), (0.0, -0.3, 1.0), (0.0, -0.3, 2.0), (0.0, -0.3, 4.0), (0.0, -0.25, -4.0), (0.0, -0.25, -2.0), (0.0, -0.25, -1.0), (0.0, -0.25, -0.5), (0.0, -0.25, -0.25), (0.0, -0.25, -0.1), (0.0, -0.25, 0.0), (0.0, -0.25, 0.1), (0.0, -0.25, 0.25), (0.0, -0.25, 0.5), (0.0, -0.25, 1.0), (0.0, -0.25, 2.0), (0.0, -0.25, 4.0), (0.0, -0.1, -4.0), (0.0, -0.1, -2.0), (0.0, -0.1, -1.0), (0.0, -0.1, -0.5), (0.0, -0.1, -0.25), (0.0, -0.1, -0.1), (0.0, -0.1, 0.0), (0.0, -0.1, 0.1), (0.0, -0.1, 0.25), (0.0, -0.1, 0.5), (0.0, -0.1, 1.0), (0.0, -0.1, 2.0), (0.0, -0.1, 4.0), (0.0, -0.05, -4.0), (0.0, -0.05, -2.0), (0.0, -0.05, -1.0), (0.0, -0.05, -0.5), (0.0, -0.05, -0.25), (0.0, -0.05, -0.1), (0.0, -0.05, 0.0), (0.0, -0.05, 0.1), (0.0, -0.05, 0.25), (0.0, -0.05, 0.5), (0.0, -0.05, 1.0), (0.0, -0.05, 2.0), (0.0, -0.05, 4.0), (0.0, 0.0, -4.0), (0.0, 0.0, -2.0), (0.0, 0.0, -1.0), (0.0, 0.0, -0.5), (0.0, 0.0, -0.25), (0.0, 0.0, -0.1), (0.0, 0.0, 0.1), (0.0, 0.0, 0.25), (0.0, 0.0, 0.5), (0.0, 0.0, 1.0), (0.0, 0.0, 2.0), (0.0, 0.0, 4.0), (0.0, 0.05, -4.0), (0.0, 0.05, -2.0), (0.0, 0.05, -1.0), (0.0, 0.05, -0.5), (0.0, 0.05, -0.25), (0.0, 0.05, -0.1), (0.0, 0.05, 0.0), (0.0, 0.05, 0.1), (0.0, 0.05, 0.25), (0.0, 0.05, 0.5), (0.0, 0.05, 1.0), (0.0, 0.05, 2.0), (0.0, 0.05, 4.0), (0.0, 0.1, -4.0), (0.0, 0.1, -2.0), (0.0, 0.1, -1.0), (0.0, 0.1, -0.5), (0.0, 0.1, -0.25), (0.0, 0.1, -0.1), (0.0, 0.1, 0.0), (0.0, 0.1, 0.1), (0.0, 0.1, 0.25), (0.0, 0.1, 0.5), (0.0, 0.1, 1.0), (0.0, 0.1, 2.0), (0.0, 0.1, 4.0), (0.0, 0.25, -4.0), (0.0, 0.25, -2.0), (0.0, 0.25, -1.0), (0.0, 0.25, -0.5), (0.0, 0.25, -0.25), (0.0, 0.25, -0.1), (0.0, 0.25, 0.0), (0.0, 0.25, 0.1), (0.0, 0.25, 0.25), (0.0, 0.25, 0.5), (0.0, 0.25, 1.0), (0.0, 0.25, 2.0), (0.0, 0.25, 4.0), (0.0, 0.3, -4.0), (0.0, 0.3, -2.0), (0.0, 0.3, -1.0), (0.0, 0.3, -0.5), (0.0, 0.3, -0.25), (0.0, 0.3, -0.1), (0.0, 0.3, 0.0), (0.0, 0.3, 0.1), (0.0, 0.3, 0.25), (0.0, 0.3, 0.5), (0.0, 0.3, 1.0), (0.0, 0.3, 2.0), (0.0, 0.3, 4.0), (0.0, 0.5, -4.0), (0.0, 0.5, -2.0), (0.0, 0.5, -1.0), (0.0, 0.5, -0.5), (0.0, 0.5, -0.25), (0.0, 0.5, -0.1), (0.0, 0.5, 0.0), (0.0, 0.5, 0.1), (0.0, 0.5, 0.25), (0.0, 0.5, 0.5), (0.0, 0.5, 1.0), (0.0, 0.5, 2.0), (0.0, 0.5, 4.0), (0.0, 1.0, -4.0), (0.0, 1.0, -2.0), (0.0, 1.0, -1.0), (0.0, 1.0, -0.5), (0.0, 1.0, -0.25), (0.0, 1.0, -0.1), (0.0, 1.0, 0.0), (0.0, 1.0, 0.1), (0.0, 1.0, 0.25), (0.0, 1.0, 0.5), (0.0, 1.0, 1.0), (0.0, 1.0, 2.0), (0.0, 1.0, 4.0), (0.0, 2.0, -4.0), (0.0, 2.0, -2.0), (0.0, 2.0, -1.0), (0.0, 2.0, -0.5), (0.0, 2.0, -0.25), (0.0, 2.0, -0.1), (0.0, 2.0, 0.0), (0.0, 2.0, 0.1), (0.0, 2.0, 0.25), (0.0, 2.0, 0.5), (0.0, 2.0, 1.0), (0.0, 2.0, 2.0), (0.0, 2.0, 4.0))
- Event action restrictions enabled: False
- Initial RTN disturbance [m/s]: (0.0, 0.0, 1.0)

**Training settings**

- Maximum decisions per episode: 1000; hidden width: 64
- Learning rate: 0.001; discount per event: 0.99
- Replay capacity: 20000; batch size: 256; warmup steps: 1000
- Target update interval: 500 steps
- Epsilon: start=1.0, end=0.05, decay steps=8000

**Notes**

- Add notes here.

--------------------------------------------------------------------------------

## reduced_grid_degree2

- Seed: 42
- Episodes completed: 3000
- Training time: 158.08 s (2.63 min)
- Optimizer updates: 6766
- Mean episode return: -88.82695345755907
- Final optimizer loss: 3.3145883083343506
- Model: `results/models/satellite_dqn/dqn_reduced_grid_degree2_seed_42_20261210T095417_621273Z.pt`
- Plot: `results/images/satellite_dqn/reduced_grid_degree2_seed_42_20261210T095417_621273Z.png`

**Simulation settings**

- Orbit: a=20000000.0 m, e=0.4, i=45.0 deg, RAAN=60.0 deg, argument of periapsis=90.0 deg, true anomaly=359.0 deg
- Spacecraft: mass=12.0 kg, area=1.0 m², drag coefficient=2.2, reflectivity coefficient=1.3
- Forces: ForceConfig(use_sun_gravity=True, use_moon_gravity=True, use_drag=True, use_solar_radiation_pressure=True, use_spaceweather=True, use_solid_tides=True, use_relativistic_correction=True, gravity_deg_ord=2)
- Start epoch: 2025-01-01T00:00:00+00:00
- Episode duration: 432000.0 s; output interval: 900.0 s
- Events: ascending_node, descending_node, apogee, perigee
- Event check interval: 900.0 s; box half-width: 4.0 km
- RTN actions [m/s]: ((0.0, 0.0, 0.0), (0.0, -1.0, -2.0), (0.0, -1.0, -1.0), (0.0, -1.0, -0.8), (0.0, -1.0, -0.5), (0.0, -1.0, 0.0), (0.0, -1.0, 0.5), (0.0, -1.0, 0.8), (0.0, -1.0, 1.0), (0.0, -1.0, 2.0), (0.0, -0.5, -2.0), (0.0, -0.5, -1.0), (0.0, -0.5, -0.8), (0.0, -0.5, -0.5), (0.0, -0.5, 0.0), (0.0, -0.5, 0.5), (0.0, -0.5, 0.8), (0.0, -0.5, 1.0), (0.0, -0.5, 2.0), (0.0, -0.3, -2.0), (0.0, -0.3, -1.0), (0.0, -0.3, -0.8), (0.0, -0.3, -0.5), (0.0, -0.3, 0.0), (0.0, -0.3, 0.5), (0.0, -0.3, 0.8), (0.0, -0.3, 1.0), (0.0, -0.3, 2.0), (0.0, -0.25, -2.0), (0.0, -0.25, -1.0), (0.0, -0.25, -0.8), (0.0, -0.25, -0.5), (0.0, -0.25, 0.0), (0.0, -0.25, 0.5), (0.0, -0.25, 0.8), (0.0, -0.25, 1.0), (0.0, -0.25, 2.0), (0.0, 0.0, -2.0), (0.0, 0.0, -1.0), (0.0, 0.0, -0.8), (0.0, 0.0, -0.5), (0.0, 0.0, 0.5), (0.0, 0.0, 0.8), (0.0, 0.0, 1.0), (0.0, 0.0, 2.0), (0.0, 0.25, -2.0), (0.0, 0.25, -1.0), (0.0, 0.25, -0.8), (0.0, 0.25, -0.5), (0.0, 0.25, 0.0), (0.0, 0.25, 0.5), (0.0, 0.25, 0.8), (0.0, 0.25, 1.0), (0.0, 0.25, 2.0), (0.0, 0.3, -2.0), (0.0, 0.3, -1.0), (0.0, 0.3, -0.8), (0.0, 0.3, -0.5), (0.0, 0.3, 0.0), (0.0, 0.3, 0.5), (0.0, 0.3, 0.8), (0.0, 0.3, 1.0), (0.0, 0.3, 2.0), (0.0, 0.5, -2.0), (0.0, 0.5, -1.0), (0.0, 0.5, -0.8), (0.0, 0.5, -0.5), (0.0, 0.5, 0.0), (0.0, 0.5, 0.5), (0.0, 0.5, 0.8), (0.0, 0.5, 1.0), (0.0, 0.5, 2.0), (0.0, 1.0, -2.0), (0.0, 1.0, -1.0), (0.0, 1.0, -0.8), (0.0, 1.0, -0.5), (0.0, 1.0, 0.0), (0.0, 1.0, 0.5), (0.0, 1.0, 0.8), (0.0, 1.0, 1.0), (0.0, 1.0, 2.0))
- Event action restrictions enabled: False
- Initial RTN disturbance [m/s]: (0.0, 0.0, 1.0)

**Training settings**

- Maximum decisions per episode: 1000; hidden width: 64
- Learning rate: 0.001; discount per event: 0.99
- Replay capacity: 20000; batch size: 128; warmup steps: 500
- Target update interval: 250 steps
- Epsilon: start=1.0, end=0.05, decay steps=4000
- Greedy evaluation interval: 25 episodes

**Greedy evaluations**

- Episode 25 (training steps 42): survival 2160.5 s from initial epoch; 1 decisions; box violation; failure axes N; delta-v 2.236 m/s; return -101.08
- Episode 50 (training steps 81): survival 2160.5 s from initial epoch; 1 decisions; box violation; failure axes N; delta-v 2.236 m/s; return -101.08
- Episode 75 (training steps 120): survival 2160.5 s from initial epoch; 1 decisions; box violation; failure axes N; delta-v 2.236 m/s; return -101.08
- Episode 100 (training steps 161): survival 2160.5 s from initial epoch; 1 decisions; box violation; failure axes N; delta-v 2.236 m/s; return -101.08
- Episode 125 (training steps 204): survival 2160.5 s from initial epoch; 1 decisions; box violation; failure axes N; delta-v 2.236 m/s; return -101.08
- Episode 150 (training steps 248): survival 2160.5 s from initial epoch; 1 decisions; box violation; failure axes N; delta-v 2.236 m/s; return -101.08
- Episode 175 (training steps 293): survival 2160.5 s from initial epoch; 1 decisions; box violation; failure axes N; delta-v 2.236 m/s; return -101.08
- Episode 200 (training steps 334): survival 2160.5 s from initial epoch; 1 decisions; box violation; failure axes N; delta-v 2.236 m/s; return -101.08
- Episode 225 (training steps 378): survival 2160.5 s from initial epoch; 1 decisions; box violation; failure axes N; delta-v 2.236 m/s; return -101.08
- Episode 250 (training steps 419): survival 2160.5 s from initial epoch; 1 decisions; box violation; failure axes N; delta-v 2.236 m/s; return -101.08
- Episode 275 (training steps 464): survival 2160.5 s from initial epoch; 1 decisions; box violation; failure axes N; delta-v 2.236 m/s; return -101.08
- Episode 300 (training steps 502): survival 2160.5 s from initial epoch; 1 decisions; box violation; failure axes N; delta-v 2.236 m/s; return -101.08
- Episode 325 (training steps 548): survival 5689.1 s from initial epoch; 2 decisions; box violation; failure axes R; delta-v 1.676 m/s; return -92.35
- Episode 350 (training steps 592): survival 5686.1 s from initial epoch; 2 decisions; box violation; failure axes R; delta-v 1.956 m/s; return -92.15
- Episode 375 (training steps 639): survival 5688.4 s from initial epoch; 2 decisions; box violation; failure axes R; delta-v 1.059 m/s; return -92.36
- Episode 400 (training steps 683): survival 5689.0 s from initial epoch; 2 decisions; box violation; failure axes R; delta-v 1.118 m/s; return -92.40
- Episode 425 (training steps 731): survival 9894.8 s from initial epoch; 2 decisions; box violation; failure axes R; delta-v 1.443 m/s; return -91.48
- Episode 450 (training steps 780): survival 5688.0 s from initial epoch; 2 decisions; box violation; failure axes R, N; delta-v 1.354 m/s; return -94.80
- Episode 475 (training steps 826): survival 18314.7 s from initial epoch; 3 decisions; box violation; failure axes N; delta-v 1.666 m/s; return -82.03
- Episode 500 (training steps 871): survival 18315.9 s from initial epoch; 3 decisions; box violation; failure axes N; delta-v 1.838 m/s; return -82.58
- Episode 525 (training steps 914): survival 5689.0 s from initial epoch; 2 decisions; box violation; failure axes R; delta-v 1.118 m/s; return -92.40
- Episode 550 (training steps 958): survival 29602.0 s from initial epoch; 5 decisions; box violation; failure axes N; delta-v 2.885 m/s; return -62.88
- Episode 575 (training steps 1008): survival 16206.5 s from initial epoch; 3 decisions; box violation; failure axes R, N; delta-v 2.942 m/s; return -84.47
- Episode 600 (training steps 1050): survival 7791.7 s from initial epoch; 2 decisions; box violation; failure axes N; delta-v 3.134 m/s; return -92.80
- Episode 625 (training steps 1092): survival 5684.0 s from initial epoch; 2 decisions; box violation; failure axes R; delta-v 2.458 m/s; return -94.11
- Episode 650 (training steps 1136): survival 5683.9 s from initial epoch; 2 decisions; box violation; failure axes R; delta-v 2.325 m/s; return -94.00
- Episode 675 (training steps 1179): survival 5684.7 s from initial epoch; 2 decisions; box violation; failure axes R; delta-v 2.214 m/s; return -94.22
- Episode 700 (training steps 1226): survival 5685.4 s from initial epoch; 2 decisions; box violation; failure axes R; delta-v 1.997 m/s; return -94.02
- Episode 725 (training steps 1272): survival 5689.4 s from initial epoch; 2 decisions; box violation; failure axes R; delta-v 1.709 m/s; return -92.80
- Episode 750 (training steps 1319): survival 5688.6 s from initial epoch; 2 decisions; box violation; failure axes R; delta-v 1.831 m/s; return -92.63
- Episode 775 (training steps 1364): survival 5687.4 s from initial epoch; 2 decisions; box violation; failure axes N; delta-v 4.016 m/s; return -93.02
- Episode 800 (training steps 1409): survival 16208.2 s from initial epoch; 3 decisions; box violation; failure axes N; delta-v 3.692 m/s; return -82.71
- Episode 825 (training steps 1454): survival 14101.0 s from initial epoch; 2 decisions; box violation; failure axes R; delta-v 2.723 m/s; return -92.61
- Episode 850 (training steps 1498): survival 5686.1 s from initial epoch; 2 decisions; box violation; failure axes N; delta-v 4.084 m/s; return -93.01
- Episode 875 (training steps 1539): survival 5689.4 s from initial epoch; 2 decisions; box violation; failure axes R, N; delta-v 2.312 m/s; return -95.90
- Episode 900 (training steps 1585): survival 7785.6 s from initial epoch; 2 decisions; box violation; failure axes R, N; delta-v 2.121 m/s; return -94.93
- Episode 925 (training steps 1628): survival 9894.7 s from initial epoch; 2 decisions; box violation; failure axes R; delta-v 0.707 m/s; return -91.99
- Episode 950 (training steps 1675): survival 5689.4 s from initial epoch; 2 decisions; box violation; failure axes R; delta-v 2.088 m/s; return -92.95
- Episode 975 (training steps 1724): survival 12004.9 s from initial epoch; 2 decisions; box violation; failure axes R; delta-v 1.614 m/s; return -91.42
- Episode 1000 (training steps 1767): survival 18315.6 s from initial epoch; 3 decisions; box violation; failure axes N; delta-v 2.562 m/s; return -83.49
- Episode 1025 (training steps 1819): survival 18315.9 s from initial epoch; 3 decisions; box violation; failure axes N; delta-v 1.838 m/s; return -82.58
- Episode 1050 (training steps 1867): survival 22520.7 s from initial epoch; 3 decisions; box violation; failure axes N; delta-v 0.750 m/s; return -82.79
- Episode 1075 (training steps 1920): survival 7793.5 s from initial epoch; 2 decisions; box violation; failure axes R; delta-v 2.000 m/s; return -91.69
- Episode 1100 (training steps 1970): survival 28885.4 s from initial epoch; 5 decisions; box violation; failure axes N; delta-v 3.273 m/s; return -64.62
- Episode 1125 (training steps 2023): survival 5690.3 s from initial epoch; 2 decisions; box violation; failure axes R; delta-v 1.414 m/s; return -95.06
- Episode 1150 (training steps 2072): survival 18312.2 s from initial epoch; 3 decisions; box violation; failure axes N; delta-v 1.677 m/s; return -82.35
- Episode 1175 (training steps 2127): survival 18311.2 s from initial epoch; 3 decisions; box violation; failure axes N; delta-v 2.121 m/s; return -83.12
- Episode 1200 (training steps 2172): survival 7789.3 s from initial epoch; 2 decisions; box violation; failure axes R; delta-v 1.677 m/s; return -91.27
- Episode 1225 (training steps 2222): survival 9897.0 s from initial epoch; 2 decisions; box violation; failure axes R; delta-v 1.383 m/s; return -91.35
- Episode 1250 (training steps 2270): survival 22520.7 s from initial epoch; 3 decisions; box violation; failure axes N; delta-v 0.750 m/s; return -82.79
- Episode 1275 (training steps 2320): survival 22520.7 s from initial epoch; 3 decisions; box violation; failure axes N; delta-v 0.750 m/s; return -82.79
- Episode 1300 (training steps 2384): survival 16206.5 s from initial epoch; 3 decisions; box violation; failure axes R; delta-v 1.873 m/s; return -82.85
- Episode 1325 (training steps 2432): survival 16206.6 s from initial epoch; 3 decisions; box violation; failure axes R; delta-v 2.145 m/s; return -82.73
- Episode 1350 (training steps 2481): survival 16206.5 s from initial epoch; 3 decisions; box violation; failure axes R; delta-v 1.873 m/s; return -82.85
- Episode 1375 (training steps 2545): survival 18311.5 s from initial epoch; 3 decisions; box violation; failure axes N; delta-v 2.259 m/s; return -83.37
- Episode 1400 (training steps 2596): survival 16206.6 s from initial epoch; 3 decisions; box violation; failure axes R; delta-v 2.334 m/s; return -82.70
- Episode 1425 (training steps 2645): survival 16206.5 s from initial epoch; 3 decisions; box violation; failure axes R; delta-v 2.004 m/s; return -83.03
- Episode 1450 (training steps 2691): survival 16206.6 s from initial epoch; 3 decisions; box violation; failure axes R; delta-v 1.749 m/s; return -82.77
- Episode 1475 (training steps 2740): survival 18311.5 s from initial epoch; 3 decisions; box violation; failure axes N; delta-v 2.321 m/s; return -82.73
- Episode 1500 (training steps 2792): survival 16206.6 s from initial epoch; 3 decisions; box violation; failure axes R; delta-v 1.749 m/s; return -82.77
- Episode 1525 (training steps 2854): survival 18311.6 s from initial epoch; 3 decisions; box violation; failure axes N; delta-v 2.004 m/s; return -82.63
- Episode 1550 (training steps 2904): survival 18311.5 s from initial epoch; 3 decisions; box violation; failure axes N; delta-v 1.725 m/s; return -82.96
- Episode 1575 (training steps 2963): survival 16206.6 s from initial epoch; 3 decisions; box violation; failure axes R; delta-v 1.749 m/s; return -82.77
- Episode 1600 (training steps 3020): survival 16206.6 s from initial epoch; 3 decisions; box violation; failure axes R; delta-v 2.021 m/s; return -82.65
- Episode 1625 (training steps 3074): survival 18311.3 s from initial epoch; 3 decisions; box violation; failure axes N; delta-v 2.732 m/s; return -84.07
- Episode 1650 (training steps 3129): survival 26045.2 s from initial epoch; 4 decisions; box violation; failure axes R; delta-v 2.563 m/s; return -72.64
- Episode 1675 (training steps 3187): survival 16206.9 s from initial epoch; 3 decisions; box violation; failure axes R; delta-v 2.276 m/s; return -82.08
- Episode 1700 (training steps 3240): survival 16206.6 s from initial epoch; 3 decisions; box violation; failure axes R; delta-v 2.292 m/s; return -82.91
- Episode 1725 (training steps 3298): survival 18311.5 s from initial epoch; 3 decisions; box violation; failure axes N; delta-v 2.321 m/s; return -82.73
- Episode 1750 (training steps 3357): survival 26045.4 s from initial epoch; 4 decisions; box violation; failure axes R; delta-v 3.035 m/s; return -72.66
- Episode 1775 (training steps 3417): survival 22520.2 s from initial epoch; 3 decisions; box violation; failure axes N; delta-v 1.721 m/s; return -82.66
- Episode 1800 (training steps 3486): survival 16206.9 s from initial epoch; 3 decisions; box violation; failure axes R; delta-v 2.004 m/s; return -82.11
- Episode 1825 (training steps 3538): survival 20415.9 s from initial epoch; 3 decisions; box violation; failure axes N; delta-v 1.442 m/s; return -82.59
- Episode 1850 (training steps 3599): survival 20416.3 s from initial epoch; 3 decisions; box violation; failure axes R; delta-v 2.086 m/s; return -82.15
- Episode 1875 (training steps 3651): survival 26045.3 s from initial epoch; 4 decisions; box violation; failure axes R; delta-v 2.842 m/s; return -72.59
- Episode 1900 (training steps 3708): survival 26045.3 s from initial epoch; 4 decisions; box violation; failure axes R; delta-v 2.842 m/s; return -72.59
- Episode 1925 (training steps 3764): survival 26045.2 s from initial epoch; 4 decisions; box violation; failure axes R; delta-v 2.563 m/s; return -72.64
- Episode 1950 (training steps 3831): survival 28884.0 s from initial epoch; 5 decisions; box violation; failure axes N; delta-v 4.142 m/s; return -65.33
- Episode 1975 (training steps 3903): survival 29594.1 s from initial epoch; 5 decisions; box violation; failure axes N; delta-v 4.527 m/s; return -64.66
- Episode 2000 (training steps 3967): survival 28883.9 s from initial epoch; 5 decisions; box violation; failure axes N; delta-v 3.862 m/s; return -65.46
- Episode 2025 (training steps 4041): survival 29594.3 s from initial epoch; 5 decisions; box violation; failure axes N; delta-v 3.953 m/s; return -63.44
- Episode 2050 (training steps 4108): survival 28884.0 s from initial epoch; 5 decisions; box violation; failure axes N; delta-v 4.142 m/s; return -65.33
- Episode 2075 (training steps 4176): survival 28884.0 s from initial epoch; 5 decisions; box violation; failure axes N; delta-v 4.142 m/s; return -65.33
- Episode 2100 (training steps 4248): survival 28884.0 s from initial epoch; 5 decisions; box violation; failure axes N; delta-v 4.142 m/s; return -65.33
- Episode 2125 (training steps 4308): survival 28884.0 s from initial epoch; 5 decisions; box violation; failure axes N; delta-v 4.142 m/s; return -65.33
- Episode 2150 (training steps 4383): survival 28884.0 s from initial epoch; 5 decisions; box violation; failure axes N; delta-v 4.142 m/s; return -65.33
- Episode 2175 (training steps 4447): survival 28884.0 s from initial epoch; 5 decisions; box violation; failure axes N; delta-v 4.142 m/s; return -65.33
- Episode 2200 (training steps 4523): survival 16206.9 s from initial epoch; 3 decisions; box violation; failure axes R; delta-v 2.004 m/s; return -82.11
- Episode 2225 (training steps 4594): survival 28883.9 s from initial epoch; 5 decisions; box violation; failure axes N; delta-v 3.862 m/s; return -65.46
- Episode 2250 (training steps 4667): survival 28884.0 s from initial epoch; 5 decisions; box violation; failure axes N; delta-v 4.142 m/s; return -65.33
- Episode 2275 (training steps 4747): survival 28884.0 s from initial epoch; 5 decisions; box violation; failure axes N; delta-v 4.142 m/s; return -65.33
- Episode 2300 (training steps 4809): survival 28883.9 s from initial epoch; 5 decisions; box violation; failure axes N; delta-v 3.862 m/s; return -65.46
- Episode 2325 (training steps 4885): survival 28884.0 s from initial epoch; 5 decisions; box violation; failure axes N; delta-v 4.142 m/s; return -65.33
- Episode 2350 (training steps 4966): survival 28883.9 s from initial epoch; 5 decisions; box violation; failure axes N; delta-v 3.862 m/s; return -65.46
- Episode 2375 (training steps 5040): survival 28883.9 s from initial epoch; 5 decisions; box violation; failure axes N; delta-v 3.862 m/s; return -65.46
- Episode 2400 (training steps 5117): survival 28883.9 s from initial epoch; 5 decisions; box violation; failure axes N; delta-v 3.862 m/s; return -65.46
- Episode 2425 (training steps 5207): survival 28884.0 s from initial epoch; 5 decisions; box violation; failure axes N; delta-v 4.142 m/s; return -65.33
- Episode 2450 (training steps 5290): survival 28884.0 s from initial epoch; 5 decisions; box violation; failure axes N; delta-v 4.334 m/s; return -65.32
- Episode 2475 (training steps 5363): survival 28883.9 s from initial epoch; 5 decisions; box violation; failure axes N; delta-v 3.862 m/s; return -65.46
- Episode 2500 (training steps 5446): survival 29594.1 s from initial epoch; 5 decisions; box violation; failure axes N; delta-v 4.540 m/s; return -64.67
- Episode 2525 (training steps 5530): survival 28884.1 s from initial epoch; 5 decisions; box violation; failure axes N; delta-v 4.347 m/s; return -64.59
- Episode 2550 (training steps 5619): survival 28884.1 s from initial epoch; 5 decisions; box violation; failure axes N; delta-v 4.347 m/s; return -64.59
- Episode 2575 (training steps 5698): survival 28884.1 s from initial epoch; 5 decisions; box violation; failure axes N; delta-v 4.347 m/s; return -64.59
- Episode 2600 (training steps 5775): survival 28884.1 s from initial epoch; 5 decisions; box violation; failure axes N; delta-v 4.334 m/s; return -64.59
- Episode 2625 (training steps 5846): survival 28884.1 s from initial epoch; 5 decisions; box violation; failure axes N; delta-v 4.347 m/s; return -64.59
- Episode 2650 (training steps 5934): survival 28884.1 s from initial epoch; 5 decisions; box violation; failure axes N; delta-v 4.334 m/s; return -64.59
- Episode 2675 (training steps 6020): survival 33828.7 s from initial epoch; 6 decisions; box violation; failure axes N; delta-v 6.077 m/s; return -55.84
- Episode 2700 (training steps 6107): survival 33828.5 s from initial epoch; 6 decisions; box violation; failure axes N; delta-v 6.064 m/s; return -56.54
- Episode 2725 (training steps 6191): survival 33828.9 s from initial epoch; 6 decisions; box violation; failure axes N; delta-v 6.091 m/s; return -55.84
- Episode 2750 (training steps 6279): survival 56318.3 s from initial epoch; 8 decisions; box violation; failure axes R; delta-v 8.239 m/s; return -36.92
- Episode 2775 (training steps 6376): survival 33828.7 s from initial epoch; 6 decisions; box violation; failure axes N; delta-v 6.077 m/s; return -55.84
- Episode 2800 (training steps 6478): survival 35930.8 s from initial epoch; 6 decisions; box violation; failure axes R, N; delta-v 7.069 m/s; return -58.91
- Episode 2825 (training steps 6565): survival 33828.9 s from initial epoch; 6 decisions; box violation; failure axes N; delta-v 6.091 m/s; return -55.84
- Episode 2850 (training steps 6665): survival 57028.9 s from initial epoch; 9 decisions; box violation; failure axes R, N; delta-v 10.274 m/s; return -28.78
- Episode 2875 (training steps 6771): survival 33828.9 s from initial epoch; 6 decisions; box violation; failure axes N; delta-v 6.091 m/s; return -55.84
- Episode 2900 (training steps 6877): survival 33828.9 s from initial epoch; 6 decisions; box violation; failure axes N; delta-v 6.091 m/s; return -55.84
- Episode 2925 (training steps 6973): survival 33828.9 s from initial epoch; 6 decisions; box violation; failure axes N; delta-v 6.091 m/s; return -55.84
- Episode 2950 (training steps 7065): survival 33828.9 s from initial epoch; 6 decisions; box violation; failure axes N; delta-v 6.091 m/s; return -55.84
- Episode 2975 (training steps 7158): survival 54899.7 s from initial epoch; 8 decisions; box violation; failure axes R; delta-v 8.046 m/s; return -35.70
- Episode 3000 (training steps 7265): survival 35931.1 s from initial epoch; 6 decisions; box violation; failure axes R; delta-v 5.885 m/s; return -56.06

**Notes**

- Add notes here.

--------------------------------------------------------------------------------

## reduced_grid_degree2

- Seed: 42
- Episodes completed: 10000
- Training time: 1103.11 s (18.39 min)
- Optimizer updates: 53782
- Mean episode return: -60.65887864320476
- Final optimizer loss: 0.2190684676170349
- Model: `results/models/satellite_dqn/dqn_reduced_grid_degree2_seed_42_20261210T101037_181285Z.pt`
- Plot: `results/images/satellite_dqn/reduced_grid_degree2_seed_42_20261210T101037_181285Z.png`
- Checkpoint: `results/models/satellite_dqn/checkpoint_reduced_grid_degree2_seed_42_20261210T101037_181285Z.pt`
- Resumed from: new training run

**Simulation settings**

- Orbit: a=20000000.0 m, e=0.4, i=45.0 deg, RAAN=60.0 deg, argument of periapsis=90.0 deg, true anomaly=359.0 deg
- Spacecraft: mass=12.0 kg, area=1.0 m², drag coefficient=2.2, reflectivity coefficient=1.3
- Forces: ForceConfig(use_sun_gravity=True, use_moon_gravity=True, use_drag=True, use_solar_radiation_pressure=True, use_spaceweather=True, use_solid_tides=True, use_relativistic_correction=True, gravity_deg_ord=2)
- Start epoch: 2025-01-01T00:00:00+00:00
- Episode duration: 432000.0 s; output interval: 900.0 s
- Events: ascending_node, descending_node, apogee, perigee
- Event check interval: 900.0 s; box half-width: 4.0 km
- RTN actions [m/s]: ((0.0, 0.0, 0.0), (0.0, -1.0, -2.0), (0.0, -1.0, -1.0), (0.0, -1.0, -0.8), (0.0, -1.0, -0.5), (0.0, -1.0, 0.0), (0.0, -1.0, 0.5), (0.0, -1.0, 0.8), (0.0, -1.0, 1.0), (0.0, -1.0, 2.0), (0.0, -0.5, -2.0), (0.0, -0.5, -1.0), (0.0, -0.5, -0.8), (0.0, -0.5, -0.5), (0.0, -0.5, 0.0), (0.0, -0.5, 0.5), (0.0, -0.5, 0.8), (0.0, -0.5, 1.0), (0.0, -0.5, 2.0), (0.0, -0.3, -2.0), (0.0, -0.3, -1.0), (0.0, -0.3, -0.8), (0.0, -0.3, -0.5), (0.0, -0.3, 0.0), (0.0, -0.3, 0.5), (0.0, -0.3, 0.8), (0.0, -0.3, 1.0), (0.0, -0.3, 2.0), (0.0, -0.25, -2.0), (0.0, -0.25, -1.0), (0.0, -0.25, -0.8), (0.0, -0.25, -0.5), (0.0, -0.25, 0.0), (0.0, -0.25, 0.5), (0.0, -0.25, 0.8), (0.0, -0.25, 1.0), (0.0, -0.25, 2.0), (0.0, 0.0, -2.0), (0.0, 0.0, -1.0), (0.0, 0.0, -0.8), (0.0, 0.0, -0.5), (0.0, 0.0, 0.5), (0.0, 0.0, 0.8), (0.0, 0.0, 1.0), (0.0, 0.0, 2.0), (0.0, 0.25, -2.0), (0.0, 0.25, -1.0), (0.0, 0.25, -0.8), (0.0, 0.25, -0.5), (0.0, 0.25, 0.0), (0.0, 0.25, 0.5), (0.0, 0.25, 0.8), (0.0, 0.25, 1.0), (0.0, 0.25, 2.0), (0.0, 0.3, -2.0), (0.0, 0.3, -1.0), (0.0, 0.3, -0.8), (0.0, 0.3, -0.5), (0.0, 0.3, 0.0), (0.0, 0.3, 0.5), (0.0, 0.3, 0.8), (0.0, 0.3, 1.0), (0.0, 0.3, 2.0), (0.0, 0.5, -2.0), (0.0, 0.5, -1.0), (0.0, 0.5, -0.8), (0.0, 0.5, -0.5), (0.0, 0.5, 0.0), (0.0, 0.5, 0.5), (0.0, 0.5, 0.8), (0.0, 0.5, 1.0), (0.0, 0.5, 2.0), (0.0, 1.0, -2.0), (0.0, 1.0, -1.0), (0.0, 1.0, -0.8), (0.0, 1.0, -0.5), (0.0, 1.0, 0.0), (0.0, 1.0, 0.5), (0.0, 1.0, 0.8), (0.0, 1.0, 1.0), (0.0, 1.0, 2.0))
- Event action restrictions enabled: False
- Initial RTN disturbance [m/s]: (0.0, 0.0, 1.0)

**Training settings**

- Maximum decisions per episode: 1000; hidden width: 64
- Learning rate: 0.001; discount per event: 0.99
- Replay capacity: 20000; batch size: 128; warmup steps: 500
- Target update interval: 250 steps
- Epsilon: start=1.0, end=0.05, decay steps=4000
- Greedy evaluation interval: 25 episodes
- Checkpoint interval: 100 episodes

**Greedy evaluations**

- Episode 25 (training steps 42): survival 2160.5 s from initial epoch; 1 decisions; box violation; failure axes N; delta-v 2.236 m/s; return -101.08
- Episode 50 (training steps 81): survival 2160.5 s from initial epoch; 1 decisions; box violation; failure axes N; delta-v 2.236 m/s; return -101.08
- Episode 75 (training steps 120): survival 2160.5 s from initial epoch; 1 decisions; box violation; failure axes N; delta-v 2.236 m/s; return -101.08
- Episode 100 (training steps 161): survival 2160.5 s from initial epoch; 1 decisions; box violation; failure axes N; delta-v 2.236 m/s; return -101.08
- Episode 125 (training steps 204): survival 2160.5 s from initial epoch; 1 decisions; box violation; failure axes N; delta-v 2.236 m/s; return -101.08
- Episode 150 (training steps 248): survival 2160.5 s from initial epoch; 1 decisions; box violation; failure axes N; delta-v 2.236 m/s; return -101.08
- Episode 175 (training steps 293): survival 2160.5 s from initial epoch; 1 decisions; box violation; failure axes N; delta-v 2.236 m/s; return -101.08
- Episode 200 (training steps 334): survival 2160.5 s from initial epoch; 1 decisions; box violation; failure axes N; delta-v 2.236 m/s; return -101.08
- Episode 225 (training steps 378): survival 2160.5 s from initial epoch; 1 decisions; box violation; failure axes N; delta-v 2.236 m/s; return -101.08
- Episode 250 (training steps 419): survival 2160.5 s from initial epoch; 1 decisions; box violation; failure axes N; delta-v 2.236 m/s; return -101.08
- Episode 275 (training steps 464): survival 2160.5 s from initial epoch; 1 decisions; box violation; failure axes N; delta-v 2.236 m/s; return -101.08
- Episode 300 (training steps 502): survival 2160.5 s from initial epoch; 1 decisions; box violation; failure axes N; delta-v 2.236 m/s; return -101.08
- Episode 325 (training steps 548): survival 5689.1 s from initial epoch; 2 decisions; box violation; failure axes R; delta-v 1.676 m/s; return -92.35
- Episode 350 (training steps 592): survival 5686.1 s from initial epoch; 2 decisions; box violation; failure axes R; delta-v 1.956 m/s; return -92.15
- Episode 375 (training steps 639): survival 5688.4 s from initial epoch; 2 decisions; box violation; failure axes R; delta-v 1.059 m/s; return -92.36
- Episode 400 (training steps 683): survival 5689.0 s from initial epoch; 2 decisions; box violation; failure axes R; delta-v 1.118 m/s; return -92.40
- Episode 425 (training steps 731): survival 9894.8 s from initial epoch; 2 decisions; box violation; failure axes R; delta-v 1.443 m/s; return -91.48
- Episode 450 (training steps 780): survival 5688.0 s from initial epoch; 2 decisions; box violation; failure axes R, N; delta-v 1.354 m/s; return -94.80
- Episode 475 (training steps 826): survival 18314.7 s from initial epoch; 3 decisions; box violation; failure axes N; delta-v 1.666 m/s; return -82.03
- Episode 500 (training steps 871): survival 18315.9 s from initial epoch; 3 decisions; box violation; failure axes N; delta-v 1.838 m/s; return -82.58
- Episode 525 (training steps 914): survival 5689.0 s from initial epoch; 2 decisions; box violation; failure axes R; delta-v 1.118 m/s; return -92.40
- Episode 550 (training steps 958): survival 29602.0 s from initial epoch; 5 decisions; box violation; failure axes N; delta-v 2.885 m/s; return -62.88
- Episode 575 (training steps 1008): survival 16206.5 s from initial epoch; 3 decisions; box violation; failure axes R, N; delta-v 2.942 m/s; return -84.47
- Episode 600 (training steps 1050): survival 7791.7 s from initial epoch; 2 decisions; box violation; failure axes N; delta-v 3.134 m/s; return -92.80
- Episode 625 (training steps 1092): survival 5684.0 s from initial epoch; 2 decisions; box violation; failure axes R; delta-v 2.458 m/s; return -94.11
- Episode 650 (training steps 1136): survival 5683.9 s from initial epoch; 2 decisions; box violation; failure axes R; delta-v 2.325 m/s; return -94.00
- Episode 675 (training steps 1179): survival 5684.7 s from initial epoch; 2 decisions; box violation; failure axes R; delta-v 2.214 m/s; return -94.22
- Episode 700 (training steps 1226): survival 5685.4 s from initial epoch; 2 decisions; box violation; failure axes R; delta-v 1.997 m/s; return -94.02
- Episode 725 (training steps 1272): survival 5689.4 s from initial epoch; 2 decisions; box violation; failure axes R; delta-v 1.709 m/s; return -92.80
- Episode 750 (training steps 1319): survival 5688.6 s from initial epoch; 2 decisions; box violation; failure axes R; delta-v 1.831 m/s; return -92.63
- Episode 775 (training steps 1364): survival 5687.4 s from initial epoch; 2 decisions; box violation; failure axes N; delta-v 4.016 m/s; return -93.02
- Episode 800 (training steps 1409): survival 16208.2 s from initial epoch; 3 decisions; box violation; failure axes N; delta-v 3.692 m/s; return -82.71
- Episode 825 (training steps 1454): survival 14101.0 s from initial epoch; 2 decisions; box violation; failure axes R; delta-v 2.723 m/s; return -92.61
- Episode 850 (training steps 1498): survival 5686.1 s from initial epoch; 2 decisions; box violation; failure axes N; delta-v 4.084 m/s; return -93.01
- Episode 875 (training steps 1539): survival 5689.4 s from initial epoch; 2 decisions; box violation; failure axes R, N; delta-v 2.312 m/s; return -95.90
- Episode 900 (training steps 1585): survival 7785.6 s from initial epoch; 2 decisions; box violation; failure axes R, N; delta-v 2.121 m/s; return -94.93
- Episode 925 (training steps 1628): survival 9894.7 s from initial epoch; 2 decisions; box violation; failure axes R; delta-v 0.707 m/s; return -91.99
- Episode 950 (training steps 1675): survival 5689.4 s from initial epoch; 2 decisions; box violation; failure axes R; delta-v 2.088 m/s; return -92.95
- Episode 975 (training steps 1724): survival 12004.9 s from initial epoch; 2 decisions; box violation; failure axes R; delta-v 1.614 m/s; return -91.42
- Episode 1000 (training steps 1767): survival 18315.6 s from initial epoch; 3 decisions; box violation; failure axes N; delta-v 2.562 m/s; return -83.49
- Episode 1025 (training steps 1819): survival 18315.9 s from initial epoch; 3 decisions; box violation; failure axes N; delta-v 1.838 m/s; return -82.58
- Episode 1050 (training steps 1867): survival 22520.7 s from initial epoch; 3 decisions; box violation; failure axes N; delta-v 0.750 m/s; return -82.79
- Episode 1075 (training steps 1920): survival 7793.5 s from initial epoch; 2 decisions; box violation; failure axes R; delta-v 2.000 m/s; return -91.69
- Episode 1100 (training steps 1970): survival 28885.4 s from initial epoch; 5 decisions; box violation; failure axes N; delta-v 3.273 m/s; return -64.62
- Episode 1125 (training steps 2023): survival 5690.3 s from initial epoch; 2 decisions; box violation; failure axes R; delta-v 1.414 m/s; return -95.06
- Episode 1150 (training steps 2072): survival 18312.2 s from initial epoch; 3 decisions; box violation; failure axes N; delta-v 1.677 m/s; return -82.35
- Episode 1175 (training steps 2127): survival 18311.2 s from initial epoch; 3 decisions; box violation; failure axes N; delta-v 2.121 m/s; return -83.12
- Episode 1200 (training steps 2172): survival 7789.3 s from initial epoch; 2 decisions; box violation; failure axes R; delta-v 1.677 m/s; return -91.27
- Episode 1225 (training steps 2222): survival 9897.0 s from initial epoch; 2 decisions; box violation; failure axes R; delta-v 1.383 m/s; return -91.35
- Episode 1250 (training steps 2270): survival 22520.7 s from initial epoch; 3 decisions; box violation; failure axes N; delta-v 0.750 m/s; return -82.79
- Episode 1275 (training steps 2320): survival 22520.7 s from initial epoch; 3 decisions; box violation; failure axes N; delta-v 0.750 m/s; return -82.79
- Episode 1300 (training steps 2384): survival 16206.5 s from initial epoch; 3 decisions; box violation; failure axes R; delta-v 1.873 m/s; return -82.85
- Episode 1325 (training steps 2432): survival 16206.6 s from initial epoch; 3 decisions; box violation; failure axes R; delta-v 2.145 m/s; return -82.73
- Episode 1350 (training steps 2481): survival 16206.5 s from initial epoch; 3 decisions; box violation; failure axes R; delta-v 1.873 m/s; return -82.85
- Episode 1375 (training steps 2545): survival 18311.5 s from initial epoch; 3 decisions; box violation; failure axes N; delta-v 2.259 m/s; return -83.37
- Episode 1400 (training steps 2596): survival 16206.6 s from initial epoch; 3 decisions; box violation; failure axes R; delta-v 2.334 m/s; return -82.70
- Episode 1425 (training steps 2645): survival 16206.5 s from initial epoch; 3 decisions; box violation; failure axes R; delta-v 2.004 m/s; return -83.03
- Episode 1450 (training steps 2691): survival 16206.6 s from initial epoch; 3 decisions; box violation; failure axes R; delta-v 1.749 m/s; return -82.77
- Episode 1475 (training steps 2740): survival 18311.5 s from initial epoch; 3 decisions; box violation; failure axes N; delta-v 2.321 m/s; return -82.73
- Episode 1500 (training steps 2792): survival 16206.6 s from initial epoch; 3 decisions; box violation; failure axes R; delta-v 1.749 m/s; return -82.77
- Episode 1525 (training steps 2854): survival 18311.6 s from initial epoch; 3 decisions; box violation; failure axes N; delta-v 2.004 m/s; return -82.63
- Episode 1550 (training steps 2904): survival 18311.5 s from initial epoch; 3 decisions; box violation; failure axes N; delta-v 1.725 m/s; return -82.96
- Episode 1575 (training steps 2963): survival 16206.6 s from initial epoch; 3 decisions; box violation; failure axes R; delta-v 1.749 m/s; return -82.77
- Episode 1600 (training steps 3020): survival 16206.6 s from initial epoch; 3 decisions; box violation; failure axes R; delta-v 2.021 m/s; return -82.65
- Episode 1625 (training steps 3074): survival 18311.3 s from initial epoch; 3 decisions; box violation; failure axes N; delta-v 2.732 m/s; return -84.07
- Episode 1650 (training steps 3129): survival 26045.2 s from initial epoch; 4 decisions; box violation; failure axes R; delta-v 2.563 m/s; return -72.64
- Episode 1675 (training steps 3187): survival 16206.9 s from initial epoch; 3 decisions; box violation; failure axes R; delta-v 2.276 m/s; return -82.08
- Episode 1700 (training steps 3240): survival 16206.6 s from initial epoch; 3 decisions; box violation; failure axes R; delta-v 2.292 m/s; return -82.91
- Episode 1725 (training steps 3298): survival 18311.5 s from initial epoch; 3 decisions; box violation; failure axes N; delta-v 2.321 m/s; return -82.73
- Episode 1750 (training steps 3357): survival 26045.4 s from initial epoch; 4 decisions; box violation; failure axes R; delta-v 3.035 m/s; return -72.66
- Episode 1775 (training steps 3417): survival 22520.2 s from initial epoch; 3 decisions; box violation; failure axes N; delta-v 1.721 m/s; return -82.66
- Episode 1800 (training steps 3486): survival 16206.9 s from initial epoch; 3 decisions; box violation; failure axes R; delta-v 2.004 m/s; return -82.11
- Episode 1825 (training steps 3538): survival 20415.9 s from initial epoch; 3 decisions; box violation; failure axes N; delta-v 1.442 m/s; return -82.59
- Episode 1850 (training steps 3599): survival 20416.3 s from initial epoch; 3 decisions; box violation; failure axes R; delta-v 2.086 m/s; return -82.15
- Episode 1875 (training steps 3651): survival 26045.3 s from initial epoch; 4 decisions; box violation; failure axes R; delta-v 2.842 m/s; return -72.59
- Episode 1900 (training steps 3708): survival 26045.3 s from initial epoch; 4 decisions; box violation; failure axes R; delta-v 2.842 m/s; return -72.59
- Episode 1925 (training steps 3764): survival 26045.2 s from initial epoch; 4 decisions; box violation; failure axes R; delta-v 2.563 m/s; return -72.64
- Episode 1950 (training steps 3831): survival 28884.0 s from initial epoch; 5 decisions; box violation; failure axes N; delta-v 4.142 m/s; return -65.33
- Episode 1975 (training steps 3903): survival 29594.1 s from initial epoch; 5 decisions; box violation; failure axes N; delta-v 4.527 m/s; return -64.66
- Episode 2000 (training steps 3967): survival 28883.9 s from initial epoch; 5 decisions; box violation; failure axes N; delta-v 3.862 m/s; return -65.46
- Episode 2025 (training steps 4041): survival 29594.3 s from initial epoch; 5 decisions; box violation; failure axes N; delta-v 3.953 m/s; return -63.44
- Episode 2050 (training steps 4108): survival 28884.0 s from initial epoch; 5 decisions; box violation; failure axes N; delta-v 4.142 m/s; return -65.33
- Episode 2075 (training steps 4176): survival 28884.0 s from initial epoch; 5 decisions; box violation; failure axes N; delta-v 4.142 m/s; return -65.33
- Episode 2100 (training steps 4248): survival 28884.0 s from initial epoch; 5 decisions; box violation; failure axes N; delta-v 4.142 m/s; return -65.33
- Episode 2125 (training steps 4308): survival 28884.0 s from initial epoch; 5 decisions; box violation; failure axes N; delta-v 4.142 m/s; return -65.33
- Episode 2150 (training steps 4383): survival 28884.0 s from initial epoch; 5 decisions; box violation; failure axes N; delta-v 4.142 m/s; return -65.33
- Episode 2175 (training steps 4447): survival 28884.0 s from initial epoch; 5 decisions; box violation; failure axes N; delta-v 4.142 m/s; return -65.33
- Episode 2200 (training steps 4523): survival 16206.9 s from initial epoch; 3 decisions; box violation; failure axes R; delta-v 2.004 m/s; return -82.11
- Episode 2225 (training steps 4594): survival 28883.9 s from initial epoch; 5 decisions; box violation; failure axes N; delta-v 3.862 m/s; return -65.46
- Episode 2250 (training steps 4667): survival 28884.0 s from initial epoch; 5 decisions; box violation; failure axes N; delta-v 4.142 m/s; return -65.33
- Episode 2275 (training steps 4747): survival 28884.0 s from initial epoch; 5 decisions; box violation; failure axes N; delta-v 4.142 m/s; return -65.33
- Episode 2300 (training steps 4809): survival 28883.9 s from initial epoch; 5 decisions; box violation; failure axes N; delta-v 3.862 m/s; return -65.46
- Episode 2325 (training steps 4885): survival 28884.0 s from initial epoch; 5 decisions; box violation; failure axes N; delta-v 4.142 m/s; return -65.33
- Episode 2350 (training steps 4966): survival 28883.9 s from initial epoch; 5 decisions; box violation; failure axes N; delta-v 3.862 m/s; return -65.46
- Episode 2375 (training steps 5040): survival 28883.9 s from initial epoch; 5 decisions; box violation; failure axes N; delta-v 3.862 m/s; return -65.46
- Episode 2400 (training steps 5117): survival 28883.9 s from initial epoch; 5 decisions; box violation; failure axes N; delta-v 3.862 m/s; return -65.46
- Episode 2425 (training steps 5207): survival 28884.0 s from initial epoch; 5 decisions; box violation; failure axes N; delta-v 4.142 m/s; return -65.33
- Episode 2450 (training steps 5290): survival 28884.0 s from initial epoch; 5 decisions; box violation; failure axes N; delta-v 4.334 m/s; return -65.32
- Episode 2475 (training steps 5363): survival 28883.9 s from initial epoch; 5 decisions; box violation; failure axes N; delta-v 3.862 m/s; return -65.46
- Episode 2500 (training steps 5446): survival 29594.1 s from initial epoch; 5 decisions; box violation; failure axes N; delta-v 4.540 m/s; return -64.67
- Episode 2525 (training steps 5530): survival 28884.1 s from initial epoch; 5 decisions; box violation; failure axes N; delta-v 4.347 m/s; return -64.59
- Episode 2550 (training steps 5619): survival 28884.1 s from initial epoch; 5 decisions; box violation; failure axes N; delta-v 4.347 m/s; return -64.59
- Episode 2575 (training steps 5698): survival 28884.1 s from initial epoch; 5 decisions; box violation; failure axes N; delta-v 4.347 m/s; return -64.59
- Episode 2600 (training steps 5775): survival 28884.1 s from initial epoch; 5 decisions; box violation; failure axes N; delta-v 4.334 m/s; return -64.59
- Episode 2625 (training steps 5846): survival 28884.1 s from initial epoch; 5 decisions; box violation; failure axes N; delta-v 4.347 m/s; return -64.59
- Episode 2650 (training steps 5934): survival 28884.1 s from initial epoch; 5 decisions; box violation; failure axes N; delta-v 4.334 m/s; return -64.59
- Episode 2675 (training steps 6020): survival 33828.7 s from initial epoch; 6 decisions; box violation; failure axes N; delta-v 6.077 m/s; return -55.84
- Episode 2700 (training steps 6107): survival 33828.5 s from initial epoch; 6 decisions; box violation; failure axes N; delta-v 6.064 m/s; return -56.54
- Episode 2725 (training steps 6191): survival 33828.9 s from initial epoch; 6 decisions; box violation; failure axes N; delta-v 6.091 m/s; return -55.84
- Episode 2750 (training steps 6279): survival 56318.3 s from initial epoch; 8 decisions; box violation; failure axes R; delta-v 8.239 m/s; return -36.92
- Episode 2775 (training steps 6376): survival 33828.7 s from initial epoch; 6 decisions; box violation; failure axes N; delta-v 6.077 m/s; return -55.84
- Episode 2800 (training steps 6478): survival 35930.8 s from initial epoch; 6 decisions; box violation; failure axes R, N; delta-v 7.069 m/s; return -58.91
- Episode 2825 (training steps 6565): survival 33828.9 s from initial epoch; 6 decisions; box violation; failure axes N; delta-v 6.091 m/s; return -55.84
- Episode 2850 (training steps 6665): survival 57028.9 s from initial epoch; 9 decisions; box violation; failure axes R, N; delta-v 10.274 m/s; return -28.78
- Episode 2875 (training steps 6771): survival 33828.9 s from initial epoch; 6 decisions; box violation; failure axes N; delta-v 6.091 m/s; return -55.84
- Episode 2900 (training steps 6877): survival 33828.9 s from initial epoch; 6 decisions; box violation; failure axes N; delta-v 6.091 m/s; return -55.84
- Episode 2925 (training steps 6973): survival 33828.9 s from initial epoch; 6 decisions; box violation; failure axes N; delta-v 6.091 m/s; return -55.84
- Episode 2950 (training steps 7065): survival 33828.9 s from initial epoch; 6 decisions; box violation; failure axes N; delta-v 6.091 m/s; return -55.84
- Episode 2975 (training steps 7158): survival 54899.7 s from initial epoch; 8 decisions; box violation; failure axes R; delta-v 8.046 m/s; return -35.70
- Episode 3000 (training steps 7265): survival 35931.1 s from initial epoch; 6 decisions; box violation; failure axes R; delta-v 5.885 m/s; return -56.06
- Episode 3025 (training steps 7352): survival 33828.9 s from initial epoch; 6 decisions; box violation; failure axes N; delta-v 6.091 m/s; return -55.84
- Episode 3050 (training steps 7450): survival 33828.9 s from initial epoch; 6 decisions; box violation; failure axes N; delta-v 6.091 m/s; return -55.84
- Episode 3075 (training steps 7563): survival 56318.3 s from initial epoch; 8 decisions; box violation; failure axes R, N; delta-v 7.767 m/s; return -37.96
- Episode 3100 (training steps 7669): survival 56318.3 s from initial epoch; 8 decisions; box violation; failure axes R, N; delta-v 7.767 m/s; return -37.96
- Episode 3125 (training steps 7768): survival 33828.5 s from initial epoch; 6 decisions; box violation; failure axes N; delta-v 5.679 m/s; return -56.32
- Episode 3150 (training steps 7880): survival 56318.3 s from initial epoch; 8 decisions; box violation; failure axes R, N; delta-v 7.767 m/s; return -37.96
- Episode 3175 (training steps 7992): survival 33828.5 s from initial epoch; 6 decisions; box violation; failure axes N; delta-v 5.679 m/s; return -56.32
- Episode 3200 (training steps 8128): survival 33828.5 s from initial epoch; 6 decisions; box violation; failure axes N; delta-v 5.679 m/s; return -56.32
- Episode 3225 (training steps 8243): survival 56318.3 s from initial epoch; 8 decisions; box violation; failure axes R, N; delta-v 7.767 m/s; return -37.96
- Episode 3250 (training steps 8361): survival 56318.3 s from initial epoch; 8 decisions; box violation; failure axes R, N; delta-v 7.767 m/s; return -37.96
- Episode 3275 (training steps 8487): survival 56318.3 s from initial epoch; 8 decisions; box violation; failure axes R, N; delta-v 7.767 m/s; return -37.96
- Episode 3300 (training steps 8625): survival 56318.3 s from initial epoch; 8 decisions; box violation; failure axes R, N; delta-v 8.046 m/s; return -37.43
- Episode 3325 (training steps 8747): survival 55608.2 s from initial epoch; 8 decisions; box violation; failure axes R; delta-v 7.561 m/s; return -36.96
- Episode 3350 (training steps 8860): survival 56318.3 s from initial epoch; 8 decisions; box violation; failure axes R, N; delta-v 8.046 m/s; return -37.43
- Episode 3375 (training steps 8999): survival 33828.5 s from initial epoch; 6 decisions; box violation; failure axes N; delta-v 5.679 m/s; return -56.32
- Episode 3400 (training steps 9129): survival 33828.5 s from initial epoch; 6 decisions; box violation; failure axes N; delta-v 5.679 m/s; return -56.32
- Episode 3425 (training steps 9251): survival 55608.3 s from initial epoch; 8 decisions; box violation; failure axes R; delta-v 7.840 m/s; return -36.48
- Episode 3450 (training steps 9381): survival 56320.5 s from initial epoch; 8 decisions; box violation; failure axes R; delta-v 7.816 m/s; return -36.31
- Episode 3475 (training steps 9508): survival 56320.5 s from initial epoch; 8 decisions; box violation; failure axes R; delta-v 7.537 m/s; return -36.84
- Episode 3500 (training steps 9630): survival 35934.5 s from initial epoch; 6 decisions; box violation; failure axes R; delta-v 5.934 m/s; return -55.16
- Episode 3525 (training steps 9752): survival 28885.1 s from initial epoch; 5 decisions; box violation; failure axes N; delta-v 3.632 m/s; return -64.48
- Episode 3550 (training steps 9877): survival 35934.5 s from initial epoch; 6 decisions; box violation; failure axes R; delta-v 5.934 m/s; return -55.16
- Episode 3575 (training steps 9968): survival 28885.1 s from initial epoch; 5 decisions; box violation; failure axes N; delta-v 3.632 m/s; return -64.48
- Episode 3600 (training steps 10072): survival 28885.1 s from initial epoch; 5 decisions; box violation; failure axes N; delta-v 3.632 m/s; return -64.48
- Episode 3625 (training steps 10176): survival 28885.1 s from initial epoch; 5 decisions; box violation; failure axes N; delta-v 3.632 m/s; return -64.48
- Episode 3650 (training steps 10305): survival 55608.2 s from initial epoch; 8 decisions; box violation; failure axes R; delta-v 7.561 m/s; return -36.96
- Episode 3675 (training steps 10440): survival 56320.5 s from initial epoch; 8 decisions; box violation; failure axes R; delta-v 7.537 m/s; return -36.84
- Episode 3700 (training steps 10573): survival 55608.2 s from initial epoch; 8 decisions; box violation; failure axes R; delta-v 7.561 m/s; return -36.96
- Episode 3725 (training steps 10719): survival 56318.3 s from initial epoch; 8 decisions; box violation; failure axes R, N; delta-v 7.767 m/s; return -37.96
- Episode 3750 (training steps 10856): survival 55608.2 s from initial epoch; 8 decisions; box violation; failure axes R; delta-v 7.561 m/s; return -36.96
- Episode 3775 (training steps 10974): survival 55608.3 s from initial epoch; 8 decisions; box violation; failure axes R; delta-v 7.840 m/s; return -36.48
- Episode 3800 (training steps 11114): survival 33828.5 s from initial epoch; 6 decisions; box violation; failure axes N; delta-v 5.679 m/s; return -56.32
- Episode 3825 (training steps 11272): survival 40144.0 s from initial epoch; 6 decisions; box violation; failure axes N; delta-v 5.303 m/s; return -55.47
- Episode 3850 (training steps 11429): survival 55608.3 s from initial epoch; 8 decisions; box violation; failure axes R; delta-v 7.840 m/s; return -36.48
- Episode 3875 (training steps 11584): survival 57737.4 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 9.452 m/s; return -28.97
- Episode 3900 (training steps 11736): survival 57737.5 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 9.732 m/s; return -28.21
- Episode 3925 (training steps 11870): survival 55608.2 s from initial epoch; 8 decisions; box violation; failure axes R; delta-v 7.561 m/s; return -36.96
- Episode 3950 (training steps 12026): survival 58446.8 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 8.679 m/s; return -28.96
- Episode 3975 (training steps 12162): survival 31014.1 s from initial epoch; 5 decisions; box violation; failure axes N; delta-v 3.961 m/s; return -63.44
- Episode 4000 (training steps 12272): survival 31015.2 s from initial epoch; 5 decisions; box violation; failure axes N; delta-v 3.912 m/s; return -62.90
- Episode 4025 (training steps 12397): survival 31014.0 s from initial epoch; 5 decisions; box violation; failure axes N; delta-v 3.657 m/s; return -63.87
- Episode 4050 (training steps 12521): survival 59157.0 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 10.143 m/s; return -27.66
- Episode 4075 (training steps 12667): survival 57737.5 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 9.732 m/s; return -28.21
- Episode 4100 (training steps 12830): survival 57737.5 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 9.732 m/s; return -28.21
- Episode 4125 (training steps 12977): survival 57737.5 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 9.732 m/s; return -28.21
- Episode 4150 (training steps 13110): survival 35932.3 s from initial epoch; 6 decisions; box violation; failure axes N; delta-v 5.827 m/s; return -53.78
- Episode 4175 (training steps 13234): survival 57737.5 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 9.732 m/s; return -28.21
- Episode 4200 (training steps 13413): survival 57739.6 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 9.708 m/s; return -27.22
- Episode 4225 (training steps 13586): survival 57737.5 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 9.732 m/s; return -28.21
- Episode 4250 (training steps 13763): survival 57737.4 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 9.452 m/s; return -28.97
- Episode 4275 (training steps 13933): survival 57737.5 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 9.732 m/s; return -28.21
- Episode 4300 (training steps 14107): survival 57739.6 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 9.708 m/s; return -27.22
- Episode 4325 (training steps 14270): survival 57737.5 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 9.732 m/s; return -28.21
- Episode 4350 (training steps 14428): survival 57737.4 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 9.430 m/s; return -28.88
- Episode 4375 (training steps 14600): survival 57737.5 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 9.732 m/s; return -28.21
- Episode 4400 (training steps 14779): survival 57737.5 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 9.924 m/s; return -27.87
- Episode 4425 (training steps 14956): survival 57737.5 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 9.732 m/s; return -28.21
- Episode 4450 (training steps 15116): survival 57737.5 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 9.732 m/s; return -28.21
- Episode 4475 (training steps 15271): survival 57737.5 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 9.732 m/s; return -28.21
- Episode 4500 (training steps 15436): survival 57740.6 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 8.399 m/s; return -28.16
- Episode 4525 (training steps 15599): survival 57740.5 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 8.423 m/s; return -28.31
- Episode 4550 (training steps 15748): survival 30308.1 s from initial epoch; 5 decisions; box violation; failure axes N; delta-v 3.323 m/s; return -62.88
- Episode 4575 (training steps 15900): survival 29597.4 s from initial epoch; 5 decisions; box violation; failure axes N; delta-v 3.068 m/s; return -62.64
- Episode 4600 (training steps 16009): survival 29597.4 s from initial epoch; 5 decisions; box violation; failure axes N; delta-v 3.068 m/s; return -62.64
- Episode 4625 (training steps 16125): survival 30308.1 s from initial epoch; 5 decisions; box violation; failure axes N; delta-v 3.323 m/s; return -62.88
- Episode 4650 (training steps 16242): survival 30308.1 s from initial epoch; 5 decisions; box violation; failure axes N; delta-v 3.323 m/s; return -62.88
- Episode 4675 (training steps 16359): survival 30307.9 s from initial epoch; 5 decisions; box violation; failure axes N; delta-v 3.068 m/s; return -63.36
- Episode 4700 (training steps 16471): survival 30308.1 s from initial epoch; 5 decisions; box violation; failure axes N; delta-v 2.765 m/s; return -62.87
- Episode 4725 (training steps 16594): survival 29597.4 s from initial epoch; 5 decisions; box violation; failure axes N; delta-v 2.813 m/s; return -62.38
- Episode 4750 (training steps 16705): survival 30308.1 s from initial epoch; 5 decisions; box violation; failure axes N; delta-v 2.789 m/s; return -62.88
- Episode 4775 (training steps 16817): survival 30307.9 s from initial epoch; 5 decisions; box violation; failure axes N; delta-v 3.340 m/s; return -63.21
- Episode 4800 (training steps 16929): survival 30308.0 s from initial epoch; 5 decisions; box violation; failure axes N; delta-v 3.061 m/s; return -63.29
- Episode 4825 (training steps 17066): survival 44351.4 s from initial epoch; 7 decisions; box violation; failure axes N; delta-v 6.468 m/s; return -46.67
- Episode 4850 (training steps 17229): survival 44351.4 s from initial epoch; 7 decisions; box violation; failure axes N; delta-v 6.468 m/s; return -46.67
- Episode 4875 (training steps 17373): survival 44351.4 s from initial epoch; 7 decisions; box violation; failure axes N; delta-v 6.747 m/s; return -46.21
- Episode 4900 (training steps 17529): survival 44351.4 s from initial epoch; 7 decisions; box violation; failure axes N; delta-v 6.747 m/s; return -46.21
- Episode 4925 (training steps 17687): survival 44351.4 s from initial epoch; 7 decisions; box violation; failure axes N; delta-v 6.723 m/s; return -46.20
- Episode 4950 (training steps 17842): survival 44351.4 s from initial epoch; 7 decisions; box violation; failure axes N; delta-v 6.723 m/s; return -46.20
- Episode 4975 (training steps 17993): survival 57737.5 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 9.725 m/s; return -28.19
- Episode 5000 (training steps 18178): survival 58450.2 s from initial epoch; 9 decisions; box violation; failure axes R, N; delta-v 8.361 m/s; return -28.30
- Episode 5025 (training steps 18370): survival 57740.8 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 8.168 m/s; return -27.20
- Episode 5050 (training steps 18551): survival 57740.8 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 8.168 m/s; return -27.20
- Episode 5075 (training steps 18747): survival 57740.8 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 8.168 m/s; return -27.20
- Episode 5100 (training steps 18925): survival 57740.6 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 8.085 m/s; return -27.94
- Episode 5125 (training steps 19090): survival 35934.8 s from initial epoch; 6 decisions; box violation; failure axes N; delta-v 5.831 m/s; return -54.67
- Episode 5150 (training steps 19230): survival 35934.8 s from initial epoch; 6 decisions; box violation; failure axes N; delta-v 5.831 m/s; return -54.67
- Episode 5175 (training steps 19370): survival 35934.8 s from initial epoch; 6 decisions; box violation; failure axes N; delta-v 5.831 m/s; return -54.67
- Episode 5200 (training steps 19515): survival 57740.6 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 8.778 m/s; return -27.72
- Episode 5225 (training steps 19687): survival 35934.8 s from initial epoch; 6 decisions; box violation; failure axes N; delta-v 5.831 m/s; return -54.67
- Episode 5250 (training steps 19838): survival 35934.8 s from initial epoch; 6 decisions; box violation; failure axes N; delta-v 5.831 m/s; return -54.67
- Episode 5275 (training steps 19984): survival 35934.8 s from initial epoch; 6 decisions; box violation; failure axes N; delta-v 5.831 m/s; return -54.67
- Episode 5300 (training steps 20126): survival 35934.8 s from initial epoch; 6 decisions; box violation; failure axes N; delta-v 5.831 m/s; return -54.67
- Episode 5325 (training steps 20260): survival 35934.8 s from initial epoch; 6 decisions; box violation; failure axes N; delta-v 5.831 m/s; return -54.67
- Episode 5350 (training steps 20395): survival 35934.8 s from initial epoch; 6 decisions; box violation; failure axes N; delta-v 5.831 m/s; return -54.67
- Episode 5375 (training steps 20539): survival 35934.8 s from initial epoch; 6 decisions; box violation; failure axes N; delta-v 5.831 m/s; return -54.67
- Episode 5400 (training steps 20679): survival 35934.8 s from initial epoch; 6 decisions; box violation; failure axes N; delta-v 5.831 m/s; return -54.67
- Episode 5425 (training steps 20816): survival 35934.8 s from initial epoch; 6 decisions; box violation; failure axes N; delta-v 5.831 m/s; return -54.67
- Episode 5450 (training steps 20947): survival 35934.8 s from initial epoch; 6 decisions; box violation; failure axes N; delta-v 5.831 m/s; return -54.67
- Episode 5475 (training steps 21076): survival 42247.6 s from initial epoch; 6 decisions; box violation; failure axes N; delta-v 5.220 m/s; return -53.68
- Episode 5500 (training steps 21208): survival 35936.6 s from initial epoch; 6 decisions; box violation; failure axes N; delta-v 5.808 m/s; return -53.78
- Episode 5525 (training steps 21340): survival 35936.6 s from initial epoch; 6 decisions; box violation; failure axes N; delta-v 5.808 m/s; return -53.78
- Episode 5550 (training steps 21478): survival 38038.3 s from initial epoch; 6 decisions; box violation; failure axes N; delta-v 5.825 m/s; return -53.78
- Episode 5575 (training steps 21604): survival 33830.7 s from initial epoch; 6 decisions; box violation; failure axes N; delta-v 5.603 m/s; return -53.90
- Episode 5600 (training steps 21730): survival 33830.7 s from initial epoch; 6 decisions; box violation; failure axes N; delta-v 5.603 m/s; return -53.90
- Episode 5625 (training steps 21859): survival 38038.3 s from initial epoch; 6 decisions; box violation; failure axes N; delta-v 5.825 m/s; return -53.78
- Episode 5650 (training steps 22002): survival 33830.7 s from initial epoch; 6 decisions; box violation; failure axes N; delta-v 5.603 m/s; return -53.90
- Episode 5675 (training steps 22148): survival 38038.7 s from initial epoch; 6 decisions; box violation; failure axes N; delta-v 5.808 m/s; return -53.79
- Episode 5700 (training steps 22288): survival 38038.7 s from initial epoch; 6 decisions; box violation; failure axes N; delta-v 5.808 m/s; return -53.79
- Episode 5725 (training steps 22414): survival 42247.6 s from initial epoch; 6 decisions; box violation; failure axes N; delta-v 5.220 m/s; return -53.68
- Episode 5750 (training steps 22568): survival 57737.6 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 9.771 m/s; return -28.00
- Episode 5775 (training steps 22759): survival 57029.7 s from initial epoch; 9 decisions; box violation; failure axes R; delta-v 8.561 m/s; return -26.86
- Episode 5800 (training steps 22965): survival 57737.6 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 10.138 m/s; return -28.16
- Episode 5825 (training steps 23170): survival 57737.6 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 10.331 m/s; return -27.89
- Episode 5850 (training steps 23362): survival 57737.6 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 10.200 m/s; return -28.04
- Episode 5875 (training steps 23539): survival 57737.6 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 10.353 m/s; return -27.98
- Episode 5900 (training steps 23732): survival 57737.9 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 10.690 m/s; return -26.87
- Episode 5925 (training steps 23935): survival 31016.2 s from initial epoch; 5 decisions; box violation; failure axes R; delta-v 5.755 m/s; return -64.42
- Episode 5950 (training steps 24050): survival 31016.2 s from initial epoch; 5 decisions; box violation; failure axes R; delta-v 5.755 m/s; return -64.42
- Episode 5975 (training steps 24205): survival 57737.9 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 10.690 m/s; return -26.87
- Episode 6000 (training steps 24380): survival 57737.9 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 10.690 m/s; return -26.87
- Episode 6025 (training steps 24509): survival 31017.2 s from initial epoch; 5 decisions; box violation; failure axes R; delta-v 5.538 m/s; return -64.01
- Episode 6050 (training steps 24671): survival 57737.9 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 10.498 m/s; return -27.14
- Episode 6075 (training steps 24859): survival 57737.9 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 10.690 m/s; return -26.87
- Episode 6100 (training steps 25044): survival 57027.5 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 10.219 m/s; return -27.48
- Episode 6125 (training steps 25230): survival 57027.4 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 10.026 m/s; return -28.02
- Episode 6150 (training steps 25424): survival 57737.9 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 10.498 m/s; return -27.14
- Episode 6175 (training steps 25614): survival 57027.4 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 10.305 m/s; return -27.37
- Episode 6200 (training steps 25803): survival 57027.5 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 9.375 m/s; return -29.19
- Episode 6225 (training steps 26008): survival 57027.4 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 10.305 m/s; return -27.37
- Episode 6250 (training steps 26197): survival 57027.5 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 9.182 m/s; return -29.43
- Episode 6275 (training steps 26394): survival 57027.5 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 9.182 m/s; return -29.43
- Episode 6300 (training steps 26568): survival 57737.6 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 10.161 m/s; return -28.25
- Episode 6325 (training steps 26742): survival 57737.6 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 10.161 m/s; return -28.25
- Episode 6350 (training steps 26932): survival 57737.6 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 10.353 m/s; return -27.98
- Episode 6375 (training steps 27098): survival 58450.3 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 8.529 m/s; return -27.65
- Episode 6400 (training steps 27294): survival 57029.9 s from initial epoch; 9 decisions; box violation; failure axes R; delta-v 9.220 m/s; return -26.84
- Episode 6425 (training steps 27467): survival 57030.0 s from initial epoch; 9 decisions; box violation; failure axes R; delta-v 9.940 m/s; return -26.84
- Episode 6450 (training steps 27656): survival 57031.9 s from initial epoch; 9 decisions; box violation; failure axes R; delta-v 9.506 m/s; return -28.27
- Episode 6475 (training steps 27837): survival 57031.9 s from initial epoch; 9 decisions; box violation; failure axes R; delta-v 9.506 m/s; return -28.27
- Episode 6500 (training steps 28034): survival 57031.9 s from initial epoch; 9 decisions; box violation; failure axes R; delta-v 9.506 m/s; return -28.27
- Episode 6525 (training steps 28215): survival 57031.9 s from initial epoch; 9 decisions; box violation; failure axes R; delta-v 9.506 m/s; return -28.27
- Episode 6550 (training steps 28417): survival 58450.3 s from initial epoch; 9 decisions; box violation; failure axes R, N; delta-v 8.914 m/s; return -27.79
- Episode 6575 (training steps 28610): survival 58450.6 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 9.275 m/s; return -27.28
- Episode 6600 (training steps 28803): survival 57737.9 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 10.668 m/s; return -26.90
- Episode 6625 (training steps 28975): survival 55608.3 s from initial epoch; 8 decisions; box violation; failure axes R; delta-v 8.226 m/s; return -36.22
- Episode 6650 (training steps 29156): survival 56318.3 s from initial epoch; 8 decisions; box violation; failure axes R, N; delta-v 8.431 m/s; return -37.04
- Episode 6675 (training steps 29316): survival 57027.6 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 8.344 m/s; return -27.99
- Episode 6700 (training steps 29500): survival 57737.9 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 10.668 m/s; return -26.90
- Episode 6725 (training steps 29719): survival 57027.6 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 8.344 m/s; return -27.99
- Episode 6750 (training steps 29907): survival 57027.2 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 9.506 m/s; return -27.90
- Episode 6775 (training steps 30074): survival 56321.4 s from initial epoch; 8 decisions; box violation; failure axes N; delta-v 8.418 m/s; return -36.21
- Episode 6800 (training steps 30248): survival 57031.3 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 8.785 m/s; return -27.56
- Episode 6825 (training steps 30452): survival 57741.6 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 10.248 m/s; return -27.15
- Episode 6850 (training steps 30628): survival 57031.3 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 9.506 m/s; return -27.42
- Episode 6875 (training steps 30808): survival 57029.5 s from initial epoch; 9 decisions; box violation; failure axes R; delta-v 10.447 m/s; return -27.44
- Episode 6900 (training steps 31002): survival 57030.0 s from initial epoch; 9 decisions; box violation; failure axes R; delta-v 10.211 m/s; return -26.78
- Episode 6925 (training steps 31210): survival 59867.2 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 10.505 m/s; return -26.74
- Episode 6950 (training steps 31402): survival 57738.9 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 8.195 m/s; return -28.11
- Episode 6975 (training steps 31595): survival 57738.9 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 8.195 m/s; return -28.11
- Episode 7000 (training steps 31777): survival 59158.5 s from initial epoch; 9 decisions; box violation; failure axes R; delta-v 9.357 m/s; return -27.20
- Episode 7025 (training steps 31977): survival 59158.5 s from initial epoch; 9 decisions; box violation; failure axes R; delta-v 9.357 m/s; return -27.20
- Episode 7050 (training steps 32158): survival 59158.5 s from initial epoch; 9 decisions; box violation; failure axes R; delta-v 9.357 m/s; return -27.20
- Episode 7075 (training steps 32351): survival 59868.1 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 9.379 m/s; return -26.99
- Episode 7100 (training steps 32538): survival 57738.9 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 8.357 m/s; return -27.08
- Episode 7125 (training steps 32727): survival 57738.8 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 8.887 m/s; return -27.60
- Episode 7150 (training steps 32925): survival 59156.9 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 9.536 m/s; return -27.65
- Episode 7175 (training steps 33118): survival 59867.2 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 10.505 m/s; return -26.74
- Episode 7200 (training steps 33302): survival 57031.8 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 9.011 m/s; return -27.79
- Episode 7225 (training steps 33491): survival 57027.5 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 9.185 m/s; return -29.08
- Episode 7250 (training steps 33673): survival 59867.2 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 10.094 m/s; return -26.73
- Episode 7275 (training steps 33851): survival 57031.3 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 8.726 m/s; return -27.78
- Episode 7300 (training steps 34035): survival 57741.6 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 9.754 m/s; return -27.42
- Episode 7325 (training steps 34232): survival 57737.2 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 9.786 m/s; return -26.91
- Episode 7350 (training steps 34399): survival 59158.5 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 9.226 m/s; return -26.82
- Episode 7375 (training steps 34572): survival 59158.5 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 9.226 m/s; return -26.82
- Episode 7400 (training steps 34764): survival 57738.8 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 8.887 m/s; return -27.60
- Episode 7425 (training steps 34951): survival 58448.5 s from initial epoch; 9 decisions; box violation; failure axes R, N; delta-v 8.975 m/s; return -27.48
- Episode 7450 (training steps 35159): survival 57741.5 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 10.241 m/s; return -27.08
- Episode 7475 (training steps 35341): survival 58450.3 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 8.529 m/s; return -27.65
- Episode 7500 (training steps 35529): survival 57741.0 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 8.678 m/s; return -26.70
- Episode 7525 (training steps 35696): survival 57027.2 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 9.051 m/s; return -29.61
- Episode 7550 (training steps 35890): survival 58451.2 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 9.251 m/s; return -26.49
- Episode 7575 (training steps 36033): survival 57027.0 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 10.580 m/s; return -30.57
- Episode 7600 (training steps 36195): survival 57027.2 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 9.462 m/s; return -29.87
- Episode 7625 (training steps 36390): survival 57027.2 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 8.644 m/s; return -29.39
- Episode 7650 (training steps 36585): survival 57736.8 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 9.799 m/s; return -27.52
- Episode 7675 (training steps 36779): survival 59156.8 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 10.123 m/s; return -28.19
- Episode 7700 (training steps 36945): survival 58451.1 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 8.726 m/s; return -27.37
- Episode 7725 (training steps 37133): survival 57031.2 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 9.169 m/s; return -28.17
- Episode 7750 (training steps 37337): survival 57740.9 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 8.470 m/s; return -26.47
- Episode 7775 (training steps 37519): survival 57027.2 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 8.691 m/s; return -28.85
- Episode 7800 (training steps 37719): survival 59866.7 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 9.923 m/s; return -27.25
- Episode 7825 (training steps 37888): survival 57027.5 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 9.331 m/s; return -29.21
- Episode 7850 (training steps 38057): survival 58450.3 s from initial epoch; 9 decisions; box violation; failure axes R, N; delta-v 9.088 m/s; return -27.58
- Episode 7875 (training steps 38238): survival 58450.3 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 8.529 m/s; return -27.65
- Episode 7900 (training steps 38415): survival 58447.0 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 9.505 m/s; return -27.39
- Episode 7925 (training steps 38604): survival 57029.9 s from initial epoch; 9 decisions; box violation; failure axes R; delta-v 9.668 m/s; return -27.01
- Episode 7950 (training steps 38800): survival 59161.0 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 9.699 m/s; return -27.36
- Episode 7975 (training steps 38983): survival 59159.8 s from initial epoch; 9 decisions; box violation; failure axes R, N; delta-v 9.242 m/s; return -28.40
- Episode 8000 (training steps 39166): survival 57739.3 s from initial epoch; 9 decisions; box violation; failure axes R; delta-v 9.593 m/s; return -26.59
- Episode 8025 (training steps 39341): survival 57029.9 s from initial epoch; 9 decisions; box violation; failure axes R; delta-v 8.725 m/s; return -27.17
- Episode 8050 (training steps 39501): survival 57739.1 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 7.940 m/s; return -27.16
- Episode 8075 (training steps 39688): survival 58448.9 s from initial epoch; 9 decisions; box violation; failure axes R; delta-v 9.418 m/s; return -27.14
- Episode 8100 (training steps 39877): survival 57031.3 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 8.825 m/s; return -27.68
- Episode 8125 (training steps 40073): survival 58451.2 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 9.251 m/s; return -26.49
- Episode 8150 (training steps 40260): survival 57031.7 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 8.608 m/s; return -28.41
- Episode 8175 (training steps 40454): survival 57740.7 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 9.042 m/s; return -26.85
- Episode 8200 (training steps 40634): survival 56322.7 s from initial epoch; 8 decisions; box violation; failure axes N; delta-v 8.505 m/s; return -36.26
- Episode 8225 (training steps 40839): survival 57737.2 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 9.786 m/s; return -26.91
- Episode 8250 (training steps 41015): survival 59867.3 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 10.117 m/s; return -26.60
- Episode 8275 (training steps 41212): survival 59867.2 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 9.887 m/s; return -26.91
- Episode 8300 (training steps 41402): survival 57738.6 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 10.157 m/s; return -28.05
- Episode 8325 (training steps 41591): survival 58451.5 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 9.014 m/s; return -26.58
- Episode 8350 (training steps 41770): survival 57027.6 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 9.212 m/s; return -28.11
- Episode 8375 (training steps 41947): survival 59157.3 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 10.094 m/s; return -27.33
- Episode 8400 (training steps 42153): survival 57737.7 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 10.346 m/s; return -27.83
- Episode 8425 (training steps 42363): survival 59867.2 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 9.887 m/s; return -26.91
- Episode 8450 (training steps 42536): survival 59161.0 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 9.699 m/s; return -27.36
- Episode 8475 (training steps 42742): survival 59161.5 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 9.475 m/s; return -27.22
- Episode 8500 (training steps 42948): survival 57031.3 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 8.542 m/s; return -27.90
- Episode 8525 (training steps 43142): survival 59869.9 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 10.478 m/s; return -26.26
- Episode 8550 (training steps 43358): survival 58451.1 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 8.726 m/s; return -27.37
- Episode 8575 (training steps 43548): survival 57741.1 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 8.805 m/s; return -26.71
- Episode 8600 (training steps 43717): survival 58451.5 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 8.755 m/s; return -28.17
- Episode 8625 (training steps 43893): survival 58451.3 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 9.064 m/s; return -28.46
- Episode 8650 (training steps 44067): survival 58450.4 s from initial epoch; 9 decisions; box violation; failure axes R; delta-v 9.286 m/s; return -27.16
- Episode 8675 (training steps 44249): survival 57741.3 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 10.423 m/s; return -27.01
- Episode 8700 (training steps 44435): survival 57740.8 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 8.742 m/s; return -26.63
- Episode 8725 (training steps 44635): survival 59869.8 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 10.303 m/s; return -27.09
- Episode 8750 (training steps 44839): survival 59157.4 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 10.117 m/s; return -27.17
- Episode 8775 (training steps 45046): survival 58451.8 s from initial epoch; 9 decisions; box violation; failure axes R; delta-v 9.449 m/s; return -27.55
- Episode 8800 (training steps 45259): survival 57738.6 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 10.157 m/s; return -28.05
- Episode 8825 (training steps 45459): survival 59871.7 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 10.207 m/s; return -26.85
- Episode 8850 (training steps 45648): survival 57737.2 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 9.786 m/s; return -26.91
- Episode 8875 (training steps 45837): survival 57738.8 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 8.887 m/s; return -27.60
- Episode 8900 (training steps 46036): survival 57737.3 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 9.094 m/s; return -26.85
- Episode 8925 (training steps 46209): survival 57031.9 s from initial epoch; 9 decisions; box violation; failure axes R; delta-v 9.344 m/s; return -28.50
- Episode 8950 (training steps 46410): survival 57031.3 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 8.742 m/s; return -27.87
- Episode 8975 (training steps 46569): survival 57737.9 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 10.690 m/s; return -26.87
- Episode 9000 (training steps 46734): survival 57738.0 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 10.684 m/s; return -26.93
- Episode 9025 (training steps 46945): survival 57738.9 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 9.019 m/s; return -27.57
- Episode 9050 (training steps 47131): survival 57739.1 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 9.313 m/s; return -25.61
- Episode 9075 (training steps 47323): survival 57739.1 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 9.313 m/s; return -25.61
- Episode 9100 (training steps 47503): survival 58449.0 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 8.975 m/s; return -27.00
- Episode 9125 (training steps 47683): survival 57031.7 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 8.814 m/s; return -28.14
- Episode 9150 (training steps 47887): survival 57031.7 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 8.814 m/s; return -28.14
- Episode 9175 (training steps 48081): survival 57031.7 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 9.286 m/s; return -27.94
- Episode 9200 (training steps 48254): survival 57031.7 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 9.255 m/s; return -27.96
- Episode 9225 (training steps 48437): survival 57031.5 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 9.093 m/s; return -28.75
- Episode 9250 (training steps 48650): survival 57741.6 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 8.001 m/s; return -27.70
- Episode 9275 (training steps 48845): survival 57032.3 s from initial epoch; 9 decisions; box violation; failure axes R, N; delta-v 9.102 m/s; return -29.29
- Episode 9300 (training steps 49038): survival 57742.0 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 10.317 m/s; return -27.61
- Episode 9325 (training steps 49226): survival 57738.9 s from initial epoch; 9 decisions; box violation; failure axes R; delta-v 9.157 m/s; return -26.80
- Episode 9350 (training steps 49406): survival 57741.9 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 10.300 m/s; return -27.48
- Episode 9375 (training steps 49601): survival 57741.4 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 8.819 m/s; return -27.91
- Episode 9400 (training steps 49782): survival 57031.9 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 9.039 m/s; return -27.49
- Episode 9425 (training steps 49961): survival 57031.6 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 9.093 m/s; return -28.62
- Episode 9450 (training steps 50150): survival 59162.4 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 10.006 m/s; return -27.65
- Episode 9475 (training steps 50346): survival 57031.8 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 8.501 m/s; return -27.83
- Episode 9500 (training steps 50534): survival 59161.9 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 9.283 m/s; return -27.58
- Episode 9525 (training steps 50727): survival 59869.7 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 10.580 m/s; return -27.21
- Episode 9550 (training steps 50906): survival 57027.2 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 9.786 m/s; return -28.01
- Episode 9575 (training steps 51087): survival 58451.8 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 9.182 m/s; return -26.98
- Episode 9600 (training steps 51275): survival 57029.9 s from initial epoch; 9 decisions; box violation; failure axes R; delta-v 9.021 m/s; return -27.04
- Episode 9625 (training steps 51458): survival 58448.7 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 9.437 m/s; return -26.27
- Episode 9650 (training steps 51639): survival 57030.0 s from initial epoch; 9 decisions; box violation; failure axes R; delta-v 9.931 m/s; return -26.60
- Episode 9675 (training steps 51820): survival 58447.0 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 8.594 m/s; return -27.52
- Episode 9700 (training steps 52010): survival 58449.6 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 9.344 m/s; return -26.17
- Episode 9725 (training steps 52199): survival 57738.6 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 10.218 m/s; return -27.88
- Episode 9750 (training steps 52383): survival 58446.6 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 9.102 m/s; return -27.58
- Episode 9775 (training steps 52586): survival 58447.1 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 8.949 m/s; return -27.36
- Episode 9800 (training steps 52776): survival 57032.0 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 9.093 m/s; return -27.53
- Episode 9825 (training steps 52955): survival 57741.7 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 8.284 m/s; return -27.31
- Episode 9850 (training steps 53150): survival 57737.5 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 10.704 m/s; return -27.13
- Episode 9875 (training steps 53365): survival 57741.3 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 10.475 m/s; return -28.31
- Episode 9900 (training steps 53558): survival 57739.3 s from initial epoch; 9 decisions; box violation; failure axes R; delta-v 10.393 m/s; return -26.06
- Episode 9925 (training steps 53739): survival 57031.7 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 9.039 m/s; return -28.23
- Episode 9950 (training steps 53915): survival 59159.4 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 9.519 m/s; return -26.17
- Episode 9975 (training steps 54100): survival 59158.5 s from initial epoch; 9 decisions; box violation; failure axes R; delta-v 9.357 m/s; return -27.20
- Episode 10000 (training steps 54281): survival 59158.5 s from initial epoch; 9 decisions; box violation; failure axes R; delta-v 9.357 m/s; return -27.20

**Notes**

- Add notes here.

--------------------------------------------------------------------------------

## added_midpoint_maneuvers

- Seed: 42
- Episodes completed: 10000
- Training time: 2025.39 s (33.76 min)
- Optimizer updates: 108347
- Mean episode return: -7.843490721527037
- Final optimizer loss: 15.846217155456543
- Model: `results/models/satellite_dqn/dqn_added_midpoint_maneuvers_seed_42_20261210T115726_798145Z.pt`
- Plot: `results/images/satellite_dqn/added_midpoint_maneuvers_seed_42_20261210T115726_798145Z.png`
- Checkpoint: `results/models/satellite_dqn/checkpoint_added_midpoint_maneuvers_seed_42_20261210T115726_798145Z.pt`
- Resumed from: new training run

**Simulation settings**

- Orbit: a=20000000.0 m, e=0.4, i=45.0 deg, RAAN=60.0 deg, argument of periapsis=90.0 deg, true anomaly=359.0 deg
- Spacecraft: mass=12.0 kg, area=1.0 m², drag coefficient=2.2, reflectivity coefficient=1.3
- Forces: ForceConfig(use_sun_gravity=True, use_moon_gravity=True, use_drag=True, use_solar_radiation_pressure=True, use_spaceweather=True, use_solid_tides=True, use_relativistic_correction=True, gravity_deg_ord=2)
- Start epoch: 2025-01-01T00:00:00+00:00
- Episode duration: 432000.0 s; output interval: 900.0 s
- Events: ascending_node, descending_node, apogee, perigee
- Coast midpoint decisions enabled: True
- Event check interval: 900.0 s; box half-width: 4.0 km
- RTN actions [m/s]: ((0.0, 0.0, 0.0), (0.0, -1.0, -2.0), (0.0, -1.0, -1.0), (0.0, -1.0, -0.8), (0.0, -1.0, -0.5), (0.0, -1.0, 0.0), (0.0, -1.0, 0.5), (0.0, -1.0, 0.8), (0.0, -1.0, 1.0), (0.0, -1.0, 2.0), (0.0, -0.5, -2.0), (0.0, -0.5, -1.0), (0.0, -0.5, -0.8), (0.0, -0.5, -0.5), (0.0, -0.5, 0.0), (0.0, -0.5, 0.5), (0.0, -0.5, 0.8), (0.0, -0.5, 1.0), (0.0, -0.5, 2.0), (0.0, -0.3, -2.0), (0.0, -0.3, -1.0), (0.0, -0.3, -0.8), (0.0, -0.3, -0.5), (0.0, -0.3, 0.0), (0.0, -0.3, 0.5), (0.0, -0.3, 0.8), (0.0, -0.3, 1.0), (0.0, -0.3, 2.0), (0.0, -0.25, -2.0), (0.0, -0.25, -1.0), (0.0, -0.25, -0.8), (0.0, -0.25, -0.5), (0.0, -0.25, 0.0), (0.0, -0.25, 0.5), (0.0, -0.25, 0.8), (0.0, -0.25, 1.0), (0.0, -0.25, 2.0), (0.0, 0.0, -2.0), (0.0, 0.0, -1.0), (0.0, 0.0, -0.8), (0.0, 0.0, -0.5), (0.0, 0.0, 0.5), (0.0, 0.0, 0.8), (0.0, 0.0, 1.0), (0.0, 0.0, 2.0), (0.0, 0.25, -2.0), (0.0, 0.25, -1.0), (0.0, 0.25, -0.8), (0.0, 0.25, -0.5), (0.0, 0.25, 0.0), (0.0, 0.25, 0.5), (0.0, 0.25, 0.8), (0.0, 0.25, 1.0), (0.0, 0.25, 2.0), (0.0, 0.3, -2.0), (0.0, 0.3, -1.0), (0.0, 0.3, -0.8), (0.0, 0.3, -0.5), (0.0, 0.3, 0.0), (0.0, 0.3, 0.5), (0.0, 0.3, 0.8), (0.0, 0.3, 1.0), (0.0, 0.3, 2.0), (0.0, 0.5, -2.0), (0.0, 0.5, -1.0), (0.0, 0.5, -0.8), (0.0, 0.5, -0.5), (0.0, 0.5, 0.0), (0.0, 0.5, 0.5), (0.0, 0.5, 0.8), (0.0, 0.5, 1.0), (0.0, 0.5, 2.0), (0.0, 1.0, -2.0), (0.0, 1.0, -1.0), (0.0, 1.0, -0.8), (0.0, 1.0, -0.5), (0.0, 1.0, 0.0), (0.0, 1.0, 0.5), (0.0, 1.0, 0.8), (0.0, 1.0, 1.0), (0.0, 1.0, 2.0))
- Event action restrictions enabled: False
- Initial RTN disturbance [m/s]: (0.0, 0.0, 1.0)

**Training settings**

- Maximum decisions per episode: 1000; hidden width: 64
- Learning rate: 0.001; discount per event: 0.99
- Replay capacity: 20000; batch size: 128; warmup steps: 500
- Target update interval: 250 steps
- Epsilon: start=1.0, end=0.05, decay steps=4000
- Greedy evaluation interval: 25 episodes
- Checkpoint interval: 100 episodes

**Greedy evaluations**

- Episode 25 (training steps 62): survival 2160.4 s from initial epoch; 2 decisions; box violation; failure axes N; delta-v 4.472 m/s; return -92.16
- Episode 50 (training steps 128): survival 2160.4 s from initial epoch; 2 decisions; box violation; failure axes N; delta-v 4.472 m/s; return -92.16
- Episode 75 (training steps 193): survival 2160.4 s from initial epoch; 2 decisions; box violation; failure axes N; delta-v 4.472 m/s; return -92.16
- Episode 100 (training steps 260): survival 2160.4 s from initial epoch; 2 decisions; box violation; failure axes N; delta-v 4.472 m/s; return -92.16
- Episode 125 (training steps 326): survival 2160.4 s from initial epoch; 2 decisions; box violation; failure axes N; delta-v 4.472 m/s; return -92.16
- Episode 150 (training steps 397): survival 2160.4 s from initial epoch; 2 decisions; box violation; failure axes N; delta-v 4.472 m/s; return -92.16
- Episode 175 (training steps 463): survival 2160.4 s from initial epoch; 2 decisions; box violation; failure axes N; delta-v 4.472 m/s; return -92.16
- Episode 200 (training steps 526): survival 2517.3 s from initial epoch; 2 decisions; box violation; failure axes N; delta-v 4.031 m/s; return -92.09
- Episode 225 (training steps 590): survival 2871.5 s from initial epoch; 2 decisions; box violation; failure axes R; delta-v 2.000 m/s; return -91.56
- Episode 250 (training steps 657): survival 5686.8 s from initial epoch; 3 decisions; box violation; failure axes N; delta-v 4.583 m/s; return -82.10
- Episode 275 (training steps 726): survival 6734.7 s from initial epoch; 3 decisions; box violation; failure axes R, N; delta-v 3.005 m/s; return -83.89
- Episode 300 (training steps 791): survival 2872.3 s from initial epoch; 2 decisions; box violation; failure axes N; delta-v 2.900 m/s; return -91.73
- Episode 325 (training steps 860): survival 5682.8 s from initial epoch; 3 decisions; box violation; failure axes R; delta-v 3.887 m/s; return -83.15
- Episode 350 (training steps 924): survival 4631.6 s from initial epoch; 3 decisions; box violation; failure axes R; delta-v 6.495 m/s; return -84.20
- Episode 375 (training steps 997): survival 4633.4 s from initial epoch; 3 decisions; box violation; failure axes R; delta-v 5.886 m/s; return -84.82
- Episode 400 (training steps 1064): survival 2517.2 s from initial epoch; 2 decisions; box violation; failure axes N; delta-v 4.472 m/s; return -92.18
- Episode 425 (training steps 1126): survival 2517.2 s from initial epoch; 2 decisions; box violation; failure axes N; delta-v 4.472 m/s; return -92.18
- Episode 450 (training steps 1187): survival 2517.2 s from initial epoch; 2 decisions; box violation; failure axes N; delta-v 4.472 m/s; return -92.18
- Episode 475 (training steps 1252): survival 2517.2 s from initial epoch; 2 decisions; box violation; failure axes N; delta-v 4.472 m/s; return -92.18
- Episode 500 (training steps 1318): survival 2517.2 s from initial epoch; 2 decisions; box violation; failure axes N; delta-v 4.472 m/s; return -92.18
- Episode 525 (training steps 1385): survival 2517.2 s from initial epoch; 2 decisions; box violation; failure axes N; delta-v 4.298 m/s; return -92.18
- Episode 550 (training steps 1449): survival 2517.2 s from initial epoch; 2 decisions; box violation; failure axes N; delta-v 4.298 m/s; return -92.18
- Episode 575 (training steps 1513): survival 2517.1 s from initial epoch; 2 decisions; box violation; failure axes N; delta-v 3.180 m/s; return -91.67
- Episode 600 (training steps 1580): survival 6735.4 s from initial epoch; 3 decisions; box violation; failure axes R; delta-v 2.470 m/s; return -82.65
- Episode 625 (training steps 1652): survival 6734.7 s from initial epoch; 3 decisions; box violation; failure axes R, N; delta-v 3.005 m/s; return -84.03
- Episode 650 (training steps 1727): survival 7787.9 s from initial epoch; 3 decisions; box violation; failure axes R; delta-v 2.222 m/s; return -82.18
- Episode 675 (training steps 1799): survival 8840.6 s from initial epoch; 3 decisions; box violation; failure axes R; delta-v 1.687 m/s; return -81.57
- Episode 700 (training steps 1875): survival 8842.6 s from initial epoch; 3 decisions; box violation; failure axes R; delta-v 2.556 m/s; return -81.67
- Episode 725 (training steps 1948): survival 17264.2 s from initial epoch; 5 decisions; box violation; failure axes R; delta-v 5.095 m/s; return -64.09
- Episode 750 (training steps 2025): survival 5688.9 s from initial epoch; 3 decisions; box violation; failure axes N; delta-v 3.599 m/s; return -81.77
- Episode 775 (training steps 2100): survival 10948.0 s from initial epoch; 4 decisions; box violation; failure axes N; delta-v 2.133 m/s; return -73.00
- Episode 800 (training steps 2170): survival 7789.3 s from initial epoch; 3 decisions; box violation; failure axes N; delta-v 2.825 m/s; return -81.74
- Episode 825 (training steps 2249): survival 8842.4 s from initial epoch; 3 decisions; box violation; failure axes R; delta-v 1.873 m/s; return -81.91
- Episode 850 (training steps 2319): survival 8844.1 s from initial epoch; 3 decisions; box violation; failure axes N; delta-v 2.300 m/s; return -81.37
- Episode 875 (training steps 2401): survival 5685.8 s from initial epoch; 3 decisions; box violation; failure axes R; delta-v 3.061 m/s; return -82.29
- Episode 900 (training steps 2468): survival 13052.3 s from initial epoch; 4 decisions; box violation; failure axes N; delta-v 2.899 m/s; return -72.39
- Episode 925 (training steps 2546): survival 6735.0 s from initial epoch; 3 decisions; box violation; failure axes R; delta-v 4.280 m/s; return -82.66
- Episode 950 (training steps 2612): survival 6736.4 s from initial epoch; 3 decisions; box violation; failure axes R; delta-v 3.657 m/s; return -81.66
- Episode 975 (training steps 2681): survival 5688.1 s from initial epoch; 3 decisions; box violation; failure axes N; delta-v 4.869 m/s; return -81.76
- Episode 1000 (training steps 2743): survival 5683.5 s from initial epoch; 3 decisions; box violation; failure axes R; delta-v 4.252 m/s; return -82.94
- Episode 1025 (training steps 2820): survival 9894.1 s from initial epoch; 4 decisions; box violation; failure axes R; delta-v 3.632 m/s; return -73.16
- Episode 1050 (training steps 2898): survival 6736.9 s from initial epoch; 3 decisions; box violation; failure axes R; delta-v 3.140 m/s; return -81.72
- Episode 1075 (training steps 2972): survival 13053.2 s from initial epoch; 4 decisions; box violation; failure axes N; delta-v 4.731 m/s; return -72.17
- Episode 1100 (training steps 3049): survival 29953.2 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 8.260 m/s; return -24.70
- Episode 1125 (training steps 3123): survival 8836.8 s from initial epoch; 3 decisions; box violation; failure axes R; delta-v 3.575 m/s; return -83.30
- Episode 1150 (training steps 3209): survival 16212.8 s from initial epoch; 5 decisions; box violation; failure axes R; delta-v 4.856 m/s; return -62.77
- Episode 1175 (training steps 3280): survival 13058.4 s from initial epoch; 4 decisions; box violation; failure axes N; delta-v 5.136 m/s; return -72.75
- Episode 1200 (training steps 3354): survival 8842.1 s from initial epoch; 3 decisions; box violation; failure axes R; delta-v 3.483 m/s; return -81.53
- Episode 1225 (training steps 3434): survival 12005.4 s from initial epoch; 4 decisions; box violation; failure axes R; delta-v 4.441 m/s; return -72.22
- Episode 1250 (training steps 3509): survival 8847.6 s from initial epoch; 3 decisions; box violation; failure axes R; delta-v 3.459 m/s; return -81.61
- Episode 1275 (training steps 3582): survival 17263.0 s from initial epoch; 5 decisions; box violation; failure axes N; delta-v 5.732 m/s; return -62.98
- Episode 1300 (training steps 3665): survival 7794.6 s from initial epoch; 3 decisions; box violation; failure axes R; delta-v 3.531 m/s; return -81.87
- Episode 1325 (training steps 3738): survival 7794.6 s from initial epoch; 3 decisions; box violation; failure axes R; delta-v 3.338 m/s; return -81.83
- Episode 1350 (training steps 3814): survival 6739.4 s from initial epoch; 3 decisions; box violation; failure axes R; delta-v 2.148 m/s; return -82.36
- Episode 1375 (training steps 3891): survival 10943.4 s from initial epoch; 4 decisions; box violation; failure axes R; delta-v 4.257 m/s; return -71.78
- Episode 1400 (training steps 3975): survival 7792.2 s from initial epoch; 3 decisions; box violation; failure axes N; delta-v 2.016 m/s; return -81.72
- Episode 1425 (training steps 4050): survival 6740.6 s from initial epoch; 3 decisions; box violation; failure axes R; delta-v 1.154 m/s; return -81.78
- Episode 1450 (training steps 4129): survival 7789.0 s from initial epoch; 3 decisions; box violation; failure axes N; delta-v 2.616 m/s; return -81.84
- Episode 1475 (training steps 4209): survival 10946.8 s from initial epoch; 4 decisions; box violation; failure axes R; delta-v 3.413 m/s; return -72.16
- Episode 1500 (training steps 4283): survival 4635.4 s from initial epoch; 3 decisions; box violation; failure axes R; delta-v 2.021 m/s; return -82.32
- Episode 1525 (training steps 4365): survival 12006.0 s from initial epoch; 4 decisions; box violation; failure axes N; delta-v 3.680 m/s; return -71.94
- Episode 1550 (training steps 4450): survival 13047.4 s from initial epoch; 4 decisions; box violation; failure axes R, N; delta-v 4.237 m/s; return -73.71
- Episode 1575 (training steps 4530): survival 7790.8 s from initial epoch; 3 decisions; box violation; failure axes N; delta-v 2.062 m/s; return -81.35
- Episode 1600 (training steps 4611): survival 24627.6 s from initial epoch; 6 decisions; box violation; failure axes N; delta-v 6.829 m/s; return -54.21
- Episode 1625 (training steps 4685): survival 8837.5 s from initial epoch; 3 decisions; box violation; failure axes R; delta-v 3.036 m/s; return -83.61
- Episode 1650 (training steps 4768): survival 10943.3 s from initial epoch; 4 decisions; box violation; failure axes R; delta-v 4.038 m/s; return -73.80
- Episode 1675 (training steps 4848): survival 10944.4 s from initial epoch; 4 decisions; box violation; failure axes R; delta-v 4.649 m/s; return -72.53
- Episode 1700 (training steps 4927): survival 10943.3 s from initial epoch; 4 decisions; box violation; failure axes R; delta-v 5.157 m/s; return -73.31
- Episode 1725 (training steps 5024): survival 10944.4 s from initial epoch; 4 decisions; box violation; failure axes R; delta-v 4.649 m/s; return -72.53
- Episode 1750 (training steps 5112): survival 10943.3 s from initial epoch; 4 decisions; box violation; failure axes R; delta-v 4.149 m/s; return -72.56
- Episode 1775 (training steps 5207): survival 10942.8 s from initial epoch; 4 decisions; box violation; failure axes R; delta-v 4.680 m/s; return -72.77
- Episode 1800 (training steps 5297): survival 10943.3 s from initial epoch; 4 decisions; box violation; failure axes R; delta-v 4.768 m/s; return -72.75
- Episode 1825 (training steps 5384): survival 10943.3 s from initial epoch; 4 decisions; box violation; failure axes R; delta-v 4.149 m/s; return -72.56
- Episode 1850 (training steps 5465): survival 10943.3 s from initial epoch; 4 decisions; box violation; failure axes R; delta-v 4.768 m/s; return -72.75
- Episode 1875 (training steps 5552): survival 10944.9 s from initial epoch; 4 decisions; box violation; failure axes R; delta-v 4.792 m/s; return -71.84
- Episode 1900 (training steps 5642): survival 10944.4 s from initial epoch; 4 decisions; box violation; failure axes R; delta-v 4.649 m/s; return -72.53
- Episode 1925 (training steps 5726): survival 10944.9 s from initial epoch; 4 decisions; box violation; failure axes R; delta-v 4.792 m/s; return -71.84
- Episode 1950 (training steps 5811): survival 10943.8 s from initial epoch; 4 decisions; box violation; failure axes R; delta-v 4.174 m/s; return -71.75
- Episode 1975 (training steps 5900): survival 10942.1 s from initial epoch; 4 decisions; box violation; failure axes R; delta-v 4.257 m/s; return -71.81
- Episode 2000 (training steps 5995): survival 10943.8 s from initial epoch; 4 decisions; box violation; failure axes R; delta-v 4.381 m/s; return -71.86
- Episode 2025 (training steps 6085): survival 10943.8 s from initial epoch; 4 decisions; box violation; failure axes R; delta-v 4.381 m/s; return -71.86
- Episode 2050 (training steps 6170): survival 10943.3 s from initial epoch; 4 decisions; box violation; failure axes R; delta-v 4.512 m/s; return -71.87
- Episode 2075 (training steps 6252): survival 10944.9 s from initial epoch; 4 decisions; box violation; failure axes R; delta-v 4.792 m/s; return -71.84
- Episode 2100 (training steps 6339): survival 10943.8 s from initial epoch; 4 decisions; box violation; failure axes R; delta-v 4.174 m/s; return -71.75
- Episode 2125 (training steps 6440): survival 10941.6 s from initial epoch; 4 decisions; box violation; failure axes R; delta-v 4.174 m/s; return -71.80
- Episode 2150 (training steps 6528): survival 10943.3 s from initial epoch; 4 decisions; box violation; failure axes R; delta-v 4.704 m/s; return -71.95
- Episode 2175 (training steps 6612): survival 10943.3 s from initial epoch; 4 decisions; box violation; failure axes R; delta-v 4.512 m/s; return -72.00
- Episode 2200 (training steps 6697): survival 10943.3 s from initial epoch; 4 decisions; box violation; failure axes R; delta-v 4.512 m/s; return -72.00
- Episode 2225 (training steps 6789): survival 10942.1 s from initial epoch; 4 decisions; box violation; failure axes R; delta-v 4.257 m/s; return -71.81
- Episode 2250 (training steps 6880): survival 10942.7 s from initial epoch; 4 decisions; box violation; failure axes R; delta-v 3.674 m/s; return -71.77
- Episode 2275 (training steps 6967): survival 10943.8 s from initial epoch; 4 decisions; box violation; failure axes R; delta-v 4.174 m/s; return -71.75
- Episode 2300 (training steps 7057): survival 10943.4 s from initial epoch; 4 decisions; box violation; failure axes R; delta-v 4.257 m/s; return -71.87
- Episode 2325 (training steps 7150): survival 10943.4 s from initial epoch; 4 decisions; box violation; failure axes R; delta-v 4.257 m/s; return -71.87
- Episode 2350 (training steps 7240): survival 10943.4 s from initial epoch; 4 decisions; box violation; failure axes R; delta-v 3.974 m/s; return -71.76
- Episode 2375 (training steps 7323): survival 10942.7 s from initial epoch; 4 decisions; box violation; failure axes R; delta-v 4.174 m/s; return -71.80
- Episode 2400 (training steps 7417): survival 10943.3 s from initial epoch; 4 decisions; box violation; failure axes R; delta-v 4.704 m/s; return -71.95
- Episode 2425 (training steps 7507): survival 10941.6 s from initial epoch; 4 decisions; box violation; failure axes R; delta-v 4.174 m/s; return -71.80
- Episode 2450 (training steps 7590): survival 10943.3 s from initial epoch; 4 decisions; box violation; failure axes R; delta-v 4.512 m/s; return -71.87
- Episode 2475 (training steps 7684): survival 10942.7 s from initial epoch; 4 decisions; box violation; failure axes R; delta-v 3.674 m/s; return -71.77
- Episode 2500 (training steps 7776): survival 10943.3 s from initial epoch; 4 decisions; box violation; failure axes R; delta-v 4.512 m/s; return -71.87
- Episode 2525 (training steps 7862): survival 10943.3 s from initial epoch; 4 decisions; box violation; failure axes R; delta-v 4.512 m/s; return -72.00
- Episode 2550 (training steps 7951): survival 10942.7 s from initial epoch; 4 decisions; box violation; failure axes R; delta-v 3.674 m/s; return -71.77
- Episode 2575 (training steps 8041): survival 10943.8 s from initial epoch; 4 decisions; box violation; failure axes R; delta-v 4.617 m/s; return -71.99
- Episode 2600 (training steps 8131): survival 10943.8 s from initial epoch; 4 decisions; box violation; failure axes R; delta-v 4.792 m/s; return -71.94
- Episode 2625 (training steps 8221): survival 10942.7 s from initial epoch; 4 decisions; box violation; failure axes R; delta-v 4.174 m/s; return -71.80
- Episode 2650 (training steps 8305): survival 10943.4 s from initial epoch; 4 decisions; box violation; failure axes R; delta-v 4.257 m/s; return -71.78
- Episode 2675 (training steps 8399): survival 5685.9 s from initial epoch; 3 decisions; box violation; failure axes R; delta-v 3.798 m/s; return -82.16
- Episode 2700 (training steps 8496): survival 10943.4 s from initial epoch; 4 decisions; box violation; failure axes R; delta-v 4.257 m/s; return -71.87
- Episode 2725 (training steps 8597): survival 10943.8 s from initial epoch; 4 decisions; box violation; failure axes R; delta-v 4.381 m/s; return -71.77
- Episode 2750 (training steps 8715): survival 22524.9 s from initial epoch; 6 decisions; box violation; failure axes R; delta-v 6.494 m/s; return -53.32
- Episode 2775 (training steps 8822): survival 28178.0 s from initial epoch; 8 decisions; box violation; failure axes R; delta-v 7.652 m/s; return -34.01
- Episode 2800 (training steps 8951): survival 22524.7 s from initial epoch; 6 decisions; box violation; failure axes R; delta-v 6.495 m/s; return -53.06
- Episode 2825 (training steps 9069): survival 22524.7 s from initial epoch; 6 decisions; box violation; failure axes R; delta-v 6.495 m/s; return -53.06
- Episode 2850 (training steps 9215): survival 24629.1 s from initial epoch; 6 decisions; box violation; failure axes R, N; delta-v 6.669 m/s; return -54.05
- Episode 2875 (training steps 9351): survival 24629.1 s from initial epoch; 6 decisions; box violation; failure axes R, N; delta-v 6.669 m/s; return -54.05
- Episode 2900 (training steps 9474): survival 24629.1 s from initial epoch; 6 decisions; box violation; failure axes R, N; delta-v 6.669 m/s; return -54.05
- Episode 2925 (training steps 9599): survival 24629.1 s from initial epoch; 6 decisions; box violation; failure axes R, N; delta-v 6.669 m/s; return -54.05
- Episode 2950 (training steps 9716): survival 24629.1 s from initial epoch; 6 decisions; box violation; failure axes R, N; delta-v 6.669 m/s; return -54.05
- Episode 2975 (training steps 9846): survival 29243.2 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 8.418 m/s; return -24.38
- Episode 3000 (training steps 9975): survival 29953.5 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 8.616 m/s; return -23.47
- Episode 3025 (training steps 10134): survival 29243.2 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 8.418 m/s; return -24.38
- Episode 3050 (training steps 10287): survival 29243.1 s from initial epoch; 9 decisions; box violation; failure axes N; delta-v 8.542 m/s; return -24.50
- Episode 3075 (training steps 10461): survival 32779.6 s from initial epoch; 11 decisions; box violation; failure axes R; delta-v 12.654 m/s; return -7.00
- Episode 3100 (training steps 10658): survival 34883.6 s from initial epoch; 11 decisions; box violation; failure axes R; delta-v 12.953 m/s; return -6.26
- Episode 3125 (training steps 10838): survival 34883.6 s from initial epoch; 11 decisions; box violation; failure axes R; delta-v 12.953 m/s; return -6.26
- Episode 3150 (training steps 11005): survival 34886.4 s from initial epoch; 11 decisions; box violation; failure axes N; delta-v 12.418 m/s; return -7.05
- Episode 3175 (training steps 11209): survival 34886.4 s from initial epoch; 11 decisions; box violation; failure axes N; delta-v 12.418 m/s; return -7.05
- Episode 3200 (training steps 11413): survival 34883.6 s from initial epoch; 11 decisions; box violation; failure axes R; delta-v 12.953 m/s; return -6.26
- Episode 3225 (training steps 11600): survival 34883.6 s from initial epoch; 11 decisions; box violation; failure axes R; delta-v 12.953 m/s; return -6.26
- Episode 3250 (training steps 11809): survival 34886.4 s from initial epoch; 11 decisions; box violation; failure axes N; delta-v 12.418 m/s; return -7.05
- Episode 3275 (training steps 12002): survival 34886.4 s from initial epoch; 11 decisions; box violation; failure axes N; delta-v 12.418 m/s; return -7.05
- Episode 3300 (training steps 12208): survival 34886.4 s from initial epoch; 11 decisions; box violation; failure axes N; delta-v 12.418 m/s; return -7.05
- Episode 3325 (training steps 12406): survival 39097.9 s from initial epoch; 12 decisions; box violation; failure axes N; delta-v 13.449 m/s; return 3.22
- Episode 3350 (training steps 12598): survival 33832.7 s from initial epoch; 11 decisions; box violation; failure axes R; delta-v 12.888 m/s; return -6.52
- Episode 3375 (training steps 12803): survival 33832.7 s from initial epoch; 11 decisions; box violation; failure axes R; delta-v 12.888 m/s; return -6.52
- Episode 3400 (training steps 13000): survival 47514.6 s from initial epoch; 13 decisions; box violation; failure axes N; delta-v 15.015 m/s; return 12.52
- Episode 3425 (training steps 13193): survival 47514.6 s from initial epoch; 13 decisions; box violation; failure axes N; delta-v 15.015 m/s; return 12.52
- Episode 3450 (training steps 13414): survival 47514.6 s from initial epoch; 13 decisions; box violation; failure axes N; delta-v 15.015 m/s; return 12.52
- Episode 3475 (training steps 13655): survival 47514.6 s from initial epoch; 13 decisions; box violation; failure axes N; delta-v 15.015 m/s; return 12.52
- Episode 3500 (training steps 13888): survival 47514.6 s from initial epoch; 13 decisions; box violation; failure axes N; delta-v 15.015 m/s; return 12.52
- Episode 3525 (training steps 14076): survival 47514.6 s from initial epoch; 13 decisions; box violation; failure axes N; delta-v 15.015 m/s; return 12.52
- Episode 3550 (training steps 14288): survival 47514.6 s from initial epoch; 13 decisions; box violation; failure axes N; delta-v 15.015 m/s; return 12.52
- Episode 3575 (training steps 14486): survival 47514.6 s from initial epoch; 13 decisions; box violation; failure axes N; delta-v 15.015 m/s; return 12.52
- Episode 3600 (training steps 14736): survival 47514.6 s from initial epoch; 13 decisions; box violation; failure axes N; delta-v 15.015 m/s; return 12.52
- Episode 3625 (training steps 14973): survival 47514.6 s from initial epoch; 13 decisions; box violation; failure axes N; delta-v 15.015 m/s; return 12.52
- Episode 3650 (training steps 15188): survival 47514.6 s from initial epoch; 13 decisions; box violation; failure axes N; delta-v 15.015 m/s; return 12.52
- Episode 3675 (training steps 15423): survival 47514.6 s from initial epoch; 13 decisions; box violation; failure axes N; delta-v 15.015 m/s; return 12.52
- Episode 3700 (training steps 15651): survival 47514.6 s from initial epoch; 13 decisions; box violation; failure axes N; delta-v 15.015 m/s; return 12.52
- Episode 3725 (training steps 15882): survival 54550.9 s from initial epoch; 15 decisions; box violation; failure axes R; delta-v 16.268 m/s; return 31.45
- Episode 3750 (training steps 16103): survival 54550.9 s from initial epoch; 15 decisions; box violation; failure axes R; delta-v 16.268 m/s; return 31.45
- Episode 3775 (training steps 16352): survival 54550.9 s from initial epoch; 15 decisions; box violation; failure axes R; delta-v 16.268 m/s; return 31.45
- Episode 3800 (training steps 16589): survival 54550.9 s from initial epoch; 15 decisions; box violation; failure axes R; delta-v 16.268 m/s; return 31.45
- Episode 3825 (training steps 16818): survival 54551.0 s from initial epoch; 15 decisions; box violation; failure axes R; delta-v 15.935 m/s; return 31.36
- Episode 3850 (training steps 17096): survival 54551.0 s from initial epoch; 15 decisions; box violation; failure axes R; delta-v 15.935 m/s; return 31.36
- Episode 3875 (training steps 17371): survival 54551.0 s from initial epoch; 15 decisions; box violation; failure axes R; delta-v 15.935 m/s; return 31.36
- Episode 3900 (training steps 17621): survival 54550.9 s from initial epoch; 15 decisions; box violation; failure axes R; delta-v 15.985 m/s; return 31.39
- Episode 3925 (training steps 17886): survival 54550.9 s from initial epoch; 15 decisions; box violation; failure axes R; delta-v 15.985 m/s; return 31.39
- Episode 3950 (training steps 18158): survival 54550.9 s from initial epoch; 15 decisions; box violation; failure axes R; delta-v 16.268 m/s; return 31.45
- Episode 3975 (training steps 18435): survival 54551.2 s from initial epoch; 15 decisions; box violation; failure axes R; delta-v 17.685 m/s; return 30.87
- Episode 4000 (training steps 18728): survival 54550.9 s from initial epoch; 15 decisions; box violation; failure axes R; delta-v 16.268 m/s; return 31.24
- Episode 4025 (training steps 18980): survival 54551.2 s from initial epoch; 15 decisions; box violation; failure axes R; delta-v 17.685 m/s; return 30.87
- Episode 4050 (training steps 19262): survival 54196.4 s from initial epoch; 15 decisions; box violation; failure axes R; delta-v 16.803 m/s; return 31.02
- Episode 4075 (training steps 19536): survival 54196.4 s from initial epoch; 15 decisions; box violation; failure axes R; delta-v 16.803 m/s; return 31.02
- Episode 4100 (training steps 19838): survival 54196.4 s from initial epoch; 15 decisions; box violation; failure axes R; delta-v 16.803 m/s; return 31.02
- Episode 4125 (training steps 20147): survival 54550.9 s from initial epoch; 15 decisions; box violation; failure axes R; delta-v 16.268 m/s; return 31.24
- Episode 4150 (training steps 20425): survival 54550.9 s from initial epoch; 15 decisions; box violation; failure axes R; delta-v 16.268 m/s; return 31.24
- Episode 4175 (training steps 20690): survival 54550.9 s from initial epoch; 15 decisions; box violation; failure axes R; delta-v 16.540 m/s; return 31.45
- Episode 4200 (training steps 20982): survival 54550.9 s from initial epoch; 15 decisions; box violation; failure axes R; delta-v 16.540 m/s; return 31.45
- Episode 4225 (training steps 21225): survival 54196.3 s from initial epoch; 15 decisions; box violation; failure axes R; delta-v 16.729 m/s; return 31.39
- Episode 4250 (training steps 21505): survival 48565.8 s from initial epoch; 14 decisions; box violation; failure axes N; delta-v 15.150 m/s; return 21.13
- Episode 4275 (training steps 21775): survival 54905.7 s from initial epoch; 16 decisions; box violation; failure axes R; delta-v 18.803 m/s; return 39.45
- Episode 4300 (training steps 22056): survival 48565.8 s from initial epoch; 14 decisions; box violation; failure axes N; delta-v 15.150 m/s; return 21.13
- Episode 4325 (training steps 22345): survival 54905.7 s from initial epoch; 16 decisions; box violation; failure axes R; delta-v 18.803 m/s; return 39.45
- Episode 4350 (training steps 22596): survival 54905.7 s from initial epoch; 16 decisions; box violation; failure axes R; delta-v 18.803 m/s; return 39.45
- Episode 4375 (training steps 22916): survival 54905.7 s from initial epoch; 16 decisions; box violation; failure axes R; delta-v 18.803 m/s; return 39.45
- Episode 4400 (training steps 23258): survival 54905.6 s from initial epoch; 16 decisions; box violation; failure axes R; delta-v 17.921 m/s; return 39.09
- Episode 4425 (training steps 23555): survival 54905.6 s from initial epoch; 16 decisions; box violation; failure axes R; delta-v 17.921 m/s; return 39.09
- Episode 4450 (training steps 23877): survival 54905.6 s from initial epoch; 16 decisions; box violation; failure axes R; delta-v 17.921 m/s; return 39.09
- Episode 4475 (training steps 24164): survival 54905.7 s from initial epoch; 16 decisions; box violation; failure axes R; delta-v 17.386 m/s; return 39.30
- Episode 4500 (training steps 24491): survival 54905.6 s from initial epoch; 16 decisions; box violation; failure axes R; delta-v 17.747 m/s; return 39.35
- Episode 4525 (training steps 24772): survival 54905.7 s from initial epoch; 16 decisions; box violation; failure axes R; delta-v 17.386 m/s; return 39.30
- Episode 4550 (training steps 25063): survival 54905.7 s from initial epoch; 16 decisions; box violation; failure axes R; delta-v 17.386 m/s; return 39.30
- Episode 4575 (training steps 25331): survival 55615.5 s from initial epoch; 16 decisions; box violation; failure axes R; delta-v 19.039 m/s; return 40.33
- Episode 4600 (training steps 25639): survival 55615.5 s from initial epoch; 16 decisions; box violation; failure axes R; delta-v 19.039 m/s; return 40.33
- Episode 4625 (training steps 25937): survival 55615.5 s from initial epoch; 16 decisions; box violation; failure axes R; delta-v 19.039 m/s; return 40.33
- Episode 4650 (training steps 26249): survival 35939.4 s from initial epoch; 11 decisions; box violation; failure axes R; delta-v 13.338 m/s; return -5.46
- Episode 4675 (training steps 26531): survival 54905.5 s from initial epoch; 16 decisions; box violation; failure axes R; delta-v 19.039 m/s; return 39.52
- Episode 4700 (training steps 26817): survival 59875.4 s from initial epoch; 18 decisions; box violation; failure axes R; delta-v 23.193 m/s; return 58.99
- Episode 4725 (training steps 27085): survival 59164.5 s from initial epoch; 18 decisions; box violation; failure axes N; delta-v 21.540 m/s; return 58.94
- Episode 4750 (training steps 27363): survival 59164.5 s from initial epoch; 18 decisions; box violation; failure axes N; delta-v 21.516 m/s; return 58.93
- Episode 4775 (training steps 27666): survival 59876.2 s from initial epoch; 18 decisions; box violation; failure axes R; delta-v 23.101 m/s; return 59.17
- Episode 4800 (training steps 27999): survival 59876.2 s from initial epoch; 18 decisions; box violation; failure axes R; delta-v 23.101 m/s; return 59.17
- Episode 4825 (training steps 28308): survival 59876.4 s from initial epoch; 18 decisions; box violation; failure axes R; delta-v 22.818 m/s; return 60.35
- Episode 4850 (training steps 28678): survival 59876.2 s from initial epoch; 18 decisions; box violation; failure axes R; delta-v 23.101 m/s; return 59.17
- Episode 4875 (training steps 28975): survival 63032.6 s from initial epoch; 19 decisions; box violation; failure axes R; delta-v 23.665 m/s; return 67.62
- Episode 4900 (training steps 29275): survival 58099.1 s from initial epoch; 17 decisions; box violation; failure axes N; delta-v 19.187 m/s; return 49.29
- Episode 4925 (training steps 29573): survival 71445.3 s from initial epoch; 21 decisions; box violation; failure axes R, N; delta-v 26.895 m/s; return 85.06
- Episode 4950 (training steps 29960): survival 75659.1 s from initial epoch; 21 decisions; box violation; failure axes R; delta-v 25.513 m/s; return 87.11
- Episode 4975 (training steps 30258): survival 61980.3 s from initial epoch; 19 decisions; box violation; failure axes R; delta-v 23.451 m/s; return 67.88
- Episode 5000 (training steps 30602): survival 71448.0 s from initial epoch; 21 decisions; box violation; failure axes N; delta-v 26.577 m/s; return 85.59
- Episode 5025 (training steps 30973): survival 75659.1 s from initial epoch; 21 decisions; box violation; failure axes R; delta-v 25.513 m/s; return 87.11
- Episode 5050 (training steps 31295): survival 75659.1 s from initial epoch; 21 decisions; box violation; failure axes R; delta-v 25.513 m/s; return 87.11
- Episode 5075 (training steps 31631): survival 61980.5 s from initial epoch; 19 decisions; box violation; failure axes R; delta-v 23.595 m/s; return 68.07
- Episode 5100 (training steps 32004): survival 75659.1 s from initial epoch; 21 decisions; box violation; failure axes R; delta-v 25.513 m/s; return 87.11
- Episode 5125 (training steps 32369): survival 75659.1 s from initial epoch; 21 decisions; box violation; failure axes R; delta-v 25.513 m/s; return 87.11
- Episode 5150 (training steps 32646): survival 33831.9 s from initial epoch; 11 decisions; box violation; failure axes R; delta-v 12.842 m/s; return -6.64
- Episode 5175 (training steps 32905): survival 33831.9 s from initial epoch; 11 decisions; box violation; failure axes R; delta-v 12.842 m/s; return -6.64
- Episode 5200 (training steps 33170): survival 75659.1 s from initial epoch; 21 decisions; box violation; failure axes R; delta-v 25.513 m/s; return 87.11
- Episode 5225 (training steps 33491): survival 75659.1 s from initial epoch; 21 decisions; box violation; failure axes R; delta-v 25.513 m/s; return 87.11
- Episode 5250 (training steps 33816): survival 75659.1 s from initial epoch; 21 decisions; box violation; failure axes R; delta-v 25.513 m/s; return 87.11
- Episode 5275 (training steps 34209): survival 71445.3 s from initial epoch; 21 decisions; box violation; failure axes R, N; delta-v 26.895 m/s; return 85.06
- Episode 5300 (training steps 34541): survival 71445.4 s from initial epoch; 21 decisions; box violation; failure axes R; delta-v 26.073 m/s; return 85.61
- Episode 5325 (training steps 34829): survival 75659.1 s from initial epoch; 21 decisions; box violation; failure axes R; delta-v 25.513 m/s; return 87.11
- Episode 5350 (training steps 35254): survival 75659.1 s from initial epoch; 21 decisions; box violation; failure axes R; delta-v 25.513 m/s; return 87.11
- Episode 5375 (training steps 35564): survival 75659.1 s from initial epoch; 21 decisions; box violation; failure axes R; delta-v 25.513 m/s; return 87.11
- Episode 5400 (training steps 35894): survival 75659.1 s from initial epoch; 21 decisions; box violation; failure axes R; delta-v 25.513 m/s; return 87.11
- Episode 5425 (training steps 36168): survival 75659.1 s from initial epoch; 21 decisions; box violation; failure axes R; delta-v 25.513 m/s; return 87.11
- Episode 5450 (training steps 36524): survival 75659.1 s from initial epoch; 21 decisions; box violation; failure axes R; delta-v 25.513 m/s; return 87.11
- Episode 5475 (training steps 36875): survival 75659.1 s from initial epoch; 21 decisions; box violation; failure axes R; delta-v 25.513 m/s; return 87.11
- Episode 5500 (training steps 37238): survival 71446.7 s from initial epoch; 21 decisions; box violation; failure axes R; delta-v 25.513 m/s; return 86.21
- Episode 5525 (training steps 37625): survival 67240.3 s from initial epoch; 20 decisions; box violation; failure axes N; delta-v 24.124 m/s; return 78.23
- Episode 5550 (training steps 37932): survival 67240.3 s from initial epoch; 20 decisions; box violation; failure axes N; delta-v 24.124 m/s; return 78.23
- Episode 5575 (training steps 38231): survival 67240.3 s from initial epoch; 20 decisions; box violation; failure axes N; delta-v 24.124 m/s; return 78.23
- Episode 5600 (training steps 38568): survival 66188.0 s from initial epoch; 20 decisions; box violation; failure axes N; delta-v 23.824 m/s; return 78.50
- Episode 5625 (training steps 38905): survival 66187.9 s from initial epoch; 20 decisions; box violation; failure axes N; delta-v 24.124 m/s; return 77.87
- Episode 5650 (training steps 39280): survival 66187.9 s from initial epoch; 20 decisions; box violation; failure axes N; delta-v 24.124 m/s; return 77.87
- Episode 5675 (training steps 39543): survival 67240.2 s from initial epoch; 20 decisions; box violation; failure axes N; delta-v 24.099 m/s; return 78.23
- Episode 5700 (training steps 39919): survival 67240.2 s from initial epoch; 20 decisions; box violation; failure axes N; delta-v 24.099 m/s; return 78.23
- Episode 5725 (training steps 40281): survival 67240.3 s from initial epoch; 20 decisions; box violation; failure axes N; delta-v 24.124 m/s; return 78.23
- Episode 5750 (training steps 40624): survival 63033.2 s from initial epoch; 19 decisions; box violation; failure axes R; delta-v 23.744 m/s; return 68.28
- Episode 5775 (training steps 40983): survival 120382.0 s from initial epoch; 35 decisions; box violation; failure axes N; delta-v 43.468 m/s; return 220.10
- Episode 5800 (training steps 41385): survival 123537.0 s from initial epoch; 36 decisions; box violation; failure axes N; delta-v 43.841 m/s; return 229.85
- Episode 5825 (training steps 41768): survival 61980.7 s from initial epoch; 19 decisions; box violation; failure axes R; delta-v 23.939 m/s; return 68.29
- Episode 5850 (training steps 42171): survival 123537.0 s from initial epoch; 36 decisions; box violation; failure axes N; delta-v 43.841 m/s; return 229.85
- Episode 5875 (training steps 42632): survival 123538.6 s from initial epoch; 36 decisions; box violation; failure axes R, N; delta-v 43.621 m/s; return 229.81
- Episode 5900 (training steps 43001): survival 60928.7 s from initial epoch; 19 decisions; box violation; failure axes R; delta-v 23.102 m/s; return 68.80
- Episode 5925 (training steps 43346): survival 61980.7 s from initial epoch; 19 decisions; box violation; failure axes R; delta-v 23.218 m/s; return 69.22
- Episode 5950 (training steps 43650): survival 60928.7 s from initial epoch; 19 decisions; box violation; failure axes R; delta-v 23.325 m/s; return 68.72
- Episode 5975 (training steps 43976): survival 68292.9 s from initial epoch; 20 decisions; box violation; failure axes N; delta-v 23.474 m/s; return 78.04
- Episode 6000 (training steps 44327): survival 84825.1 s from initial epoch; 25 decisions; box violation; failure axes R; delta-v 29.926 m/s; return 124.21
- Episode 6025 (training steps 44839): survival 101704.7 s from initial epoch; 29 decisions; box violation; failure axes R; delta-v 34.588 m/s; return 163.58
- Episode 6050 (training steps 45338): survival 85890.0 s from initial epoch; 25 decisions; box violation; failure axes R; delta-v 29.734 m/s; return 124.79
- Episode 6075 (training steps 45738): survival 86599.4 s from initial epoch; 26 decisions; box violation; failure axes R; delta-v 30.289 m/s; return 132.52
- Episode 6100 (training steps 46081): survival 33832.0 s from initial epoch; 11 decisions; box violation; failure axes R; delta-v 13.113 m/s; return -6.14
- Episode 6125 (training steps 46352): survival 33831.9 s from initial epoch; 11 decisions; box violation; failure axes R; delta-v 12.842 m/s; return -6.64
- Episode 6150 (training steps 46674): survival 92232.5 s from initial epoch; 27 decisions; box violation; failure axes N; delta-v 32.848 m/s; return 143.26
- Episode 6175 (training steps 47044): survival 19368.6 s from initial epoch; 5 decisions; box violation; failure axes R; delta-v 4.964 m/s; return -62.51
- Episode 6200 (training steps 47166): survival 19368.6 s from initial epoch; 5 decisions; box violation; failure axes R; delta-v 4.964 m/s; return -62.51
- Episode 6225 (training steps 47350): survival 40151.9 s from initial epoch; 12 decisions; box violation; failure axes R; delta-v 13.736 m/s; return 3.13
- Episode 6250 (training steps 47581): survival 44357.4 s from initial epoch; 13 decisions; box violation; failure axes R; delta-v 13.992 m/s; return 14.09
- Episode 6275 (training steps 47825): survival 24627.4 s from initial epoch; 6 decisions; box violation; failure axes R; delta-v 6.381 m/s; return -53.51
- Episode 6300 (training steps 48109): survival 45406.5 s from initial epoch; 13 decisions; box violation; failure axes R; delta-v 14.249 m/s; return 14.06
- Episode 6325 (training steps 48269): survival 18315.9 s from initial epoch; 5 decisions; box violation; failure axes R; delta-v 4.512 m/s; return -61.71
- Episode 6350 (training steps 48431): survival 27113.6 s from initial epoch; 8 decisions; box violation; failure axes R; delta-v 8.007 m/s; return -34.08
- Episode 6375 (training steps 48642): survival 39088.9 s from initial epoch; 12 decisions; box violation; failure axes R; delta-v 13.073 m/s; return 3.76
- Episode 6400 (training steps 48895): survival 64085.4 s from initial epoch; 19 decisions; box violation; failure axes R; delta-v 24.081 m/s; return 70.38
- Episode 6425 (training steps 49231): survival 45408.7 s from initial epoch; 13 decisions; box violation; failure axes R; delta-v 15.008 m/s; return 13.44
- Episode 6450 (training steps 49533): survival 38043.9 s from initial epoch; 12 decisions; box violation; failure axes R; delta-v 12.548 m/s; return 2.57
- Episode 6475 (training steps 49773): survival 33831.9 s from initial epoch; 11 decisions; box violation; failure axes R; delta-v 12.842 m/s; return -6.64
- Episode 6500 (training steps 49991): survival 33831.9 s from initial epoch; 11 decisions; box violation; failure axes R; delta-v 12.842 m/s; return -6.64
- Episode 6525 (training steps 50219): survival 33831.9 s from initial epoch; 11 decisions; box violation; failure axes R; delta-v 12.842 m/s; return -6.64
- Episode 6550 (training steps 50464): survival 33831.9 s from initial epoch; 11 decisions; box violation; failure axes R; delta-v 12.842 m/s; return -6.64
- Episode 6575 (training steps 50696): survival 33831.9 s from initial epoch; 11 decisions; box violation; failure axes R; delta-v 12.842 m/s; return -6.64
- Episode 6600 (training steps 50908): survival 33831.9 s from initial epoch; 11 decisions; box violation; failure axes R; delta-v 12.842 m/s; return -6.64
- Episode 6625 (training steps 51120): survival 33831.9 s from initial epoch; 11 decisions; box violation; failure axes R; delta-v 12.842 m/s; return -6.64
- Episode 6650 (training steps 51414): survival 92232.3 s from initial epoch; 27 decisions; box violation; failure axes N; delta-v 32.835 m/s; return 143.24
- Episode 6675 (training steps 51710): survival 92230.9 s from initial epoch; 27 decisions; box violation; failure axes N; delta-v 32.819 m/s; return 142.69
- Episode 6700 (training steps 51954): survival 33831.9 s from initial epoch; 11 decisions; box violation; failure axes R; delta-v 12.842 m/s; return -6.64
- Episode 6725 (training steps 52243): survival 90125.6 s from initial epoch; 27 decisions; box violation; failure axes R; delta-v 32.922 m/s; return 142.48
- Episode 6750 (training steps 52676): survival 90125.0 s from initial epoch; 27 decisions; box violation; failure axes R; delta-v 32.642 m/s; return 142.30
- Episode 6775 (training steps 53008): survival 92230.9 s from initial epoch; 27 decisions; box violation; failure axes N; delta-v 32.819 m/s; return 142.69
- Episode 6800 (training steps 53451): survival 90125.1 s from initial epoch; 27 decisions; box violation; failure axes R; delta-v 32.659 m/s; return 142.30
- Episode 6825 (training steps 53877): survival 118272.8 s from initial epoch; 35 decisions; box violation; failure axes N; delta-v 41.121 m/s; return 221.07
- Episode 6850 (training steps 54266): survival 104859.0 s from initial epoch; 30 decisions; box violation; failure axes R; delta-v 34.653 m/s; return 171.54
- Episode 6875 (training steps 54629): survival 39091.5 s from initial epoch; 12 decisions; box violation; failure axes R; delta-v 15.012 m/s; return 4.42
- Episode 6900 (training steps 54874): survival 39091.1 s from initial epoch; 12 decisions; box violation; failure axes R; delta-v 14.923 m/s; return 5.00
- Episode 6925 (training steps 55197): survival 109065.3 s from initial epoch; 30 decisions; box violation; failure axes N; delta-v 34.682 m/s; return 173.49
- Episode 6950 (training steps 55592): survival 33831.9 s from initial epoch; 11 decisions; box violation; failure axes R; delta-v 12.842 m/s; return -6.64
- Episode 6975 (training steps 55829): survival 33831.9 s from initial epoch; 11 decisions; box violation; failure axes R; delta-v 12.842 m/s; return -6.64
- Episode 7000 (training steps 56055): survival 33831.9 s from initial epoch; 11 decisions; box violation; failure axes R; delta-v 12.842 m/s; return -6.64
- Episode 7025 (training steps 56314): survival 33831.9 s from initial epoch; 11 decisions; box violation; failure axes R; delta-v 12.842 m/s; return -6.64
- Episode 7050 (training steps 56553): survival 98547.0 s from initial epoch; 28 decisions; box violation; failure axes N; delta-v 33.778 m/s; return 153.72
- Episode 7075 (training steps 56959): survival 98547.0 s from initial epoch; 28 decisions; box violation; failure axes N; delta-v 33.778 m/s; return 153.72
- Episode 7100 (training steps 57401): survival 98548.1 s from initial epoch; 28 decisions; box violation; failure axes N; delta-v 33.867 m/s; return 153.47
- Episode 7125 (training steps 57848): survival 98547.0 s from initial epoch; 28 decisions; box violation; failure axes N; delta-v 33.778 m/s; return 153.72
- Episode 7150 (training steps 58254): survival 100651.3 s from initial epoch; 29 decisions; box violation; failure axes R; delta-v 33.819 m/s; return 163.33
- Episode 7175 (training steps 58584): survival 100651.4 s from initial epoch; 29 decisions; box violation; failure axes R; delta-v 33.869 m/s; return 163.11
- Episode 7200 (training steps 58959): survival 108012.7 s from initial epoch; 30 decisions; box violation; failure axes N; delta-v 34.991 m/s; return 172.76
- Episode 7225 (training steps 59458): survival 106960.3 s from initial epoch; 30 decisions; box violation; failure axes N; delta-v 35.271 m/s; return 172.96
- Episode 7250 (training steps 59810): survival 119323.7 s from initial epoch; 35 decisions; box violation; failure axes R; delta-v 42.040 m/s; return 221.71
- Episode 7275 (training steps 60269): survival 106960.3 s from initial epoch; 30 decisions; box violation; failure axes N; delta-v 35.271 m/s; return 172.96
- Episode 7300 (training steps 60726): survival 108012.7 s from initial epoch; 30 decisions; box violation; failure axes N; delta-v 34.991 m/s; return 172.76
- Episode 7325 (training steps 61192): survival 91176.1 s from initial epoch; 27 decisions; box violation; failure axes R; delta-v 31.789 m/s; return 145.34
- Episode 7350 (training steps 61646): survival 94331.4 s from initial epoch; 28 decisions; box violation; failure axes R; delta-v 32.310 m/s; return 152.35
- Episode 7375 (training steps 62041): survival 100649.7 s from initial epoch; 29 decisions; box violation; failure axes N; delta-v 35.225 m/s; return 163.64
- Episode 7400 (training steps 62460): survival 94332.1 s from initial epoch; 28 decisions; box violation; failure axes R; delta-v 33.130 m/s; return 153.13
- Episode 7425 (training steps 62934): survival 93282.5 s from initial epoch; 27 decisions; box violation; failure axes R; delta-v 31.275 m/s; return 145.45
- Episode 7450 (training steps 63320): survival 114749.4 s from initial epoch; 34 decisions; box violation; failure axes N; delta-v 40.314 m/s; return 212.58
- Episode 7475 (training steps 63796): survival 139698.6 s from initial epoch; 40 decisions; box violation; failure axes R; delta-v 47.579 m/s; return 266.18
- Episode 7500 (training steps 64291): survival 122485.1 s from initial epoch; 36 decisions; box violation; failure axes R; delta-v 42.762 m/s; return 230.79
- Episode 7525 (training steps 64676): survival 106960.7 s from initial epoch; 30 decisions; box violation; failure axes N; delta-v 37.814 m/s; return 170.78
- Episode 7550 (training steps 65131): survival 106960.7 s from initial epoch; 30 decisions; box violation; failure axes N; delta-v 37.814 m/s; return 170.78
- Episode 7575 (training steps 65520): survival 106960.7 s from initial epoch; 30 decisions; box violation; failure axes N; delta-v 37.814 m/s; return 170.78
- Episode 7600 (training steps 65958): survival 106961.0 s from initial epoch; 30 decisions; box violation; failure axes N; delta-v 37.798 m/s; return 170.92
- Episode 7625 (training steps 66475): survival 106961.0 s from initial epoch; 30 decisions; box violation; failure axes N; delta-v 37.798 m/s; return 170.92
- Episode 7650 (training steps 66927): survival 128793.0 s from initial epoch; 37 decisions; box violation; failure axes R; delta-v 44.008 m/s; return 239.78
- Episode 7675 (training steps 67323): survival 127740.7 s from initial epoch; 37 decisions; box violation; failure axes N; delta-v 44.024 m/s; return 239.18
- Episode 7700 (training steps 67769): survival 127740.7 s from initial epoch; 37 decisions; box violation; failure axes N; delta-v 44.024 m/s; return 239.18
- Episode 7725 (training steps 68154): survival 92229.1 s from initial epoch; 27 decisions; box violation; failure axes R; delta-v 32.465 m/s; return 144.58
- Episode 7750 (training steps 68640): survival 139698.6 s from initial epoch; 40 decisions; box violation; failure axes R; delta-v 47.579 m/s; return 266.18
- Episode 7775 (training steps 69158): survival 139698.6 s from initial epoch; 40 decisions; box violation; failure axes R; delta-v 47.579 m/s; return 266.18
- Episode 7800 (training steps 69612): survival 139698.6 s from initial epoch; 40 decisions; box violation; failure axes R; delta-v 47.579 m/s; return 266.18
- Episode 7825 (training steps 70108): survival 139698.6 s from initial epoch; 40 decisions; box violation; failure axes R; delta-v 47.579 m/s; return 266.18
- Episode 7850 (training steps 70479): survival 139698.6 s from initial epoch; 40 decisions; box violation; failure axes R; delta-v 47.579 m/s; return 266.18
- Episode 7875 (training steps 70967): survival 97490.7 s from initial epoch; 28 decisions; box violation; failure axes N; delta-v 33.613 m/s; return 154.56
- Episode 7900 (training steps 71426): survival 94334.1 s from initial epoch; 28 decisions; box violation; failure axes R; delta-v 32.243 m/s; return 153.28
- Episode 7925 (training steps 71898): survival 97490.7 s from initial epoch; 28 decisions; box violation; failure axes N; delta-v 33.613 m/s; return 154.56
- Episode 7950 (training steps 72348): survival 97490.7 s from initial epoch; 28 decisions; box violation; failure axes N; delta-v 33.613 m/s; return 154.56
- Episode 7975 (training steps 72603): survival 39094.2 s from initial epoch; 12 decisions; box violation; failure axes N; delta-v 14.745 m/s; return 4.80
- Episode 8000 (training steps 72850): survival 39092.2 s from initial epoch; 12 decisions; box violation; failure axes N; delta-v 14.721 m/s; return 4.58
- Episode 8025 (training steps 73075): survival 30660.3 s from initial epoch; 10 decisions; box violation; failure axes N; delta-v 11.102 m/s; return -16.54
- Episode 8050 (training steps 73319): survival 38037.8 s from initial epoch; 12 decisions; box violation; failure axes R; delta-v 13.187 m/s; return 3.00
- Episode 8075 (training steps 73576): survival 103801.5 s from initial epoch; 29 decisions; box violation; failure axes N; delta-v 33.707 m/s; return 163.69
- Episode 8100 (training steps 74024): survival 58100.4 s from initial epoch; 17 decisions; box violation; failure axes R; delta-v 17.301 m/s; return 53.56
- Episode 8125 (training steps 74335): survival 94338.1 s from initial epoch; 28 decisions; box violation; failure axes R; delta-v 32.175 m/s; return 153.30
- Episode 8150 (training steps 74646): survival 48565.1 s from initial epoch; 14 decisions; box violation; failure axes R; delta-v 14.954 m/s; return 23.89
- Episode 8175 (training steps 74897): survival 36985.5 s from initial epoch; 11 decisions; box violation; failure axes N; delta-v 13.790 m/s; return -5.47
- Episode 8200 (training steps 75177): survival 49617.6 s from initial epoch; 14 decisions; box violation; failure axes R; delta-v 15.042 m/s; return 23.75
- Episode 8225 (training steps 75427): survival 35933.8 s from initial epoch; 11 decisions; box violation; failure axes N; delta-v 11.022 m/s; return -5.26
- Episode 8250 (training steps 75656): survival 33830.8 s from initial epoch; 11 decisions; box violation; failure axes N; delta-v 12.728 m/s; return -7.48
- Episode 8275 (training steps 76002): survival 139698.7 s from initial epoch; 40 decisions; box violation; failure axes R; delta-v 47.850 m/s; return 266.67
- Episode 8300 (training steps 76396): survival 139698.7 s from initial epoch; 40 decisions; box violation; failure axes R; delta-v 47.850 m/s; return 266.67
- Episode 8325 (training steps 76934): survival 139698.6 s from initial epoch; 40 decisions; box violation; failure axes R; delta-v 47.579 m/s; return 266.18
- Episode 8350 (training steps 77522): survival 139698.6 s from initial epoch; 40 decisions; box violation; failure axes R; delta-v 47.579 m/s; return 266.18
- Episode 8375 (training steps 78009): survival 139698.6 s from initial epoch; 40 decisions; box violation; failure axes R; delta-v 47.579 m/s; return 266.18
- Episode 8400 (training steps 78498): survival 139698.6 s from initial epoch; 40 decisions; box violation; failure axes R; delta-v 47.579 m/s; return 266.18
- Episode 8425 (training steps 78976): survival 139698.6 s from initial epoch; 40 decisions; box violation; failure axes R; delta-v 47.579 m/s; return 266.18
- Episode 8450 (training steps 79503): survival 86954.4 s from initial epoch; 26 decisions; box violation; failure axes N; delta-v 30.642 m/s; return 133.26
- Episode 8475 (training steps 79919): survival 139698.6 s from initial epoch; 40 decisions; box violation; failure axes R; delta-v 47.579 m/s; return 266.18
- Episode 8500 (training steps 80435): survival 86954.4 s from initial epoch; 26 decisions; box violation; failure axes N; delta-v 30.642 m/s; return 133.26
- Episode 8525 (training steps 80894): survival 139698.6 s from initial epoch; 40 decisions; box violation; failure axes R; delta-v 47.579 m/s; return 266.18
- Episode 8550 (training steps 81408): survival 139698.6 s from initial epoch; 40 decisions; box violation; failure axes R; delta-v 47.579 m/s; return 266.18
- Episode 8575 (training steps 81944): survival 139698.6 s from initial epoch; 40 decisions; box violation; failure axes R; delta-v 47.579 m/s; return 266.18
- Episode 8600 (training steps 82426): survival 139698.6 s from initial epoch; 40 decisions; box violation; failure axes R; delta-v 47.579 m/s; return 266.18
- Episode 8625 (training steps 82898): survival 139698.6 s from initial epoch; 40 decisions; box violation; failure axes R; delta-v 47.579 m/s; return 266.18
- Episode 8650 (training steps 83294): survival 139698.6 s from initial epoch; 40 decisions; box violation; failure axes R; delta-v 47.579 m/s; return 266.18
- Episode 8675 (training steps 83677): survival 139698.6 s from initial epoch; 40 decisions; box violation; failure axes R; delta-v 47.579 m/s; return 266.18
- Episode 8700 (training steps 84184): survival 139698.6 s from initial epoch; 40 decisions; box violation; failure axes R; delta-v 47.579 m/s; return 266.18
- Episode 8725 (training steps 84666): survival 139698.6 s from initial epoch; 40 decisions; box violation; failure axes R; delta-v 47.579 m/s; return 266.18
- Episode 8750 (training steps 85202): survival 139698.6 s from initial epoch; 40 decisions; box violation; failure axes R; delta-v 47.579 m/s; return 266.18
- Episode 8775 (training steps 85652): survival 139698.6 s from initial epoch; 40 decisions; box violation; failure axes R; delta-v 47.579 m/s; return 266.18
- Episode 8800 (training steps 86087): survival 139698.6 s from initial epoch; 40 decisions; box violation; failure axes R; delta-v 47.579 m/s; return 266.18
- Episode 8825 (training steps 86587): survival 139698.6 s from initial epoch; 40 decisions; box violation; failure axes R; delta-v 47.579 m/s; return 266.18
- Episode 8850 (training steps 86968): survival 139698.6 s from initial epoch; 40 decisions; box violation; failure axes R; delta-v 47.579 m/s; return 266.18
- Episode 8875 (training steps 87446): survival 139698.6 s from initial epoch; 40 decisions; box violation; failure axes R; delta-v 47.579 m/s; return 266.18
- Episode 8900 (training steps 87944): survival 139698.6 s from initial epoch; 40 decisions; box violation; failure axes R; delta-v 47.579 m/s; return 266.18
- Episode 8925 (training steps 88381): survival 139698.6 s from initial epoch; 40 decisions; box violation; failure axes R; delta-v 47.579 m/s; return 266.18
- Episode 8950 (training steps 88851): survival 139698.6 s from initial epoch; 40 decisions; box violation; failure axes R; delta-v 47.579 m/s; return 266.18
- Episode 8975 (training steps 89294): survival 139698.6 s from initial epoch; 40 decisions; box violation; failure axes R; delta-v 47.579 m/s; return 266.18
- Episode 9000 (training steps 89875): survival 139698.6 s from initial epoch; 40 decisions; box violation; failure axes R; delta-v 47.579 m/s; return 266.18
- Episode 9025 (training steps 90179): survival 139698.6 s from initial epoch; 40 decisions; box violation; failure axes R; delta-v 47.579 m/s; return 266.18
- Episode 9050 (training steps 90607): survival 139698.6 s from initial epoch; 40 decisions; box violation; failure axes R; delta-v 47.579 m/s; return 266.18
- Episode 9075 (training steps 91041): survival 139698.6 s from initial epoch; 40 decisions; box violation; failure axes R; delta-v 47.579 m/s; return 266.18
- Episode 9100 (training steps 91467): survival 139698.6 s from initial epoch; 40 decisions; box violation; failure axes R; delta-v 47.579 m/s; return 266.18
- Episode 9125 (training steps 91930): survival 139698.6 s from initial epoch; 40 decisions; box violation; failure axes R; delta-v 47.579 m/s; return 266.18
- Episode 9150 (training steps 92427): survival 139698.6 s from initial epoch; 40 decisions; box violation; failure axes R; delta-v 47.579 m/s; return 266.18
- Episode 9175 (training steps 92977): survival 139698.6 s from initial epoch; 40 decisions; box violation; failure axes R; delta-v 46.757 m/s; return 266.81
- Episode 9200 (training steps 93520): survival 139698.6 s from initial epoch; 40 decisions; box violation; failure axes R; delta-v 47.579 m/s; return 266.18
- Episode 9225 (training steps 93976): survival 139698.6 s from initial epoch; 40 decisions; box violation; failure axes R; delta-v 47.579 m/s; return 266.18
- Episode 9250 (training steps 94468): survival 139698.6 s from initial epoch; 40 decisions; box violation; failure axes R; delta-v 47.579 m/s; return 266.18
- Episode 9275 (training steps 94887): survival 139698.6 s from initial epoch; 40 decisions; box violation; failure axes R; delta-v 47.579 m/s; return 266.18
- Episode 9300 (training steps 95409): survival 139698.6 s from initial epoch; 40 decisions; box violation; failure axes R; delta-v 47.579 m/s; return 266.18
- Episode 9325 (training steps 95801): survival 139698.6 s from initial epoch; 40 decisions; box violation; failure axes R; delta-v 47.579 m/s; return 266.18
- Episode 9350 (training steps 96354): survival 139698.6 s from initial epoch; 40 decisions; box violation; failure axes R; delta-v 47.579 m/s; return 266.18
- Episode 9375 (training steps 96909): survival 139698.6 s from initial epoch; 40 decisions; box violation; failure axes R; delta-v 47.579 m/s; return 266.18
- Episode 9400 (training steps 97303): survival 139698.6 s from initial epoch; 40 decisions; box violation; failure axes R; delta-v 47.579 m/s; return 266.18
- Episode 9425 (training steps 97733): survival 139698.6 s from initial epoch; 40 decisions; box violation; failure axes R; delta-v 47.579 m/s; return 266.18
- Episode 9450 (training steps 98289): survival 139698.6 s from initial epoch; 40 decisions; box violation; failure axes R; delta-v 47.579 m/s; return 266.18
- Episode 9475 (training steps 98828): survival 139698.6 s from initial epoch; 40 decisions; box violation; failure axes R; delta-v 47.579 m/s; return 266.18
- Episode 9500 (training steps 99327): survival 139698.6 s from initial epoch; 40 decisions; box violation; failure axes R; delta-v 47.579 m/s; return 266.18
- Episode 9525 (training steps 99821): survival 139698.6 s from initial epoch; 40 decisions; box violation; failure axes R; delta-v 47.404 m/s; return 266.35
- Episode 9550 (training steps 100329): survival 139698.6 s from initial epoch; 40 decisions; box violation; failure axes R; delta-v 47.579 m/s; return 266.18
- Episode 9575 (training steps 100776): survival 139698.6 s from initial epoch; 40 decisions; box violation; failure axes R; delta-v 47.404 m/s; return 266.35
- Episode 9600 (training steps 101301): survival 139698.6 s from initial epoch; 40 decisions; box violation; failure axes R; delta-v 47.579 m/s; return 266.18
- Episode 9625 (training steps 101705): survival 139698.6 s from initial epoch; 40 decisions; box violation; failure axes R; delta-v 47.579 m/s; return 266.18
- Episode 9650 (training steps 102133): survival 139698.6 s from initial epoch; 40 decisions; box violation; failure axes R; delta-v 47.579 m/s; return 266.18
- Episode 9675 (training steps 102573): survival 139698.6 s from initial epoch; 40 decisions; box violation; failure axes R; delta-v 47.404 m/s; return 266.35
- Episode 9700 (training steps 103036): survival 139698.6 s from initial epoch; 40 decisions; box violation; failure axes R; delta-v 47.404 m/s; return 266.35
- Episode 9725 (training steps 103440): survival 125637.9 s from initial epoch; 36 decisions; box violation; failure axes N; delta-v 43.320 m/s; return 231.28
- Episode 9750 (training steps 103922): survival 139698.6 s from initial epoch; 40 decisions; box violation; failure axes R; delta-v 47.579 m/s; return 266.18
- Episode 9775 (training steps 104388): survival 139698.6 s from initial epoch; 40 decisions; box violation; failure axes R; delta-v 47.579 m/s; return 266.18
- Episode 9800 (training steps 104865): survival 154834.5 s from initial epoch; 44 decisions; box violation; failure axes N; delta-v 51.333 m/s; return 310.52
- Episode 9825 (training steps 105442): survival 238224.2 s from initial epoch; 68 decisions; box violation; failure axes N; delta-v 80.562 m/s; return 540.50
- Episode 9850 (training steps 106010): survival 139698.6 s from initial epoch; 40 decisions; box violation; failure axes R; delta-v 47.579 m/s; return 266.18
- Episode 9875 (training steps 106509): survival 139698.6 s from initial epoch; 40 decisions; box violation; failure axes R; delta-v 47.579 m/s; return 266.18
- Episode 9900 (training steps 107001): survival 139698.6 s from initial epoch; 40 decisions; box violation; failure axes R; delta-v 47.579 m/s; return 266.18
- Episode 9925 (training steps 107370): survival 139698.6 s from initial epoch; 40 decisions; box violation; failure axes R; delta-v 47.579 m/s; return 266.18
- Episode 9950 (training steps 107846): survival 118271.1 s from initial epoch; 35 decisions; box violation; failure axes N; delta-v 41.381 m/s; return 218.70
- Episode 9975 (training steps 108327): survival 149573.7 s from initial epoch; 43 decisions; box violation; failure axes N; delta-v 51.731 m/s; return 297.61
- Episode 10000 (training steps 108846): survival 118271.1 s from initial epoch; 35 decisions; box violation; failure axes N; delta-v 41.381 m/s; return 218.70

**Notes**

- Add notes here.

--------------------------------------------------------------------------------
