# Satellite DQN research summary

Research paused on December 10, 2026. This note records the design, tests, and
current state of the satellite-control work. Detailed settings and evaluation
records for individual runs are in [dqn_run_log.md](dqn_run_log.md).

## Original goal

The goal is to train a deep Q-network (DQN) to keep a perturbed satellite near a
desired Earth orbit while limiting maneuver delta-v. The desired orbit is the
same fixed loop in space; the satellite's timing or phase along that loop is
not itself a box violation.

The initial idea was to compare a satellite subject to perturbations with a
perfectly controlled reference. The control policy would act at orbital events
and use position and velocity error, box size, coast time, and event type as
inputs. Early investigation found that the two-run wrapper
`scripts/tests/run_sats_w_diff_forces.py` did not execute as intended and did
not generate synchronized errors. It was not the basis for the current DQN.

## Environment and DQN structure

The project uses a custom satellite environment rather than Gymnasium's
CartPole environment. It follows the familiar Lab 3 `reset()` and `step()`
interface, but it is not a Gymnasium `Env` subclass and does not require
Gymnasium to run the satellite simulation.

- `src/DQN/satellite_environment.py` holds the episode state. `reset()` builds
  the initial orbit, applies an optional starting disturbance, and coasts to
  the first decision. `step(action)` applies an RTN delta-v, propagates to the
  next decision, checks the box, and returns an observation, reward,
  `terminated`, `truncated`, and diagnostic `info`.
- `src/DQN/orbit_control.py` detects and refines event crossings, predicts the
  next orbital event, and applies impulses in RTN coordinates.
- `src/DQN/orbit_bounding.py` finds the closest point on the original ideal
  Keplerian orbit and calculates path-relative errors.
- `src/propagator.py` calls SatKit. `RunConfig.dt` sets returned sample spacing;
  SatKit chooses its own adaptive integration steps.
- `src/DQN/dqn_control.py` contains the PyTorch Q-network, replay buffer,
  epsilon-greedy selection, masked DQN target, optimizer, training loop,
  greedy evaluation, and full training checkpoints.
- `scripts/train_satellite_dqn.py` holds the run, force, action, and training
  settings. The separate simulation scripts remain available for standalone
  propagation and plotting.

A training transition runs from one decision to the next. The replay buffer
stores the state, chosen action, reward, next state, and true-termination flag.
The network target derives allowed actions from the event index in the next
observation. A time-limit truncation ends the rollout but does not mask the
bootstrap target.

## Reference orbit, observations, and box

Originally, intermediate box checks compared the actual satellite with an
unperturbed reference satellite at the same time. This penalized orbital timing
or phase differences even when the satellite was near the desired path. The
checks were changed to find the closest point on the fixed initial ideal orbit,
then measure error in RTN axes at that point. Event observations and their
position-error reward were subsequently changed to use the same closest-path
reference.

The observation has 11 values:

1. Three position-error components in RTN, divided by the box half-widths.
2. Three inertial velocity-difference components expressed in the ideal RTN
   axes. The current scales are `[3, 1, 4]` m/s.
3. Three box half-widths, scaled by 4,000 m.
4. No-action time to the next decision, scaled by 12,000 s.
5. Event/decision index: ascending node, descending node, apogee, perigee, or
   coast midpoint.

The velocity difference is an inertial velocity difference expressed in RTN;
it is not the time derivative of position error in the rotating RTN frame. At
the closest point on a smooth orbit, along-track position error is generally
near zero even though along-track velocity error can matter. The observation
key `time_to_next_event_s` now means time to the next **decision**, which can
be a coast midpoint.

The original orbit is also used for the box center during disturbed runs. An
optional initial RTN delta-v can be applied at reset without changing that
reference; it is a starting disturbance, not agent fuel expenditure.

The current environment checks four interior samples and the next decision
point per step. This does not guarantee continuous containment between samples.
Reset coasts to the first decision without checking the intervening path or
rejecting a first decision that is already outside the box. The search tests
below used denser checks on selected candidates, but still only sampled the
trajectory. Standalone event logs retain separate fixed-event-center GCRF
fields; the DQN RTN observations use the closest-path reference.

## Initial actions and the first-event bottleneck

The initial proposal restricted cross-track (N) maneuvers to ascending and
descending nodes and along-track (T) maneuvers to apogee and perigee. The first
discrete action set included coast, N burns of `±1, ±2, ±4 m/s`, and T burns
of `±0.05, ±0.10, ±0.25 m/s`. Invalid event/action combinations were masked.

Under the full force model and a 4 km box, many episodes failed at the first
or second decision. Tests isolated Earth gravity degree 2 as a major change from
degree 0 or 1 in the tested setup. The actual satellite experiences the
nonspherical gravity model while the target remains a fixed two-body ellipse;
maintaining that fixed loop therefore requires active corrections.

The initial true anomaly was moved from `0°` to `359°` so the first detected
event is perigee, about 31 seconds after the start in the tested case. An
optional initial disturbance of `(0, 0, 1) m/s` in RTN helped offset cross-track
drift in that particular trajectory. That is a useful test case, not evidence
that a larger disturbance is generally beneficial.

A degree-2 test with other perturbations disabled showed that the second-action
test's fixed first coast missed some useful pairs: `−0.25 m/s` along-track at
perigee followed by coast at the descending node reached apogee inside the
sampled box. Later finer-burn searches found paths that reached apogee, but none
of the tested along-track-only apogee burns from four selected states survived
the next transition. A broader targeted grid also found no survivors through
that transition. These searches were bounded and do not prove impossibility.

## Access to both directions and midpoint decisions

Allowing combined T/N burns at apogee produced candidates that reached the next
node. In a targeted degree-2 test with the other forces enabled, 560 apogee
combinations passed the usual sampled checks; ten selected candidates also
passed a denser 200-interior-sample-per-segment recheck through that node.

A subsequent bounded search allowed both T and N at every event. One selected
trajectory stayed inside the sampled 4 km box for about 39.1 hours and 20
decisions, with roughly 23.1 m/s commanded delta-v after initialization. Its
denser recheck left only about 126 m of margin. This was a trajectory search,
not a trained policy or a guarantee of continuous containment.

The event-direction mask was then temporarily disabled. The current action
list is a 9-by-9 grid, or 81 combined T/N choices, with coast at index 0:

- T: `[-1, -0.5, -0.3, -0.25, 0, 0.25, 0.3, 0.5, 1]` m/s.
- N: `[-2, -1, -0.8, -0.5, 0, 0.5, 0.8, 1, 2]` m/s.

`USE_EVENT_ACTION_MASK = False` allows both components at the four orbital
events. The former direction restrictions can be re-enabled in `actions.py`.
The reduced 81-action network is not compatible with older 13- or 195-output
weight files.

Earlier searches of the trained four-event policy found a ninth-transition
bottleneck. Across 1,701 ninth-transition failures in a bounded initial-state
search, 1,657 first sampled violations were N-only, 34 were R and N, and 10
were R-only. A trial extra T/N burn 10% of the way from perigee toward the next
node produced a path that passed a denser recheck through that node. Searches
at 10%, 30%, and 45% on that particular coast all produced trajectories that
reached later events; none of these tests was an exhaustive optimization.

A bounded trajectory search with a recurring opportunity 45% after each
perigee reached about **4.28 days** at dense sampled checks, with approximately
77 m/s commanded delta-v including the fixed prefix. A separate search with
an extra opportunity 45% after each of the four events reached about **5.05
days** at 100 interior samples per segment. Its selected path used about
93.1 m/s commanded delta-v, excluding the initial disturbance, and had about
202 m minimum sampled axis margin. These searches used limited retained beams,
a particular fixed starting case, and fixed early actions; they are not DQN
results or a controlled proof that one schedule is best.

The current DQN environment uses one midpoint decision **50% of the predicted
post-maneuver coast time** after each orbital event. A midpoint action then
leads to the next orbital event, rather than repeatedly splitting the remaining
coast. This gives approximately eight opportunities per orbit. It is halfway
in predicted time, not necessarily halfway in true anomaly. The standalone
simulation scripts still use their original event-only schedule.

## Training, reward, and results

The current launcher settings use the `359°` initial anomaly, a 4 km box, a
five-day episode horizon, an initial `(0, 0, 1) m/s` RTN disturbance, gravity
degree/order 2, and the other currently enabled force switches. Training uses
81 discrete actions, Adam, a replay buffer, a target network, and periodic
greedy evaluations. Every evaluation currently uses the same deterministic
initial orbit and disturbance; reset accepts a seed but does not yet randomize
the orbit.

The current step reward is implemented as:

```text
− sum((RTN position error / box half-width)²)
− 0.01 × magnitude of the commanded delta-v in m/s
+ 10 for a non-failure step, or −100 for a box violation
+ 250 if the episode reaches its time-limit truncation
```

The maneuver penalty is effectively `0.01`, because the code multiplies by
`0.1` twice; an older comment describes `0.1`. Reward is per decision and
gamma is applied per decision, so adding midpoints changes the return and
discounting. Returns from the four-event and midpoint schedules are not directly
comparable. The completion bonus is currently given on time-limit truncation
while the DQN target bootstraps through truncation; the intended finite-horizon
semantics should be reviewed before treating the reward as final.

A 10,000-episode four-event reduced-grid run reached a greedy evaluation of
roughly nine decisions and about 16 hours late in training. A trajectory search
found longer paths than that policy, so the greedy-policy plateau did not prove
the action set could do no better.

The latest recorded midpoint run, `added_midpoint_maneuvers`, trained for
10,000 episodes with seed 42. In its periodic greedy evaluations:

- Many late evaluations reached **40 decisions and about 139,699 s**
  (approximately 1.62 days), then failed on radial error, with about 47.6 m/s
  commanded delta-v.
- The best logged late evaluation reached **68 decisions and 238,224 s**
  (about 2.76 days), then failed on the cross-track axis, with **80.562 m/s**
  commanded delta-v and a return of 540.50. This was one evaluation during
  training, not a demonstrated five-day policy.
- The final evaluation reached **35 decisions and 118,271 s** (about 1.37 days)
  before a cross-track violation. The saved final model is therefore not
  necessarily the policy from the best evaluation; best-evaluation model saving
  is not currently implemented.

The run recorded the final weights at
`results/models/satellite_dqn/dqn_added_midpoint_maneuvers_seed_42_20261210T115726_798145Z.pt`
and its full checkpoint at
`results/models/satellite_dqn/checkpoint_added_midpoint_maneuvers_seed_42_20261210T115726_798145Z.pt`.
The training plot is
`results/images/satellite_dqn/added_midpoint_maneuvers_seed_42_20261210T115726_798145Z.png`.
These paths are relative to `Final/`. Older runs sometimes reused filenames and
may have overwritten their model weights.

The checkpoint contains the online and target networks, optimizer, replay,
counters, histories, and random states. It saves at episode boundaries and can
resume only with matching configuration and code fingerprints. Earlier
weights-only files cannot provide an exact resume. Only trusted checkpoints
should be loaded. The launcher saves a final weights file and checkpoint, not a
separate best-evaluation snapshot.

## Next steps when research resumes

1. Select a policy and **evaluate it without exploration** across a few seeds
   and starting positions. Seed alone does not currently vary the environment:
   define and record the starting-position/orbit variations explicitly. Keep
   the ideal-reference choice clear for each case and compare against coasting.
2. Record survival time, event and decision count, failure axis and time,
   maximum path error, total commanded delta-v, and the chosen actions. Recheck
   promising trajectories with denser box samples.
3. Investigate why the policy repeatedly fails around the **40th decision**:
   inspect the preceding states, velocities, decisions, and axis margins, and
   test alternative actions before the failure. Distinguish a policy-learning
   problem from an action-grid, decision-timing, or fixed-path feasibility
   limitation.
4. Consider saving a separate best-greedy-evaluation model/checkpoint so a
   promising intermediate policy is not lost when later training regresses.
   Review reward/termination semantics and delta-v scaling before further tuning.
5. Once the baseline is repeatable, compare decision schedules and force
   settings systematically, then investigate whether 2 km or 1 km boxes require
   more opportunities or different maneuver choices.
