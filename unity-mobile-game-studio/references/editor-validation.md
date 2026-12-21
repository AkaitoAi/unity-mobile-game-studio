# Editor authoring and validation recipes

## Safely review a hierarchy

First confirm scene path and selected object; include inactive descendants. For a large project, first narrow candidates with inspect_project.py --area serialized. Use [SelectionAudit](../examples/Editor/SelectionAudit.cs) only in a verified Editor-only assembly and never while changing play state. Prefer the project's existing validator. Choose Tools → Studio → Audit selected hierarchy. The tool traverses selected GameObjects once and prints paths with sibling indices, missing components, unresolved object references and candidate empty persistent event targets. It does not open, save, repair or activate objects. Serialized managed graphs are guarded against revisiting a reference. Null optional fields are not proof of a bug. Check the event method's component, current signature, mode, parameter and active status in the Inspector. Runtime listeners, animation clips, address keys, engine-stripped references and missing scripts in other scenes require separate checks. The command is an example to adapt, never installed into a game by this skill.

**Fixture.** In an isolated project select a root and its child together. Include a disabled child with one deliberately broken script and a valid optional null field. Expect a single missing component entry and no diagnosis of the optional null. A valid listener whose method was renamed may retain its target. Check serialized method names and original overload manually. Verify unmodified scene dirtiness and redo after reopen. For binary scenes use the same flow through Unity. Do not rewrite as text.

## Validation matrix

| Check | Evidence and resolution | Avoid |
|---|---|---|
| Startup | active build profile, enabled bootstrap, actual runtime loader, first playable scene | assuming the first filename starts the game |
| Persistent managers | trace from boot through additive scene loads, identify live instance lifetime | deleting prefab variants because class names match |
| Asset links | AssetDatabase GUID → path → subasset local ID, serialized usage, delegate binding | counting GUID hits as functioning callbacks |
| ScriptableObjects | required field ranges, duplicate IDs, missing references and runtime mutation | treating live save data as shared authored data |
| Tags, layers | compare name, numeric index, collision and raycast masks, external plugin consumers | global changes without impact report |
| Shader | selected pipeline per tier, player-build variants, material keywords, mobile capture | trusting only a Scene view preview |
| Debug-only content | enabled profiles, startup hooks, debug UI and build flags, player logs | deleting instrumentation needed for QA |
| Overrides | compare base, nested variant, scene instance and target property path | applying all overrides to repair one instance |
| Dynamic content | configured catalog, Resources and loader strings, saved identifiers, remote availability | deleting candidates from static reachability alone |

## Editors to build only when justified

- Mission authoring: validate unique IDs, orphan objectives, dangling prerequisite edges and cycles. Select the first invalid item. Preview reward totals from a disposable model. Save only a checked asset. The [mission window](../examples/Editor/MissionWindow.cs) demonstrates a narrow validator.
- Waypoints and NPC spawn: draw arrows, lane indices, sight lines, sample radius and occupancy. Reject unsupported surface, blocked egress or duplicate anchors. Preview a dry-run list. Group edits into one Undo and retest route continuity on reload.
- Vehicle profile: show wheel axes and suspension extents. Render current prefab overrides separately from factory values. For a batch compare old and proposed values and apply only selected vehicles. Test one sport and one heavy vehicle first.
- Economy balancing: show reward per time, transactions to next upgrade and unreachable items. Validate negative values, rounding and totals against gameplay rules before asset writes.
- Import settings: identify source dimensions, platform override, intended usage, dependency scope and resident cost. Offer read-only preview. Do not perform bulk conversions without approval.

## Import profile matrix

| Source | Initial checks | Acceptance |
|---|---|---|
| Sprite sheet | original pixel grid, slicing, pivot, borders, padding and atlas family | every sprite reference and edge preserved at target DPI |
| Normal and mask | semantic channel order, linear sampling, normal convention and compression | same tangent response under moving highlights |
| Character or vehicle | scale, handedness, import transform, submeshes, skin binding, collider separation | animation and socket alignment at LOD switches |
| Terrain or building | grid, lightmap UV margins, seams, streaming partition and shadow mesh | no cracks or popping on a route crossing cells |
| VFX | alpha convention, frame grid, wrap mode and trail lifetime | no dark halo or stale pooled state |
| Music and voice | mono or stereo use, loop seam, streaming, decoder budget and clip duration | audible dialogue and stable simultaneous playback |

## Controlled replacement ledger

For each candidate record source license, path, GUID, fileID, dependent prefab/scene, runtime path, current override, replacement mapping, rollback pair, before/after screenshot and device measurement. For cleanup, classify as confirmed use, unresolved dynamic use or unused candidate. Only a separate explicit deletion decision authorizes removal. Keep the original snapshot until verification.
