# Controller and world integration lab

## Trace actual plugin ownership

Inventory package/asset version, demo wiring and configured scene instance, including nested overrides. Record every semantic action's hardware producer, rig, action identifier, dead zone, event/poll consumer, state gate, update phase and final writer. Treat vendor component names as version-specific and inspect installed API before scripting. Change Inspector settings or existing game-side integration. Report global layer side effects before applying. Never patch around a miswired prefab.

| Boundary | Evidence to inspect first | Isolated experiment and acceptance |
|---|---|---|
| ControlFreak → Invector | active rig, action axis spelling and sign, digital edge mode, UI masks, camera-relative movement source | compare editor keyboard and touch drag, then release during pause. Exactly one move impulse, diagonal speed bounded, movement stops, no camera drift |
| Invector → camera | enabled main Camera, tag, input source, pivot and active target, look lock, cutscene priority and follow timing | orbit before and after a seat transfer. Same camera dependency remains valid. A seated orbit cannot rotate the pedestrian |
| ControlFreak → RCC | steering sign, analog neutral, brake/reverse semantics, accelerator scale, assist filters and old rig listeners | record demand and received throttle on the same tick. At rest brake cannot engage unexpected reverse. A second finger lifts without stealing steer |
| Invector ↔ RCC | character collider, motor and animation authority, attach point, input map and interaction availability | trigger entry twice while holding forward. Only one reservation, no instant acceleration. Try blocked exit, successful exit and destroyed vehicle |
| RCC ↔ Gley | player target reference after swaps, supported traffic vehicle integration, detection layers, colliders and road registration | approach a queue with two car lengths and then one at controlled speed. Inspect target, brake request and actual deceleration. Agent ownership must never compete with human control |
| Gley ↔ pedestrians | path direction, crossing occupancy, stop lines, signal phase, clearance, spawn visibility and density | stall the lead car at a crossing, observe who holds right of way, remove obstruction. Queue resumes without recycling visible actors |
| Pause ↔ every input route | context stack, held inputs, audio state, timeScale writers, active overlays | manual pause, focus loss, focus regain and dismiss in both orders. No gameplay action or sound until all holds end |

## Input transitions

Keep an explicit table for every complex feature. Use direct ownership for a simple interaction, an FSM when transitions have interruption rules and independent layers only where combinations are legal. Use the current input framework. In one-shot actions record accepted press identity and expiry. For held actions sample current analog demand. Never accumulate a backlog of render samples in a physics tick.

| Context | Permitted input | Exit rule |
|---|---|---|
| Menu, UI overlay, dialogue | focused navigation, settings, back or advance | consume the dismissing pointer until release |
| On foot, interaction | move, look, contextual action | validate eligible target at commit, clear stale prompts |
| Driving | steer, throttle, brake, orbit and conditional exit | neutralize controls before relinquishing seat |
| Combat, aiming | move, look, weapon verbs permitted by current phase | invalidate buffered attack on death or context change |
| Tutorial | explicitly enabled subset of current context | remove temporary restriction without overriding pause |
| Loading, cutscene, death | supported skip, retry or navigation only | release exactly the owned lock on all outcomes |
| Pause | pause UI and comfort controls | resume only on last holder release |

Normalize gestures to usable screen dimensions. Reserve pointer on touch-down. Resolve tap, hold and swipe using duration and travel thresholds in consistent units. Cancel on lost pointer instead of synthesizing a tap. Distinguish a camera swipe starting on a gameplay surface from a UI drag ending there. Recalculate safe bounds on resolution change. Tune hold alternatives, inverted axes and gyro calibration with real users. An unsupported device needs an accessible fallback.

## Telemetry experiment

Use a separate test scene or isolated copy. Build the stations in [the driving lab](labs.md). Prefer existing in-editor telemetry. Where a gap warrants it, add a development-only recorder using preallocated samples and export after each run. Sample input edges, controller acceptance and visible response on their own clocks with frame and fixed-step IDs. Mark dropped samples and the timing source.

Record setup ID, surface, load, speed, wheel travel, requested/applied steering, motor and brake demand, gear, RPM, grounded wheels, lateral slip, body roll, collision flags, camera pose and input context. Record no private user data. Derive braking distance along the actual path from brake acceptance to sustained rest. Derive turning diameter from repeatable stabilized circles in both directions. Plot requested versus received steering before adding damping. Compare arcade, balanced, simulation, beginner and advanced variants one independent change at a time. Keep the approved base and rollback values.

Repeat a fixed script at low, normal and high supported frame rates with unchanged physics timestep. Capture elapsed distance, number of jump/fire requests versus commits, time between actions and overshoot on left-to-right steering. Large divergence suggests timing ownership, input edge loss, double integration or missed animation windows. Confirm the diagnosis by correlating samples and re-running the same route. Never infer touch latency from actual FPS alone.

## Combat and AI probes

Instrument accepted attack ID, phase, remaining ammo, selected receiver, active target position, visibility, target score, path status and current behavior in existing debug tools. Use selected-only Gizmos for cone, muzzle path, interaction reach, camera sweep and spawn volume. Use an authored attack timeline with explicit hit start/end and recovery exit seconds. At 30 FPS a short active window may fall between samples. Check swept elapsed interval overlap and ensure exactly one allowed receiver registration, including at animation wrap. For pellet spread differentiate pellet identity from fire request identity. Reset projectile history on reuse.

Behavior tree example: prioritize invalid/dead → damage response → visible attack with available reservation → pursue last evidence → investigate → patrol. Re-evaluate higher priority interrupts and release any reserved cover or attack token on abort. Utility alternative: normalize distance-to-effective-range, visibility and current danger. Gate illegal actions before scoring. For a scoring test use attack = 0.6 × range fitness + 0.4 × visibility, retreat = 0.7 × danger + 0.3 × escape quality. At range fitness .5, visibility 1, danger .8 and escape quality .7 the scores are .70 and .77. With an illustrative .10 switch margin an attacking agent keeps attacking. Safety interrupts bypass the margin. Inspect oscillation, unfair lock-in and score ties before retaining weights. Do not mix both decision owners in parallel.

For traffic spawn, test a camera turning 180 degrees during a junction load. Project candidate bounds, check visibility and occluders, road heading, lane gap, valid path and mission exclusions. If no candidate qualifies defer spawning. Separate promotion from despawn. Test reactivation while an actor holds a crossing or chase assignment.

## Camera recipes

- Overhead/isometric/tactical: constrain world bounds against the actual viewport, preserve the world focus under pinch and test wide tablets. Side-scroll uses direction hysteresis and vertical landing zones.
- First person, cockpit and hood: inspect near clip against hands, dashboard and interior shells. Avoid bob that moves aim authority. Sit stationary on an incline and reverse while looking sideways.
- Third person, aim and chase: check both shoulders, reticle versus actual shot and collision when switching at walls. Use stronger recenter only after manual input ends. Sweep long vehicles through narrow corners.
- Preview, customization, photo and orbit: fit transformed bounds, restrict poles, restore original pose, mask, time and control ownership on cancellation. Do not expose hidden scene geometry.
- Apply one directional impulse from contact location and severity. For sustained terrain vibration limit frequency, amplitude and duration separately. Keep recoil gameplay distinct from visual shake and validate zero intensity.

## Combined acceptance run

Record a cold launch → menu → first objective → walk → vehicle → crossing → collision → blocked exit → valid exit → fight → focus loss → pause → resume → death → respawn → mission completion → restart. Repeat the risky segment while holding two touch controls and at reduced FPS. Inspect captures, event counts, active target, camera, memory, cleanup and abandoned reservations. Always log a blocked device scenario as unverified.
