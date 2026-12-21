# Editable production briefs

Copy a matching block into the project's Docs/AI/ folder. Replace bracketed prompts, remove irrelevant rows and attach versioned evidence. Keep one owner per decision and mark assumptions until tested.

## Concept and living GDD

- [Title, audience, platform and target device] promises [observable action and consequence].
- Distinct choice [why it matters] demonstrated by [prototype route, first unaided attempt and repeat].
- Immediate / session / long-term loops [actions, risks, recovery, mastery].
- Player journey [first input → first success → first reward → next goal → return].
- Systems [owners, dependencies, persistence, constraints, cost]. Exclusions [out of scope].
- Milestones [prototype proof, vertical slice, production, polish, performance, QA, release criteria].

## Feature and level card

- [ID, purpose, player benefit, alternatives, skill depth, implementation cost, frame budget].
- [Map, dimensions, player speed, time to decision, landmarks, critical route, shortcut].
- [Prerequisite, actor, start event, objective order, complication, checkpoint identity].
- [Win, failure precedence, reward key, retry position, world changes].
- [Skip, pause, reload, blocked route, interrupted transition, measurable pass condition].

## Difficulty, economy and onboarding worksheet

| Player profile | Attempt time | Completion rate | Expected net | Time to unlock | Slow path | Recovery |
|---|---|---|---|---|---|---|
| [profile and evidence] | [attempt plus retry] | [assumed or observed] | [income less costs] | [median] | [tail] | [zero balance route] |

Record first input, first mistake, explanation needed, hint trigger, unaided repeat and whether the next objective was understood. Attach recorded time and observed behavior to each friction item.

## Art bible and asset brief

[Identity and exclusions] · [reference, observed technique and original adaptation] · [palette with semantic roles] · [shapes, scale, material response and density] · [key, fill, exposure, shadow and night treatment] · [camera and readability limit] · [minimum-tier simplification].

Asset [role, source rights, file, scale, pivot, UV, collider, LOD, textures and shader]. Character [silhouette, proportions, skeleton, sockets, expression]. Environment [modular grid, focal route, sight lines and density]. Deliver [source, runtime asset, dependencies, import profile and comparison poses].

## UI design system and screen

[Type scale and fallback] · [spacing, contrast, corners and borders] · [button states and icon grammar] · [motion, audio and reduced-motion equivalents].
Screen [entry, primary decision, back target, modal shielding, empty/busy/error/success states, safe area, input, localization stress case and screenshot IDs].

## Animation, VFX and game feel

[Trigger and severity] → [anticipation and immediate response] → [contact event and gameplay commit] → [secondary motion, VFX, sound, camera and haptic] → [recovery and cancellation].
Capture [clip, rig, root owner, impact frame, curves, maximum concurrent instances, pool reset, low-tier variant, comfort alternative, comparison footage].

## Audio bible and cue

[Motif, tempo, instrumentation, energy, silence, transitions and prohibited treatments].
Cue [ID, source rights, emotional direction, timing, layers, alternates, seam, gain, bus, priority, spatial range, simultaneous limit, import choice and muted equivalent]. Listen [device, capture, masking, click, sync, residual issue].

## Narrative bible, dialogue and storyboard

World [premise, locations, factions, timeline and consequences]. Actor [motivation, relationships, speech, pronunciation and emotional shift].
Node [ID, speaker, text key, voice, cue, conditions, choices, outcomes, destination and restoration policy].

| Shot | Purpose | Composition | Movement | Duration | Binding | Cue | Skip outcome |
|---|---|---|---|---|---|---|---|
| [ID] | [beat] | [frame, direction] | [target and curve] | [seconds] | [actor and camera] | [audio and caption] | [world fact] |

## Review record

[Build and device] · [input trace, timestamp or screenshot] · [observed symptom] · [player impact] · [priority] · [proposed change] · [cost and regression] · [verified outcome or unverified limit].

## Controller ownership and verification

Draw the actual stable states and transition conditions. Example: Foot → seat reserved → entering → seated → exiting → Foot. From entering, cancellation returns to Foot. From exiting, obstruction returns to seated. From vehicle destruction, recovery chooses a validated spawn. Keep pause orthogonal. For each edge record [trigger, guard, writer, transferred references, once-only effect, cleanup and rollback]. Keep one row per input, movement, camera, audio, save and UI owner.

| Edge | Current → next owner | Commit signal | Cancel path | Interruption tested | Evidence |
|---|---|---|---|---|---|
| [state transition] | [component paths] | [actual event] | [restore target] | [pause, invalidation or destruction] | [trace, clip or unverified] |

Use available authorized Play Mode operations and screen captures for the actual route. When unsupported, record the test as blocked. Keep device input evidence separate from Editor emulation.
