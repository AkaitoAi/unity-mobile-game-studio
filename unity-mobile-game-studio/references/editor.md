# Editor, plugins and content replacement

## Select the editing surface

Identify the active Unity instance by canonical project root and recorded version. Discover the installed bridge's help, supported operations and active scene. Prefer serialized Editor APIs through existing Workbench, CLI or project tooling. For binary scenes use Editor hierarchy, prefab source and serialized property inspection. GUID byte scan or ASCII search only locates candidates. Avoid PowerShell byte loops. Never rewrite binary assets as text. Use narrowly scoped text YAML edits only with known serialization, preserved local IDs and independent Editor verification.

Start with a dry run listing object path, prefab source, target field, old/new value and reason. Reject duplicate hierarchy names as identifiers. Use SerializedObject.Update and ApplyModifiedProperties for serialized edits. For direct property mutation record Undo first, record prefab instance properties after and mark only intended scenes dirty. Modify the base only when every inheriting instance needs the change. For an isolated asset use LoadPrefabContents, save intentionally and unload in finally. Treat prefab variants and nested overrides as separate review targets. Verify persistence after safe reopen. Never Apply All as a shortcut.

## Authoring tools

Place authoring code in Editor folders or Editor-only assemblies referencing the runtime API. Use an inspector for per-object validation, a window for cross-asset selection and a scene handle for spatial anchors. Display author units, legal ranges, dependencies and invalid combinations together. Keep OnValidate cheap and local. Separate preview, validate and apply. Group Undo, test cancellation and subsequent reapplication, avoid continuous repaint and asset imports. For preview helpers cache activeSelf, selection, scene setup and lighting first, restore in finally and destroy temporary objects before saving. A throw midway must still leave a clean scene.

## Package intake and swaps

Resolve unity-content-replacement from the host skill catalog and load only the matching asset references where available. Check rights and pipeline compatibility before intake. Stage previews outside production. Inventory package dependencies, sample scenes, render settings and conflicting scripts. Avoid importing demos or overwriting project settings. Preserve vendor root and its existing GUIDs. Use AssetDatabase moves for owned assets. A replacement with changed subassets can break fileIDs even when the outer GUID stays fixed. Inspect animation paths, local IDs, runtime string paths, Resources, Addressables, build profiles and runtime-loaded catalogs. Never copy metadata from unrelated assets to force a match.

| Type | Inspect before change | Test after |
|---|---|---|
| Character | bind pose, Avatar mapping, bone names, root scale, sockets, controller and skin weights | crouch, run, IK, equipment, hands on wheel, LOD, hit regions |
| Vehicle | retain RCC root and physics, compare axle centers, wheel radius, pivot, doors, seat and exit anchors | suspension travel, entry both sides, brakes, steering, camera |
| Environment | grid, normals, lightmap UVs, material slots, collision, static flags and navigation | seams, lighting, corners, occlusion, routes and draw cost |
| UI | source dimensions, alpha edges, sprite mode, pixels per unit, pivot, borders and atlas | sliced corners, scale, masks, readability and touch targets |
| Animation | clip IDs, curves, events, root motion, mask and loop boundary | transitions, cancel, foot contact, event counts |
| Audio | assigned mixer, peak, noise, leading silence and license | distance, looping, volume, pause, resume and active voices |

For UI default to Sprite (2D and UI), Android ASTC 6x6 and max 1024 after checking source dimensions and target support. Never bulk convert without permission. Get explicit approval before destructive cleanup. Report candidate usage, dynamic uncertainty, size and reversal plan.

## Plugin boundaries

Follow the installed Inspector and actual API versions. Invector owns character locks, controller state and camera dependencies. RCC owns wheel simulation, controller activation and torque. Gley owns configured routes and traffic population. ControlFreak owns mapped touch actions. Confirm actual ownership on the configured prefab. Never run an independent motor alongside a plugin. Prefer existing callbacks and one game-side handoff. Profile DOTween lifecycle and avoid multiple writers animating a transform. For Cinemachine check active brain, priorities and blending before adding cameras. Reproduce a conflict with one interleaved timeline of trigger, source owner release, target ready, transfer and cancellation. Re-test the reciprocal transition.

Unity sources for version comparison: [metadata](https://docs.unity3d.com/6000.0/Documentation/Manual/AssetMetadata.html), [serialization](https://docs.unity3d.com/6000.0/Documentation/Manual/script-serialization-rules.html), [recording prefab modifications](https://docs.unity3d.com/6000.0/Documentation/ScriptReference/PrefabUtility.RecordPrefabInstancePropertyModifications.html).
