# Project structure and ownership

For existing projects first locate the effective scene or prefab instance, nested source, overrides and UnityEvents. Inspect folder conventions, assemblies, packages, scene order, serialized wiring and runtime bootstrap before suggesting edits. Search the behavior, property and backing field, dynamic listeners, animation events, editor mocks, reflection names and plugin callbacks. Trace each path from authoring through initialization, mutation, interruption and cleanup. Use the public API, supported setting or established extension before adding a system. Preserve external callers. Seek approval for broad restructuring.

## New project fallback

Use `Assets/_Project/`. Create populated categories only. Keep original third-party locations. Keep unimported large source art and reference collections outside the Unity import tree unless the project intentionally imports them.

| Folder | Content and boundaries |
|---|---|
| Animations | Clips, Controllers, Avatars, Masks, Timelines |
| Art | Imported concept or reference art and source assets intended for Unity |
| Audio | Music, SFX, Ambience, Voice, Mixers |
| Materials, Models, Textures, Shaders, VFX | Each has its own root and feature subfolders. Keep UI-only sprites under UI |
| Prefabs | Characters, Vehicles, Environment, Gameplay, UI, VFX |
| Scenes | Bootstrap if needed, Frontend, Gameplay, Environments, Testing |
| Scripts | Core, Gameplay, Features, Characters, Vehicles, AI, Camera, Input, UI, Audio, Services, Infrastructure, Integrations, Utilities |
| ScriptableObjects, Settings, Localization | Shared authored data, project-specific presets, language assets respectively |
| UI | Sprites, Icons, Fonts, Atlases, Themes |
| Editor, Tests, Plugins | Editor-only tooling, separate runtime and editor tests, project-owned native integrations |

Place a feature's code in one home. A large mission feature can split into Runtime, Data, Objectives, Conditions, Rewards, Presentation, Integration and Validation inside Scripts/Features/Missions. Avoid a second mission controller under Gameplay. For a genuinely exportable module keep Runtime, Editor, Prefabs, Data, UI, Examples, Tests and Documentation together under its feature root. Test import into a disposable project of the same version with declared dependencies only. Verify no project singleton or scene lookup is required.

## Dependency review

Presentation calls a feature use case. That use case owns decisions and depends on plain domain rules or small ports. Infrastructure implements the ports. A composition root wires both. A label does not write inventory. An adapter translates the installed plugin API and leaves gameplay rules outside it. Make a new interface only when an actual seam exists. Use direct calls for ordered work, typed events for independent reactions and explicit failure results for rejected commands.

Before splitting assemblies, map dependencies and reverse callers. A named assembly cannot reference code left in predefined Assembly-CSharp. Resolve that boundary before moving callers. Check auto references, platform filters, define constraints, test assembly visibility and Editor references. A parent asmdef can absorb an Editor subfolder, so ensure a separate editor-only boundary. Recompile all affected targets. Check serializable types, scene bindings and reflection names after any assembly or namespace move. See [Unity assembly definitions](https://docs.unity3d.com/6000.0/Documentation/Manual/assembly-definitions-intro.html).

## Three practical designs

1. **Vehicle entry.** Interaction selects a validated seat. Reserve it before disabling locomotion. Transfer input and camera ownership only on confirmed entry. If animation is interrupted, release reservation and return to a valid grounded pose. Verify blocked exits, destroyed vehicle, death and cutscene handoff. Retain the main camera component and restore the original mask.
2. **Shared pause.** Inventory all clock and audio writers, including indirect callbacks. Route through the existing authority with separate leases for each cause. Removing one lease must never release another. Store the intended base speed centrally, recompute when it changes and apply zero while held. Restore the latest intended speed and audio policy. Verify nested holds, duplicate disposal, unload and pause during slow motion.
3. **Scene transition.** A single loader accepts one transition ID, claims input, requests loading, activates only when ready and releases the claim on success or recovery. A stale callback cannot affect the next request. Test double taps, failure and returning to menu. Async cancellation of an observer alone does not unload already requested content.

See [pattern decisions](patterns.md), [C# engineering](csharp.md) and [runnable examples](../../examples/README.md).

See [common and specialized gameplay systems](systems.md) for contracts and failure probes. Consult the [engineering coverage ledger](audit.md) for reference and test boundaries.
