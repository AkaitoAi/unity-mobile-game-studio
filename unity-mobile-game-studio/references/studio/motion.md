# Controllers, vehicles, camera and touch

## Plugin intake and input ownership

Inspect installed plugin versions, sample scene and configured prefab differences, action maps, runtime listeners, UnityEvents, script execution order, masks and supported extension points. Match installed code signatures. Never infer an API from a product name. Start with Inspector configuration for Invector, RCC, Gley and ControlFreak. Use a narrow game-side adapter only if existing integration cannot serve. Explain any global layer or collision impact before changing. Escalate plugin source edits only after supported options fail.

Map physical touch → existing ControlFreak rig or active input framework → action → current consumer. Trace hardware fallback, UI events, overlays and state changes too. One active route per action. Record finger ownership at touch begin, retain it across control bounds as designed and release on end, cancel, focus loss or context switch. Flush latched throttle/fire and require a fresh press for one-shot actions. Do not let a UI touch become a camera drag. Inspect duplicate EventSystems, input modules and raycast targets. Test move + look + shoot, brake + steer + camera, opposite finger release orders and pause mid-drag. Single-pointer automation cannot establish multi-touch correctness.

Test fixed versus floating joystick with rest position, radial dead zone, normalized diagonal, adjustable sensitivity and maximum excursion. Compare buttons, wheel, tilt and swipe steering with neutral calibration and tap alternatives. Reach-test button spacing on physical phones, mirrored layouts and different grips. Store normalized layout anchors against usable bounds, clamp after rotation, offer reset. Measure touch-to-first-visible-response with synchronized evidence. Frame intervals alone do not measure end-to-end latency.

## On foot

Keep Invector motor, animation, camera and input ownership where present. Check grounding masks, capsule alignment, root motion owner, slope and step thresholds, ground probe reach and moving parent velocity first. A custom kinematic motor suits predictable displacement. Choose physics authority when forces matter. Separate presentation from collision. Sample edges at the input framework's update stage, consume once in the motor tick, avoid applying motion in both Animator and physics.

For digital controls test a normalized ramp over 0.4–0.6 s accelerating and 0.4–0.5 s braking. Evaluate SmoothStep from a captured initial speed, restart from current value on reversal and avoid an additional filter when the controller already smooths. Confirm immediate pose or sound. Start rotation smoothing around 0.08–0.20 s if useful. For forgiving platforming try 0.08–0.15 s buffered jump and edge grace. Consume once, reset on respawn, reject forbidden states and prevent stale presses surviving pause.

Verify stairs in both directions, wall glancing, ledges, steep slopes, moving platforms, idle-turn-start-stop, crouch clearance and jump landing. For vault or climb check approach direction, hand and landing anchors, clearance throughout and cancellation if the obstacle moves. For swim use a clear waterline transition and invalid exit recovery. Respawn at validated checkpoint with capsule clearance, correct health, fresh inputs, reset camera and previous transition invalidated.

## Interaction and seat transfer

Resolve child colliders to the correct owning interactable. Filter eligibility, reach, obstruction and facing, then rank by gameplay priority, angle and distance. Retain the previous candidate across small score differences. Revalidate on commit.

1. Foot → entering: validate speed, door, seat and path. Reserve seat once. Capture actual controller, collisions, UI, camera and input ownership. Suppress conflicting actions.
2. Align to authored anchors and play entry. At the defined animation milestone transfer authority once to the RCC integration. Keep player hierarchy and camera dependencies intact. Verify exactly one throttle and look writer.
3. Driving → exit: test authored side alternatives against ground, slope, capsule clearance, opening arc and nearby hazards. Defer with feedback if unsafe. Recheck just before placement.
4. On interruption restore the last valid owner. If the car was destroyed use valid ground or checkpoint. Invalidate stale callbacks and release reservations. Pause holders and cutscene locks remain independent. Test repeated taps, inverted car, wall, death, scene change and cancellation at every stage.

## RCC tuning lab

Use a private test route with straight, measured braking zone, constant-radius bend, slalom, curb, incline and landing. Capture speed, wheel contact, steering input, body roll, slip and actual braking distance with existing telemetry. Keep build, route, vehicle load and inputs comparable.

- Check imported scale, forward axis, wheel centers, collider radii, travel at rest, wheelbase, track and chassis collider clearance. Sharp curbs can destabilize wheel contact. Review the [Unity wheel model](https://docs.unity3d.com/6000.0/Documentation/Manual/wheel-colliders-introduction.html) against installed version.
- Flip on turns: compare roll onset with lateral grip, steering at speed, center of mass and suspension compression. Correct misaligned wheels or collision first. Reduce excessive high-speed steering progressively while preserving parking lock. Avoid force-upright scripts.
- Bounce: record compression, rebound and settling after one bump. Check bottoming and load distribution before changing one spring/damper setting per trial. Verify jump, braking dive, reverse and hill starts afterwards.
- Wheelspin: compare driven wheel slip with throttle curve, ratios, torque and surface response. Tune under load. Author separate grip, skid, sound and dust profiles for asphalt, gravel, wet road, grass and mud. Verify transitions across split surfaces.
- Drift: bound entry by speed and intended input. Blend toward controlled rear slip, expose steering support and restore grip progressively on recovery. Reject high-speed snapback. Test accidental activation and interrupted drift.
- Tune sports cars for turn-in, supercars for high-speed steering, SUVs for travel, trucks and buses for inertia and wide turns, police cars for pursuit recovery, off-road vehicles for traction, motorcycles for lean and heavy machinery for low-speed precision. Save named variants only where the tuning differs.
- Derive impact severity from contact direction and impulse or relative velocity. Deduplicate contacts from one collision. Separate cosmetic damage from mechanical penalties. Recovery requires sustained stuck evidence, a clear valid lane, intended heading, reset velocities and released stale controls.

## Camera

Maintain the main gameplay Camera enabled for Invector. Hide rendering through owned mask state, preserve its original value, restore after the last relevant holder. Inspect camera tag, controller references, render stack and exactly one active AudioListener across transitions. Bind the actual target before blending.

Place an unobstructed pivot and desired offset. Sweep for near-plane clearance using existing collision controls. Shorten distance promptly on obstruction, restore with damping after clearance. Verify corners, ceilings, foliage masks, rapid orbit and low frame rates. Match follow update to interpolated subject motion. Trace jitter frame by frame before adding damping.

Use shoulder offset and sightline checks for aim, orbit bounds for garage, projection and viewport limits for overhead, reduced bob and near-plane checks for first person. For chase use velocity look-ahead, bounded speed FOV, reverse hysteresis and manual orbit priority with delayed recenter. Blend position, orientation and FOV across target changes. Cap stacked directional impulses, provide zero-shake mode, test heavy landing while reversing and inspect comfort on device.
