# UI, localization and accessibility

## Design and implementation

Map entry, primary action, cancel, recovery and destination. Sketch the smallest supported screen first. Make an original visual mockup for significant redesigns. Establish spacing rhythm, type hierarchy, contrast, radius, border widths, icon silhouette and button states. Racing can emphasize instrument hierarchy, action games situational information, casual games playful confirmation, strategy games legible comparisons. Keep decorative treatments subordinate to the current decision.

Prepare separable backgrounds, icons, frames and buttons with clean alpha, padding, slice borders and no baked labels. Inspect source size first. For project UI use Sprite (2D and UI), Android ASTC 6x6 and maximum 1024 per user default. Flag source detail conflicts and avoid bulk conversion without approval. Check atlas bleeding, alpha edges and distorted corners on actual layouts. Bind reusable prefab states for normal, pressed, selected, disabled, locked, busy, success and error.

Keep panels active. Closed means CanvasGroup alpha zero, interactable false and blocksRaycasts false. On opening acquire navigation ownership, block unintended input separately and animate from current appearance. Enable interaction at readiness. On close disable interaction immediately, hold modal shielding through exit then release and restore prior focus. Cancel previous tween, ignore stale completion and use unscaled time in paused UI. Balance listeners and link tweens. Existing active panels still execute scripts: gate hidden work. Check nested groups, duplicate raycasters and focus on Android Back.

Starting times in seconds: press .06–.12, release .10–.20, panel in .20–.40, out .15–.30, popup .20–.35, stagger .03–.08, counter .30–.80, transition .25–.50. Expose timings. In reduced motion skip decorative travel while retaining final state. Keep actual health and values correct while trailing bars and counters catch up.

Separate frequently changing HUD from static areas when rebuild traces justify it. Disable raycast targets on decorative graphics, avoid cascading layout invalidations and recycle long lists with complete rebinding. Measure added canvases versus draw calls. See [Unity UI optimization](https://unity.com/how-to/unity-ui-optimization-tips).

## Localization and access

English default. Reuse existing localization provider, stable keys and language-independent save IDs. Store complete sentences with named placeholders, context, plural forms and speaker. Validate placeholder parity, missing keys, fallback locale and user-selected override. Never concatenate translated fragments. Test language switching during live countdown and restored save.

Pseudo-expand labels, include accented glyphs and test 4:3, 16:9, 18:9, 19.5:9, 20:9 and supported orientations with cutouts. Inspect Urdu and Arabic joining, bidirectional numbers and mirrored flow with competent readers. Mirror directional navigation intentionally, preserve meaningful spatial controls. Check Hindi combining marks and CJK fallback atlas growth. Resolve clipping through reflow and spacing before shrinking type. Separate voice locale and subtitles.

Use [Xbox Accessibility Guidelines](https://learn.microsoft.com/en-us/xbox/accessibility/guidelines) as review prompts. Provide text or shape alongside color, speaker labels, readable backgrounds, captions for important sound cues, independent volumes, contrast and larger text. Test muted and mono. Expose reduced flash, shake, head bob and motion where relevant. Avoid rapid repeated flashes and do not claim safety from visual inspection. Verify current guidance before safety claims. Offer hold/toggle alternatives, gesture substitutes, adjustable touch placement, sensitivity, replayable hints and appropriate assistance. Persist settings and verify reset. Inspect screenshots for clipping, anchors, text, contrast and occlusion, then test each control using actual touch where available.
