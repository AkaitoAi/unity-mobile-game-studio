# Tuning sheets and authoring decisions

## Input and motion

Expose values in the existing component or supported profile. Record default, units, legal range, fallback, owner, whether runtime changes apply immediately, and a repeatable input trace. For eased changes, sample t = clamp01(elapsed / duration), eased = t²(3 − 2t), then interpolate the captured start and target. Snap only for an intentional zero-duration configuration. Do not feed the filtered value into another controller ramp. Use a monotonic clock appropriate to gameplay or unscaled UI. Verify reversal mid-ramp, pause and input cancellation.

| Profile | Change relative to validated base | Evidence for retaining it |
|---|---|---|
| Beginner | more forgiving steering response, clear braking cue and lower simultaneous demands | fewer accidental reversals without automatic victory |
| Balanced | moderate damping and legible traction feedback | precise parking and stable high-speed turns |
| Arcade | quicker recovery, stronger speed suggestion and controlled slip | intentional lane changes stay responsive |
| Simulation | preserve inertia, braking distance and surface variation | player can predict traction from cues |
| Advanced | reduce assistance without changing hidden rules | deliberate fine control wins over forced correction |

## UI timing sheet

| Cue | Initial range | Interrupt rule |
|---|---|---|
| press | 60–120 ms | acknowledge immediately and cancel on pointer loss |
| release | 100–200 ms | return from current scale, never compound |
| panel in | 200–400 ms | acquire shield, gate child actions until usable |
| panel out | 150–300 ms | disable interaction first, release shield after fade |
| popup | 200–350 ms | preserve focus order and offer reduced movement |
| stagger | 30–80 ms per item | cap total delay so primary action stays available |
| numeric reward | 300–800 ms | display committed balance, coalesce overlapping increments |
| screen change | 250–500 ms | release old input, avoid duplicate navigation |

These are starting points only. For a losing health bar move the current fill promptly, hold the ghost briefly then ease it down. On another hit start from the visible ghost. On healing reset any pending ghost loss. Handle zero capacity explicitly. Test low FPS and pause. Hiding a panel must not leave a running animation updating an invisible layout.

## Vehicle and character camera worksheet

Capture base distance, pivot height, desired composition, horizontal and vertical damping, near-plane obstruction mask, look-ahead, recenter delay and comfort options. Separate manual orbit from automatic framing. On reverse validate the target direction before recentering. On landing derive one impulse from severity and cap coincident events. Test high-frequency steering, occlusion release, teleport and reduced shake. Compare screenshots of road visibility and HUD overlap. For garage orbit pivot at the object bounds center and test the longest vehicle at the narrowest supported aspect.

## Shader and VFX selection

Use the existing compatible shader for routine surface edits. For a collectible compare emissive rim, mesh outline and HUD marker against a complex transparent shell. Evaluate silhouette at actual screen size, transparent layers and material instances. For tire smoke drive emission from verified slip and contact, not speed alone. Reset pooled trails and particles at teleport. For water compare a simple scrolling normal with reflection and refraction passes on target hardware. For foliage check vertex motion, root anchoring, distant shadow cost and alpha coverage. Capture GPU time and readability before retaining extra passes.
