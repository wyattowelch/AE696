# Space debris simulation

An Earth-orbit simulation scaffold using SatKit. It supports a single-orbit
diagnostic run and a configurable multi-satellite run with per-satellite CSV
output and optional plots.

## Quick start

Use Python 3.10 or newer. From the repository root, create an environment and
install the dependencies:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

Run the single-satellite diagnostic:

```bash
PYTHONPATH=.:src python src/main.py
```

Run the multi-satellite template:

```bash
PYTHONPATH=.:src python scripts/simulation_template.py
```

Run satellite DQN training (edit the settings in the script as needed):

```bash
PYTHONPATH=.:src python scripts/train_satellite_dqn.py --seed 42 --episodes 200
```

The training script saves the network weights and a training plot under
`results/`, and appends run settings and periodic greedy evaluation results to
`docs/dqn_run_log.md`. Change the force settings in the script as needed.
With `COAST_MIDPOINT_ENABLED = True`, the DQN environment adds one decision
halfway through each predicted post-maneuver coast to the next orbital event.
The standalone event simulation scripts do not use these midpoint decisions.

To train independent policies for seeds 7, 42, 67, 123, and 2026, run:

```bash
PYTHONPATH=.:src python scripts/train_satellite_dqn_seeds.py --jobs 2 --require-cuda
```

`--jobs` sets the number of concurrent processes (default 1). Each is an
independent CPU process, scheduled across available cores. Math-library thread
counts default to one per worker and can be changed with
`--threads-per-worker`. Each uses the
single-run trainer's settings and automatically uses CUDA when PyTorch can
access it; `--require-cuda` prevents a silent CPU fallback. Concurrent runs
can share a GPU, but may compete for GPU memory and
CPU resources; compare runtimes before increasing the number of jobs. For a
short check, add `--episodes 1`. Each seed's console and detailed run log, plus
a batch summary, are saved under `results/multi_seed_tests/`. Each seed's
model, checkpoint, and plot are stored in its own batch subfolder. The run log
lists the separately named model, checkpoint, plot, and greedy evaluations.
These runs compare training seeds on the same initial case; they do not by
themselves prove convergence or generalization to other orbits. The saved final
weights and checkpoints can be selected for later evaluation, although the
trainer does not currently save a separate best-evaluation policy.

Training also saves a full checkpoint every 100 episodes and at the end. To
continue a saved run for 1,000 additional episodes:

```bash
PYTHONPATH=.:src python scripts/train_satellite_dqn.py --seed 42 --episodes 1000 --resume results/models/satellite_dqn/checkpoint_NAME.pt
```

Use the checkpoint path printed by the original run. Keep the training and
simulation settings and code unchanged when resuming. Only load checkpoints
from a trusted source; full checkpoints contain Python objects. Older files
containing only network weights cannot resume the optimizer or replay buffer.

The template currently propagates three configured satellites for 100 days.
For a shorter first run, edit `RUN_DURATION_S` near the top of
`scripts/simulation_template.py`. Edit `SATELLITES` there to change orbital and
spacecraft inputs, and set `force_complexity` to choose the force configuration:

- `0`: Earth gravity only; disables the configured external forces.
- `1`: enables the configured third-body, drag, SRP, solid-tide, and
  relativistic effects.
- `2`: uses the force selections written in the custom branch of the template.

The template writes one CSV per satellite to
`results/timesteps/simulation_template/`. Enabled plots are saved to
`results/images/simulation_template/`. Edit `SCRIPT_NAME` if you copy the
template for another run; it determines both output folders.

SatKit may need to retrieve ephemeris, Earth-orientation, or space-weather data
on the first run. If its default data directory is not writable, set
`SATKIT_DATA` to a writable directory before running the simulation.

## Simulation model

The model is Earth-only. Earth constants are available from the immutable
`EARTH` object in `src/scenario.py`, including `EARTH.mu`, `EARTH.radius`,
`EARTH.mass`, and `EARTH.J2`. Orbit and Cartesian state units are meters,
meters/second, and seconds; the input orbit angles are in degrees. States use
the GCRF frame. `RunConfig.dt` controls the requested output cadence, while
SatKit chooses internal integration steps. The default single-run duration is
one orbit.

Earth gravity uses SatKit's EGM2008 spherical-harmonic model through degree and
order 8. Force switches are defined by `ForceConfig` in `src/scenario.py` and
mapped to SatKit settings in `src/propagator.py`. Drag and solar radiation
pressure use each satellite's mass, area, and coefficients. The template's
force-complexity setting is applied to every satellite run.

## Project layout

- `src/scenario.py`: orbit, spacecraft, force, and run configuration plus
  validation.
- `src/state.py`: conversion from Earth-centered orbital elements to GCRF
  position and velocity.
- `src/propagator.py`: SatKit propagation and sampled state/element results.
- `src/DQN/orbit_control.py`: orbital event detection and maneuver control.
- `src/DQN/orbit_bounding.py`: ideal event states and RTN error calculations.
- `src/DQN/dqn_control.py`: DQN policy interface.
- `src/DQN/satellite_environment.py`: satellite environment work in progress.
- `src/main.py`: single-satellite diagnostic entry point.
- `scripts/simulation_template.py`: multi-satellite run configuration,
  propagation, CSV writing, and plot switches.
- `results/plots.py`: plots generated from the per-satellite CSV files.

Generated CSV and PNG files are ignored by Git.

