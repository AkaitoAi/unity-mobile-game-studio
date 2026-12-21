# Visual design, animation and polish lab

## Direction to production

Inspect existing references and creative tools available in the current environment. For a new game or major screen redesign, create a wireframe and an original visual mockup before producing assets. If no image tooling is available use a vector layout or existing Editor mockup and report what remains conceptual. Decide which parts need editable layers, mesh authoring, sprite slicing or rendered capture. A flattened screenshot cannot serve as an interactive screen. Keep source files separate from runtime assets, verify usage rights and preserve vendor folders.

Compare at least the relevant professional reference and current camera frame for silhouette, accent use, material language, value hierarchy, interaction and UI density. Establish game-specific constraints in an Art Bible. Define an exclusion list so two projects do not inherit the same generic template.

| Direction | Rule to test in a representative scene | Reject when |
|---|---|---|
| Realistic | stable scale, restrained material response, grounded light and contact | reflections or proportions contradict the scene |
| Semi-realistic | simplify distant geometry and texture detail, reserve contrast for actions | decorative noise hides interactive items |
| Stylized | repeated shape family and intentional hue shifts | environment and character outlines disagree |
| Low poly | silhouette and value breaks read at distance | every face draws equal attention |
| Cartoon | expressive pose and selective overshoot on presentation transforms | hitbox feels detached or motion masks a tell |
| Hypercasual | few large values, clear hazard shape, one obvious gesture | user needs instructions to identify the target |
| Cinematic | deliberate framing, depth and light separation | dramatic contrast removes navigable space |
| Hand-painted | consistent brush scale and authored light direction | shadows move against incompatible painted shading |
| Minimal | negative space and a single meaningful accent | unrelated controls compete for focus |

## Scene and asset review

Establish an environment benchmark with neutral, evening, crowded and minimum-tier views. Compare normalized scale against a door, player and vehicle. Use a neutral test light for comparing materials only in an isolated preview. Restore all temporary lights, cameras, original active states and settings before saving. Check seam edges, seam normals, stretched UVs and mip transitions in a slow pan and normal-speed traversal. Author landform transitions around travel speed and sight distance. For a city compare a commercial intersection, a low-density residential street, a functional industrial yard and a park. Preserve crossings and clearance through every detail pass.

Create a replacement report with asset and usage paths, observed defect at gameplay distance, source dimensions, estimated repair vs replacement, references at risk, proposed original alternative and before/after cost. Prioritize foreground and interactive silhouette. Keep bulk conversions and destructive operations behind approval. Regenerate or replace only within scope and verify all linked prefabs.

## Lighting, quality tiers and adaptation

Correct scale, albedo, exposure, bounce, reflection placement and sky contribution before expensive effects. Inspect baked UV padding, light leaks around thin walls, dynamic probe interpolation at stairs and contact shadows. For readable inexpensive contact test a restrained projected blob on valid ground and remove on airborne movement. For emissive windows verify apparent brightness separately from whether they illuminate neighboring surfaces. Consider vertex lighting only if shader and pipeline already support it.

Map the following relative decisions to existing levels. Compare one factor at a time with matched exposure and composition. Never assume a device tier from model alone.

| Setting | Low starting test | Mid starting test | High or optional Ultra test |
|---|---|---|---|
| Render scale, AA, texture detail | legible near cues and stable edges | increase pixels or AA after diagnosing shimmer | higher detail when frame pacing and heat permit |
| Shadows, extra lights | hero contacts, baked fill | limited near dynamic casters | expand distance or cascades for measured defects |
| LOD, draw distance, foliage | preserve route and collision reads | reduce popping near turns | more distant detail where player sees it |
| VFX, post | essential tells and consistent grade | moderate secondary effects | cinematic extras only under worst overlap |
| Reflections, anisotropic filtering | localized static reflection and road readability | improve grazing-angle detail | justify update frequency with cost |

Compare stationary thin edges and motion shimmer before choosing supported MSAA, post AA or temporal modes. Inspect temporal trails on wheels, hair, particles and HUD. Test memory and bandwidth, alpha edges and camera stacks. Apply custom preferences explicitly. For adaptation observe sustained windows, degrade one measured bottleneck at a time, use a stronger recovery margin and cooldown, defer disruptive changes to safe transitions and honor manual lock. Persist user choice separately from temporary responses.

For mobile shaders inspect the compiled variant in the target path, precision at distant coordinates, branch divergence, texture channel reuse, interpolators and enabled keywords. Prototype cheaper vertex work on dense meshes and inspect sparse geometry for gradients before accepting. Check shadow, depth and fallback passes. Benchmark shared versus unique materials and inspect batch breaks on an actual renderer. Never remove variants without proving runtime paths.

## Character and motion pass

Define readable silhouette at near, gameplay and far distances. Choose an identifying movement, gaze habit and equipment silhouette per role. Validate modular hair, clothing, skin and equipment against shared skeleton, bind pose and material slots. Hide covered skin through supported authoring. Check hat/hair clipping, wrist and knee deformation, seated posture and weapon alignment through extreme poses. Verify a missing optional cosmetic falls back without invalidating saved ownership.

Stage an action with anticipation, a clear line of action, impact and recovery. Check center-of-mass arc and planted contacts first. Compare start, contact, passing and end poses, then add offset timing for fabric or antenna follow-through. Keep face and torso readable in silhouette. Use restrained exaggeration and ease-out to clarify timing. Let a nearby lightweight prop respond once to a heavy landing. Visual scale resets on pooled reuse. Validate interrupted additive blends, mirrored IK, culling and offscreen event ownership.

## Screen production exercise

Design a garage upgrade screen. First draw its information hierarchy: vehicle preview, current versus proposed stat, cost, one primary action and back. Give disabled purchase a short accurate reason. Use a themed Hero, Section, Body, Label and Numeric text style with tested ascenders and tabular digits where supported. Build a unified icon grid with consistent optical weight, stroke and padding. Export background, vehicle mask, stat track, sliced button, cost icon, frame and highlight separately. Verify edge halos against contrasting backgrounds.

Build button, card, list row, progress, modal and notification prefabs through the existing UI owner. Keep icons and labels independently swappable. Use shared rhythm units for margins and related groups. Show disabled, busy, success, insufficient balance, network-independent error and empty states. Do not change balance from the view. Test open → scroll → select → preview → confirm twice → close during animation → reopen. A recycled row cannot retain the previous icon, listener or selection. Preserve focus and scroll position on return. Verify touch, Android Back and repeated input without duplicate operations.

Capture baseline, mockup and live results on narrow, wide and tablet layouts. Inspect art, hierarchy, spacing, text and controls separately from composition cost. Record defects by screenshot and exact bounds. Correct the largest visible defect, re-render and compare. Keep iterating within scope until the defects are resolved or a concrete limitation is recorded. Log findings using [the review rubric](labs.md) and user-facing impact rather than a single combined score.
