# Audio engineering, sound design and music

## Mix from the listener

Trace one active AudioListener, emitter owner, source routing, mixer bus, snapshot owner and saved user gain. Prefer existing mixer groups. Suggested hierarchy under Master: Music (menu/gameplay/cinematic), SFX (player/vehicles/weapons/impacts/interactions), Ambience (environment/weather/crowd), Dialogue and UI. Keep player gain independent from transient ducking. Verify routing and transitions with the [Audio Mixer](https://docs.unity3d.com/6000.0/Documentation/Manual/AudioMixer.html).

Mix primary cues first on phone speakers then headphones. Prioritize essential warnings and speech, player actions, nearby interactions, then distant detail. Test worst simultaneous events for masking, clipping, intelligibility and voice stealing. Bound per-event repetition and simultaneous voices before reducing all volumes. Use dialogue-driven ducking with configurable attack, hold and release. Test consecutive speech and interruptions for pumping. Transition snapshots for indoor, chase, fight, underwater or cinematic contexts only if audibly useful. Restore active state through the existing pause authority. Validate complete pause, remaining holders, focus changes, headset disconnect, object destruction and scene changes.

## Asset production

Brief an original cue with source, perspective, emotion, duration, timing marks, loop, variations, prohibited artifacts and rights. Verify authorization for generation and voices. Preserve source and usage record. Trim unwanted silence without losing attack. Listen across multiple loop boundaries and compare loudness at playback gain. Reject clipping, noise, abrupt tails and mismatched perspective.

Short repeated cues need low trigger latency. Compare memory against decoding work before choosing import mode. Test long music and ambience for streaming stalls during scene loading. Check sample rate reduction by ear. For point emitters evaluate mono and distance rolloff. Keep HUD feedback clear in 2D. Profile DSP, decoding, active voices, clip memory and peak simultaneous events. Pool only on measured churn and reset output, pitch, looping and spatial state.

## Cue recipes

- Steps: sample material at planted foot, vary by gait and landing speed, reject duplicate animation events. Test overlapping surfaces, swimming and moving platforms.
- RCC: inspect existing sources and curves. Blend phase-compatible idle, low/mid/high RPM bands against engine RPM. Crossfade loaded versus coasting response by throttle. Add ignition, shift transient, exhaust, turbo where applicable, tire slip, suspension and wind by independent parameters. Test neutral rev, uphill, gear change, reverse and engine shutdown. Avoid simultaneous duplicate loop owners.
- Impact: separate initial contact, body resonance, surface, debris and tail. Scale by severity, suppress duplicate contacts, keep a midrange cue audible on phone. Combat adds handling, mechanical click, discharge, impact, magazine events and empty state aligned to actual action.
- UI: short press, distinct confirm and cancel, restrained error, selection tick and earned reward motif. Use round-robin alternates and bounded pitch progression. Reset streaks and avoid stacking one sound per coin.
- World: blend broad city, woodland or rain beds with sparse localized events. Match day phase and area occupancy. Verify indoor transitions, listener teleport and no audible seam.

## Music

Define original motif, tempo, instrumentation and tension range in the audio bible. Map exploration → suspicion → chase → peak → release with a minimum dwell and fallback to prevent toggling. Use crossfade for unrelated material, compatible synchronized stems for intensity and bar-aligned sections for authored arrangements. For constant tempo, seconds per bar = beats per bar × 60 / BPM using the same beat unit. Verify against rendered audio and loop markers. Schedule from supported audio timing rather than frame counts. Bound simultaneous tracks, leave silence between accents and avoid menu restart on every navigation. Test interrupted transition, music disabled and return from pause. Record and listen to actual capture before claiming sync.
