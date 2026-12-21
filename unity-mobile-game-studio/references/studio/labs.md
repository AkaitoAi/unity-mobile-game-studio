# Vertical slice labs

Use these as playable reference designs, adapting scope to the user. First set a measurable question, then build the smallest route that could falsify the idea. Change one independent variable per comparison. Keep subjective reviews separate from actual tests.

## Open world delivery and pursuit

**Question.** Can a first-time player approach a car, drive to a pickup, choose a route and park without a full-screen instruction? Block out a quiet start, a recognizable shop, a fork with a long visible road and a short narrow route, one dense junction and a service entrance with one blocked door. Keep a bypass to isolate traffic load. Hand-place a landmark visible at the fork. Mark the bay with shape as well as color. Maintain a simple low-end variant with equivalent collision and traffic decisions.

**Authority trace.** Player interaction selects by availability, distance, facing, occlusion and hysteresis. Capture the seat reservation once. Animation prepares alignment. Commit only when the controller is ready. Transfer input, camera target, HUD and audio once. A second trigger while entering has no effect. If interrupted before commit release reservation and restore on-foot control. Once seated, blocked exit preserves driving. On successful exit clear held throttle before reopening movement. Validate standing volume against the configured collider and ground. Assert exactly one active controller in every stable state.

**World facts.** Give pickup, bay, route and run stable IDs independent of streamed actors. Persist picked-up state once. Require actual vehicle occupancy, acceptable orientation, sustained safe speed and selected bay before delivery. A visible ring can represent dwell progress. Leaving early resets the dwell only. Recover a lost vehicle through its approved checkpoint without duplicating payload. Drive across a cell boundary during pursuit and unload the shop. Check that the run still resolves and a second completion trigger cannot grant again.

**Pursuit branch.** Let a witness provide evidence. Mark last known position when sight breaks, search reachable roads and allow escape. Use distinct siren, minimap shape and optional haptic cue. A roadblock needs a visible escape option. Compare time to evade on both routes. A shortcut dominated by unavoidable collisions needs a sightline or width change before increasing player steering assistance.

**Benchmark.** Repeat the start with the same weather, traffic seed, speed profile, camera and target quality. Collect standing menu, quiet road, junction, pursuit and return windows separately. Observe GPU cost facing shop glass, CPU cost at intersections, memory before and after unload. Check low and high frame targets. Capture touch release, blocked door, camera recovery, pedestrian avoidance, checkpoint restore and returning session.

## Driving and racing tuning track

Mark the origin, wheelbase, entry speed and braking line in world units. Establish units against a known model before assuming a meter. For a clean run track time, forward velocity, lateral velocity, yaw rate, normalized steer, engine RPM, gear, wheel contact, slip, suspension travel and collision flags. Use installed telemetry or bounded development samples, never per-step Console logging. Keep assists, load, surface and tires fixed.

| Station | Measure | If the car fails |
|---|---|---|
| Garage and tight U-turn | minimum repeatable turn radius and camera obstruction | compare wheel angle with requested steer at parking speed |
| Flat straight | elapsed time between two speeds, traction loss and gear interruptions | inspect wheel contact, drive layout and throttle curve before torque |
| Braking box | distance from input edge to standstill and lane drift | separate input latency from brake torque, tire grip and body pitch |
| Alternating cones | overshoot, recovery time and opposite-lock lag | remove compounded smoothing before reducing steering authority |
| Constant radius arc | lateral drift, roll and inside-wheel lift | inspect center of mass, track width and suspension before extra downforce |
| Curb, ramp, landing | bottoming, bounce count and wheel clipping | inspect travel and damping, retest with original collider |
| Surface seam | traction, continuous audio and particles | verify actual contacted surface and hysteresis before VFX edits |

A braking estimate for constant deceleration is reaction distance plus braking distance. At 20 m/s, 0.1 s input delay and 5 m/s² average braking, expect roughly 2 + 40 = 42 m. This is a sanity check, not an RCC target. Compare observed speed samples before drawing a conclusion. For races validate ordered gates, reverse crossing, missed gates, respawn behind the last valid gate and two cars crossing in one physics step. Never award a win solely from a visual finish effect.

## Third-person action and shooting

Build a test lane with one close obstruction, two staggered targets and a moving friendly crossing the reticle. Record camera ray, intended target and muzzle clearance. A camera can see around cover while the muzzle remains obstructed. Respect configured collision layers, charge ammo once and resolve the true contact before publishing impact feedback. Test child hitboxes, overlapping colliders, target death mid-burst, interrupted reload and repeated equip. Define whether each projectile, pellet or swing can hit the same receiver more than once.

Use a deliberate tell, active interval and recovery. Preserve readable threat direction when sound is muted. Tune acquisition using target validity before distance. Compare time to aim and accidental switches across touch sensitivity presets. Strong correction should not drag across a friendly or behind cover. Test shoulder swap, camera collision, recoil return, low FPS input buffering, touch cancellation and pause with fire held. Inspect particle spill and voice count during maximum overlap. Show immediate visual reaction without hiding the next incoming tell.

## Simulation and tycoon

For a depot, model queue length, service time, resource capacity and output ownership separately from animation. At one arrival every 6 s and one 8 s service station the queue grows by roughly 2.5 jobs/minute under continuous demand. A second station changes potential throughput only when workers and exits are available. Measure idle time, blocked output and resource starvation separately. Preview construction occupancy, validate again at commit and persist stable IDs. Test max capacity, unavailable worker, obstructed exit, cancelled drag and resume during production. A long absence must respect the intended offline limit and avoid duplicate claims. Expose progress through readable worker motion, capacity changes and restrained sound rather than constant popups.

## 2D puzzle and platformer

For grid puzzles let the board own cells and the view animate committed changes. Use one resolver for input → legal move → resolve → settle → next input. Save the deterministic seed and action sequence. Test illegal move, cascade exhaustion, no moves, repeated taps while settling, interruption and undo. Animation speed cannot change the board. Provide shape or icon clues independent of color. Check atlas edges, moving camera and alpha cost on a small screen.

For platformers keep intent buffering separate from contact evidence. Consume jump once per accepted press. Distinguish rising through a one-way platform from descending onto it. Test departure at tile seams, reversal against a wall and jump just before landing. Match animation pivots across frames. Keep parallax visual-only. Compare actual jump distance at two FPS caps before altering gravity.

## Review rubric

Grade each applicable area out of ten only when there is evidence. Use 1 for a blocked action, 5 for usable with visible friction, 8 for a clean representative pass and 10 only for repeatable passes across the agreed matrix. Log a specific frame, clip timestamp, playtest observation or trace beside each score. Cover composition, hierarchy, color, material response, animation, input, comfort, sound, pacing, replay and frame stability. Mark missing evidence unassessed. Averages must never hide a blocked action.
