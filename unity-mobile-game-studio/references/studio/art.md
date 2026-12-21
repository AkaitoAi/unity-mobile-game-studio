# Visual production

## Art bible and environments

Select reference frames for play, menu and peak action. Extract value groups, focal shape, material roughness, dominant hue, accent allocation, scale and density. Lock an original identity and a list of exclusions. Realistic art depends on calibrated scale and light response. Semi-realistic simplifies fine detail. Stylized and cartoon rely on silhouettes and expressive proportions. Low-poly needs readable planes, hand-painted art coherent painted light, minimal and casual styles disciplined negative space. Cinematic composition still needs playable contrast.

Block out camera sightlines and framing from spawn, fork, objective and return. Organize foreground framing, middle action and distant landmarks with overlap, atmospheric color and decreasing contrast. Limit clutter near interactions. Test at gameplay speed and phone scale. Build modular kits around consistent units, pivots, snapping and shared trim materials. Rotate and vary compatible pieces without breaking entrances or lanes. Show use through wear near contact, grouped props and believable access paths.

Cities: test longest vehicle turning envelope before curb dressing. Give each district skyline, signage, palette and activity anchors. Preserve sidewalk clearance, emergency routes and intersections. Use alleys for readable shortcuts and parks for recovery. Nature: sculpt drainage and paths first, group vegetation by moisture, altitude and slope, graduate biome boundaries, align rock strata and break repeating edges. Verify ground contact, intersections, seams, z-fighting, texture stretch, LOD popping, navigation and visible gaps after final placement.

## Characters and replacements

Identify role by silhouette, gait and equipment even in grayscale. Test accessory combinations in deepest crouch, stride extremes and vehicle seats. Inspect bind pose, Avatar, sockets, root scale, skin seams, bounds and hidden geometry. Keep personality variations out of gameplay authority. For swaps use unity-content-replacement when available and required. Trace GUID and local file IDs, nested overrides, clip bindings, materials, colliders and runtime paths first. Preserve originals and compare same pose, light and camera before approval. Report weak assets with evidence and projected replacement cost.

## Lighting and rendering

Start with exposure and ambient contribution. Add a motivated key, enough fill to read threats and restrained edge separation. Compare warm and cool areas without clipping skin, road signs or highlights. For static scenes evaluate baked lighting and UV charts. Check moving subjects across probes, indoor boundaries, reflection volumes and lightmap seams. Limit dynamic shadows to important casters and test contacts, acne, bias, cascade transitions and leaking. Use cheap stylized contact cues where appropriate.

For changing time coordinate sun, ambient, sky, probe response, fog, window emission, lamps and ambience. Verify transitions across midnight and reload. Avoid a moving sun contradicting static shadows. Test dawn backlight, interior-to-daylight exposure, night navigation and rain overdraw. Optimize light, materials and composition before post effects.

Preserve pipeline. Compare render scale, AA, shadow range, foliage, draw distance, LOD, particles, reflections and additional lights one at a time. Inspect motion shimmer as well as still sharpness. Grade after baseline exposure, restrain bloom and vignette, reserve depth blur for suitable shots, offer reduced motion. Match shots on minimum and high tiers before retaining cost.

## Material and shader decisions

Reuse compatible lit or unlit shaders. Graphs suit iterative artist authoring. Custom HLSL needs justified control, maintainability and device validation. Check color versus data texture import, channel conventions and normal orientation. Share materials first, inspect batching effects before per-instance overrides. Profile sample count, variants, overdraw, precision artifacts, bandwidth and lighting in target builds. Never mass-convert imports without approval.

| Surface or effect | First technique | Failure to inspect |
|---|---|---|
| Paint, metal, glass | controlled highlights, local reflections, limited glass layers | incorrect metallic mask, transparent sorting |
| Rubber, asphalt, concrete | roughness contrast, broad variation | noisy tiling and mirrored seams |
| Skin and cloth | restrained highlights and readable folds | waxy skin or shimmering thread detail |
| Foliage | anchored vertex sway, simple coverage | moving roots, shadow mismatch |
| Water | scrolling normals and authored shallow edge | high screen fill, missing depth support |
| Toon, rim and outline | bounded light ramp and silhouette | distant line flicker and doubled cost |
| Dissolve, damage, hologram | shared mask and short presentation pulse | stale values on reused actors |
| UI shine, highlight | masked sweep on selected item | continuous canvas work or obscure labels |

Capture default, peak load and reduced-effects frames. Record art direction, composition, lighting, materials, color, detail, animation, UI, readability and mobile suitability with one observable finding each. Optional subjective scores out of ten must cite frames and criteria. Refine visible defects, compare performance and document residual limits.
