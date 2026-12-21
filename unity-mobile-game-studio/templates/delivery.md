# Working forms for engineering handoff

Use the shortest applicable section. Each form includes a completed example to clarify evidence expectations. Examples below describe fictional fixtures. Replace observations with project measurements. [Project records](records.md) cover QA and decision history. [Creative briefs](../references/studio/forms.md) cover design, art and sound.

## Architecture proposal

| Field | Example |
|---|---|
| Project and layout | Existing courier game. Keep the project's existing Missions assembly. New projects default to Assets/_Project/Scripts/Features/Missions |
| Existing API | Mission owner accepts checkpoint IDs. HUD currently writes count directly |
| Proposed dependency | Trigger → mission public command → validated mission model → changed event → HUD |
| Serialized continuity | Keep current field, UnityEvent method and asset GUID. Compare old sample scene before merge |
| Runtime lifetime | One model per accepted run. Presenter subscribes on enable and refreshes current state |
| Measured need | Duplicate completions observed on unload. No new global manager required |
| Rollback | Snapshot affected script, prefab and metadata. Revert the owned fix and validate old scene |

## Module packaging and dependency map

Module / minimum supported Editor actually compiled / target assemblies / editor-only boundary / required installed assemblies / optional adapters / public inputs and outputs / prefab IDs and asset references / initialization and disposal / sample scene / clean import procedure / unsupported platforms.

Example map: game bootstrap → existing mission owner → immutable authored objective IDs. Owner → run model. HUD subscribes to owner. Editor-only validation reads authored data. Runtime has no dependency back to UI or editor assembly. Remove the optional HUD in the clean test fixture. Run progress must survive. Remove mandatory authoring data and expect one clear diagnostic.

## Integration, migration and state transition

| Phase | Before | Trigger and guard | Commit | On interruption | Test |
|---|---|---|---|---|---|
| seat reservation | on foot | valid, free vehicle | open reservation | release only this token | repeated tap |
| control transfer | pending | actor ready, seat valid | transfer one input context | return to last valid owner | destroyed target |
| exit | seated | stand position clear | release vehicle actions, activate walk | retain vehicle input if blocked | low ceiling |
| restore | old save | schema and catalog valid | write verified upgraded copy | preserve original bytes | restart after write |

**Refactor worksheet.** Capture one existing caller in a working fixture. List old field, replacement, serialized rename mapping, default vs override, old assembly and new assembly. Record whether the corresponding script asset and GUID remain stable. Update callers in dependency order. Confirm the old serialized value after reopen. Reject broad transformations without an explicit decision.

## Project safety gates

| Gate | Actual evidence to enter | Blocking condition |
|---|---|---|
| G1 request | final scope and success example | two incompatible outcomes unresolved |
| G2 investigation | authoritative scene, callers, version and reproduction | owner unknown |
| G3 design | selected seam, constraints and safeguards | risky change awaiting approval |
| G4 implementation | diff, snapshot, ownership | unrelated modification |
| G5 compile | exact target, assembly, compiler exit and Console | failed compile or stale inputs |
| G6 integration | reopened Inspector and profile checks | wiring missing |
| G7 runtime | scenario, interruption and evidence | not exercised |
| G8 performance | comparable traces or stated scope | unsubstantiated gain |
| G9 regression | original and neighbouring path results | known relevant failure |
| G10 delivery | short summary, unresolved risks and links | failed gate concealed |

## QA and release bundle

Use a single release ID. Store paths to private evidence instead of copying large captures. Attach one row per device, scene and profile.

| Artifact | Minimum content |
|---|---|
| Build report | revision, editor, target, backend, enabled scenes, artifact identity, build size and largest contributors |
| QA report | scope, environment, fixture IDs, pass, fail, blocked, partial and not-run counts, regression links |
| Performance report | fixed conditions, per-run measurements, variance, memory peaks, unknown metrics and decision |
| Known issues | severity, impact, reproduction, temporary containment, owner and planned verification |
| Release notes | player-visible change, compatibility, progress impact, required action |
| Rollback | last usable artifact, compatible save schema, restore proof and distribution permission |

## Asset cleanup and protected register

| Asset or scope | Static evidence | Dynamic lookup | Override and dependencies | Decision |
|---|---|---|---|---|
| Vehicle prefab variant | referenced by garage asset | saved vehicle ID also resolves it | child mesh and seat anchors | retain |
| Demo material | no known callers | catalog unverified | confirm bundle inclusion | investigate only |
| Vendor integration | present in startup scene | callbacks from existing owner | supported configuration only | preserve |

## Template lookup

For a state machine use the transition table above plus [input context](../examples/InputContexts.cs). For a bug use the reproduction form in [records](records.md) with timeline evidence. For a designer-facing profile use [speed tuning](../examples/SpeedProfile.cs). For a content replacement combine the cleanup table and [Editor matrix](../references/editor-validation.md). For economy experiments duplicate the [balance input](economy.json) outside this skill, alter one field and compare repeatable outputs.
