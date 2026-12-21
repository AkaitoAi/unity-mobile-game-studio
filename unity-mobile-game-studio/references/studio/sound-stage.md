# Sound, cinematics and inclusive delivery

## Audio commissioning and proof

At a major game start derive the Audio Bible from the art and gameplay promises. Example: for a bright compact city with fast corners, use short distinct road textures, a consistent tonal pickup motif and gaps before brake warnings. Define an excluded palette as well. For each scene list intended listener, foreground cue, conflict priority, route, emotional target and muted equivalent. Audit existing cues before replacement. Rank missing safety or objective cues before repetitive details and optional polish. Report file, scene, timestamp, defect, proposed repair, cost, permissions and retest.

Discover installed recording, synthesis, editing and generation tools including ElevenLabs when relevant. Verify permitted upload, voice identity rights, credits and intended use. If unavailable, prepare the production brief and keep existing working assets. Never assume synthesized voice consistency or a license by tool name.

- SFX brief: source, material, force, distance, foreground versus bed, tail length, variations and seam. Example: original short solid rubber latch, close dry perspective, soft secondary spring, no ambience or speech. Generate several takes and compare at equal listening level.
- Music brief: original motif, meter, tempo, instrument roles, harmonic boundaries, tension variants, clean transition bar and independent stems. Request a clean ending separately from a loop. Verify actual tempo, downbeat and stem lengths.
- Voice brief: stable approved voice, character goal, pronunciation, emotional direction, preceding line, desired pause and prohibited likeness. Keep take IDs linked to node and locale.
- Before Unity import inspect waveform, unwanted offset or leading silence, peaks, clipped transients, noise, tail, channels, sample rate and loop seam. Compare source with imported playback. Recheck against active mix on mobile. Reject an inaudible confirmation even if the source sounds clear by itself.

## Mixing and adaptive music test

Follow a cue from source through category, user fader, ducking, snapshot and output. Do not animate the same gain from two owners. Compare idle and peak combat on headphones, mono and phone speakers. Use matching device settings. If dialogue disappears, solo its route, then add music, engine and impacts one by one. Separate voice starvation from masking. Fix priority, frequency overlap or competing gain before raising master output. Check for clipping when compressed cues coincide and intelligibility after abrupt duck release. Do not change user system volume to record.

For a 120 BPM quarter-note pulse in 4/4, each bar takes two seconds and a four-bar loop eight seconds. With origin at 0 and a request at second 5.3, a bar-bound transition can land at 6 if decode and scheduling have adequate lead time. If missed, defer to the next legal boundary. Use the actual audio clock and rebase timing after interruptions. A stinger can acknowledge the gameplay edge immediately. Keep compatible layers sample-aligned, fade by intensity and debounce transitions so brief loss of line of sight cannot cause track chatter. Verify seek and resume across game pause, scene load, audio interruption and user music disabled.

Capture a clap-like short test marker in an isolated sequence if tooling permits. Align video frames and captured audio onset on a common timeline. If captures start separately or output is missing report sync unverified. Review several beginning, middle and end events for drift. Bluetooth or encoder delay can affect the observation. Log capture conditions. Recheck CPU, DSP, streaming, peak voice count, memory and thermals in the densest gameplay segment.

## Cinematic construction exercise

Prepare storyboard frames first for major scenes. Use original thumbnails or scene previews with safe action bounds. Keep a marked movement axis and eye line. Example original eight-second courier reveal:

| Time | Framing and action | Binding and intent |
|---|---|---|
| 0–2 | wide exterior, rider moving screen right | establish route, street ambience pre-roll |
| 2–3 | close insert on package clasp | animate latch, short synchronized cue |
| 3–5 | over-shoulder view of destination sign | rack attention with framing, optional short subtitle |
| 5–8 | track behind the rider, ease to gameplay framing | match follow target, FOV, input and unobstructed pivot |

Create or reuse a project-owned sequence and director only when supported. In a reusable asset keep runtime actor bindings on the instance. Validate Animation tracks against intended rig and root policy, camera tracks against the current brain/target, Audio tracks against mixer routing, signals against real receivers and subtitle cues against active locale. Use activation or control tracks only for disposable sequence props. Do not deactivate main gameplay camera, UI panels, owners or state that must survive a skip. For lip sync check onset and release on close-ups before investing in distant speech.

Use existing character if gameplay pose and equipment can transition cleanly. A stand-in must mirror appearance, relinquish collision, avoid duplicate listeners and return to the correct final transform. In a race start allow wheel close-up, ignition insert, low tracking and finish reveal only when they preserve player awareness. Match speed and direction across cuts. Keep motion blur and flash comfort controls active. Test peak overlap of two virtual viewpoints, animation, VFX, audio and shadows on target hardware.

Write an outcome table before implementing skip. Normal end and deliberate skip acquire the destination objective exactly once. Cancellation before commit restores the previous objective. After commit retain the new objective on restart. Missing binding before playback goes to the approved fallback without blocking control. Try hold-to-skip and an accessible confirmation alternative. Verify no double fire on the same frame as natural completion. Review complete recording, then frame-step actor alignment, focus change, subtitle visibility, stuck audio, blend release and first accepted gameplay input.

## Story and dialogue worksheet

For a mystery chart known clue → question → playable discovery → changed belief. For a character arc chart goal → choice → cost → changed behavior. For episodes keep a short unresolved thread and close one local problem. For multi-ending stories derive results from a small set of stable world facts. Use a convergence node when choices have already produced their lasting consequence. Recheck all routes against current actor availability and previous mission outcome.

Example node: courier asks whether to use a side gate. A known key holder can unlock it. Others get directions to a longer route. Register the gate fact through the mission owner before leaving the node. On restore reconstruct the correct route without replaying an unlock. A translation update must not change keys or invalidate an in-progress conversation. Validate terminal nodes, intentional loops with an accessible exit and at least one eligible response in every reachable state.

## Localization and accessibility test sheet

Keep a dictionary with key, screen, speaker, context, placeholders, character constraints, plural and gender requirements, locale, reviewer and approved term. Extract visible strings from scenes, prefabs, runtime formatters and data definitions. Compare source and target keys for duplicates, empties, unexpected placeholders, missing forms and fallback coverage. Preserve named tokens during pseudo-localization. Mark both ends of an expanded line to reveal truncation. Validate regional number and unit formatting, player-entered names and right-to-left punctuation mixed with IDs. Record missing glyphs, fallback font memory and reset after switching twice. Test different speech length, missing audio pack and captions while changing language.

| Condition | Pass observation |
|---|---|
| Audio and haptic output off | threats, turns and objective completion retain equivalent visible cues |
| Mono and speech only | speaker, direction and action remain understandable |
| Largest supported text, small usable bounds | controls remain reachable, subtitle background does not obscure current target |
| Reduced motion and minimum shake | no forced travel, uncontrolled pulse or inherited recoil shake |
| One-handed alternative | hold, swipe, repeat tapping and simultaneous demands have supported substitutes |
| Color ambiguity | surface, target, hazard and state differ by shape or label |
| Delayed decision | recap, hint or tutorial replay can recover the task without progress loss |
| Assist and difficulty restored after restart | saved choice remains effective without silently changing challenge rules |

For flash-sensitive work inspect full-screen transients, repetitive patterns and cumulative overlap. Reduce or remove problematic content. Consult current applicable safety guidance and specialist testing before any safety claim. A passing still-frame review cannot establish flash safety.
