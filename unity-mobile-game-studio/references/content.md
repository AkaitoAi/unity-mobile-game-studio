# Asset management and integration playbook

## Naming, grouping and identity

New work follows [the project map](engineering/architecture.md). Match the installed project's naming first. The fallback is type prefix, descriptive PascalCase and meaningful variant or channel. Use PF_PoliceCar, MAT_PoliceCarBody, T_PoliceCar_BaseColor, T_PoliceCar_Normal, SM_RoadBarrier, SK_PlayerMale, AN_RunForward, AC_Player, SO_VehicleSettings, SFX_CarImpact, BGM_MainMenu, VFX_Explosion, UI_IconCoin and SCN_MainMenu. C# types use descriptive names without asset prefixes. Never use an asset display name as the only save identifier. Preserve old names referenced by Resources, Addressables, animation paths, shader property names or runtime lookup. Decide on a rename only after tracing all dependents.

Place imported assets by their runtime role. Keep shared materials and textures outside individual vehicle prefab folders. Art is for source/reference material deliberately imported, Models for actual geometry and UI/Sprites for interface art. Split authoring originals from flattened exports. Preserve plugin folder contracts. Use an isolated package intake project matching the pipeline where practical. Review asset license, allowed use, dependency inventory, sample scenes, Editor scripts, packages, shaders and intended destinations. Bring only authorized content and dependencies across. Preview one asset per class and verify importer, GUID and build effect before wider work.

## Prefab ownership example

A shared vehicle base owns invariant chassis wiring. A taxi variant can own its livery and passenger configuration. Independent doors, wheels and detachable accessories are composable nested prefabs if their pivots, data and lifetime justify reuse. A truck with fundamentally different suspension may share an adapter and audio scheme without inheriting the car hierarchy. Avoid variant depth that hides which override controls steering. Before editing compare source, nested instance, variant and scene. Record property path, intended value and inherited value at each level. Save the narrowest correct source. Reopen both target and unaffected sibling to verify isolation.

## Material and texture decisions

Map renderer to submesh, assigned material, shader, keywords, base textures, channels, scale/offset and overrides. Group by observed behavior. Two similarly named materials with different keywords may need separate passes. A shared material mutation affects every renderer using it. Inspect runtime material allocation and lifetime before introducing per-instance changes. Evaluate property blocks, variants and batching with actual pipeline and Frame Debugger. Compare instance count and SetPass on the same view. Do not generalize a result from one pipeline. Register unused candidates only after static dependencies, string loads, active profiles, catalog, saves and test scenes are checked.

## Integration checks

| System | Inspect and reuse | Controlled failure test |
|---|---|---|
| Invector | configured motor, input lock, root motion, action hooks, tagged camera, child colliders | cancel an interaction during airborne transition and repeat after respawn |
| RCC | body, wheel coordinates, controller enable path, driver seat, motor audio and assists | block an exit, brake on a slope, then transfer controls once |
| Gley | installed path data, lane directions, priority, occupancy release and recycling | obstruct one lane, unload sector, verify recovery and absence of stale occupancy |
| ControlFreak | actual rig, virtual action names, pointer ownership, dead zones, active layout | hold movement, rotate camera, background and return with no held state |
| DOTween | existing linked lifetime and owner of each animated property | open, close before completion, re-open, disable and destroy without stale callbacks |
| Cinemachine | installed major version, actual brain, camera selection, blend ownership, update phase | interrupt a cutscene blend and recover correct aim, listener and camera mask |

For DOTween link eligible root tweens or sequences with SetLink(gameObject) or explicitly kill owned handles on destruction. Cancel owned work on disable when pooling. A reversed transition must start from the current presentation. Preserve unscaled pause UI. For Cinemachine confirm the installed API before selecting components. A camera blend completion is not the source of truth for mission completion. No package change as a troubleshooting shortcut. Use the [integration lab](studio/integration-lab.md) for combined behaviour.

## Two-dimensional mobile production

First determine target aspect, gameplay camera projection, orthographic coverage and how much surrounding play space must stay visible. For illustrative 320×180 reference art at 16 pixels/unit, vertical coverage is 11.25 units and orthographic half-height 5.625. Choose a deliberate crop, letterbox or expanded viewport policy for alternate aspects. Keep UI safe-area scaling independent. Check sprite pivots at idle, start, peak and land. Atlas padding must survive target compression. Verify transparency sorting across the player's feet, foreground doors and stacked characters. Inspect tile seams at fractional camera movement. Keep parallax and pixel snapping on presentation, never quantize collision bodies.

Use the existing Rigidbody2D motor in its own physics world. Compare contact layers, velocity authority, interpolation, collider shape and tile composite updates. Buffer short inputs independently from physics ticks. Test one-way platforms from above and below, ground edge grace and respawn after geometry changes. Do not mix 3D queries into a 2D contact test. For mobile performance compare decompressed atlas residency, visible alpha coverage, animated lights and tile rebuilds. Capture maps under drag and pinch. Verify UI consumes its own touches without moving the world.

## Import and cleanup acceptance

For a vehicle replace presentation under the existing root first. Keep the RCC control transform, seat sockets and center-of-mass authoring unless the measured geometry calls for an explicit change. Compare axle centers and steering pivots in root space. Check scale once at source, importer and scene. For characters map Humanoid or generic rig paths, animation clips and masks. For interface replacements keep sprite IDs, slicing and button hit areas. For every swap record source rights, GUID pairs, reference map, hashes, matched screenshots and measurements. A broken or unused candidate needs investigation. Deletion still needs explicit permission.
