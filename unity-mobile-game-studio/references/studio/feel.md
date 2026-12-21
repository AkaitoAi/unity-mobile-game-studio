# Game feel and animation lab

Use the action → response → consequence model. In the spirit of Jonasson and Purho's Juice It or Lose It, capture a plain attempt, add one layer, compare and retain only cues that improve recognition, timing, weight or delight. Keep simulation and hitboxes stable.

| Trigger | Immediate response | Consequence and recovery | Check |
|---|---|---|---|
| Jump | pose and short launch transient | velocity-led stretch, landing dust proportional to descent, settle | collider stays aligned |
| Near miss | directional whoosh | brief trail and optional light haptic | count one pass per obstacle |
| Pickup | remove eligibility, sound onset | presentation copy arcs to HUD then shrinks | count committed reward once |
| Damage | directional marker, impact tint | ghost loss bar, stagger and recovery | muted, reduced motion and rapid hits |
| Heavy crash | contact cue and body response | debris, short directional impulse, settling audio | cap coincident impacts |
| Invalid action | button state and brief reason | suggest available alternative | no repeated warning spam |
| Combo | confirmation at each success | bounded pitch steps and streak accent | reset on timeout or interruption |

Author onset, intensity, maximum, decay, delay and response curve in existing feedback owner. Map normalized severity through a clamped curve. Keep essential indicators immediate and scale optional particles, camera and haptics separately. Respect reduced motion and haptics toggle. Use supported hardware capabilities, throttle bursts and preserve a visual alternative. Never delay input for anticipation.

## Animation

Review Avatar, root, bone mapping, clip import, loop pose, event points and transitions before code. One displacement owner per state. Match stride distance × playback frequency against controller speed. Inspect planted foot relative to ground through a complete stride. Check timing before adding IK. Blend idle, start, stop, turn, walk, run, strafe, jump and landing on the same speed convention.

Group related states and keep death or stun interruption priority explicit. Use avatar masks for independent upper-body actions and a verified reference pose for additive recoil or breathing. Match exit windows to the committed action. Inspect looping clips for duplicate events. For foot IK constrain slope and pelvis correction. For steering hands or weapons use authored anchors and fade weights around contact. Secondary lean, expressions, gaze, blinking and follow-through should read at actual phone scale.

Test interruption, restart, controller swap, culling and return to view. If animation drives gameplay events, verify reduced frequency and offscreen culling cannot lose outcomes. Compare compressed and original poses at wrists, face and planted feet before changing bone weights or compression.

## VFX

Specify source space, direction, duration, sorting, color, stop rule and maximum concurrent instances. Design initial burst → secondary motion → dissipation, adding anticipation only when needed. Distinguish active hazards from spent debris by shape and contrast. Use trails for fast paths, mesh effects for solid silhouettes, decals for surface memory and simple particles for sparse detail. Evaluate VFX Graph only with compatible pipeline and target hardware.

Bound trails by time and length. Clear trails and old particles on pooling, reset simulated space and follow moving parents intentionally. Measure transparent screen coverage during maximum overlap, then reduce layered quads, collision simulation and long-lived debris. Preserve attack tells even on minimum settings. Verify pooled effects crossing scene unload, pause mid-burst, replay and despawn. Link DOTween lifetimes to owning objects or kill on destruction and cancel conflicting transitions.
