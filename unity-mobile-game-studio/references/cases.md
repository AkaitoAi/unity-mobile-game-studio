# Diagnostic casebook

These are worked hypotheses, not reports from the user's projects. Run the discriminating check before selecting a change. For each close the loop with a failing control and a passing repeat. See [workflow](work.md) and [QA](mobile/qa.md).

| Failure | First discriminating evidence | Corrective direction when confirmed | Regression |
|---|---|---|---|
| RCC flips on curb | Compare visual and physical wheel centers, collider travel, body scale and center of mass in local coordinates against the last stable variant | Repair collider or overridden suspension profile before any stabilizer. Never freeze arbitrary rotation | same curve at three speeds, braking, curb and landing |
| Invector loses control | Compare input action value at rig and controller plus Camera.main, locks and raycasts after exit | Restore the missing handoff, keep tagged camera enabled | blocked door, reverse transition, skip and pause |
| Player sticks on slopes | Compare contact normal against controller slope limit, ground mask and edge width | Correct collider step or surface layers before motor changes | step up, edge descent, angled wall and jump |
| NPC spikes | Plot path requests per frame against recent destination changes and pending state | Gate redundant requests and stagger independent agents | moving target, congested path and despawn |
| Traffic stalls | Trace lane connectivity and downstream capacity first. Separate circular waits from missing links | Correct Gley connection or intersection occupancy release | peak density, stalled car recovery, scene reload |
| Button silent | Inspect topmost raycast, parent groups, disabled state, handler target and active input module | Release hidden blocker in both cancel and close handlers | rapid reopen, overlay, Back and resume |
| Clock remains paused | Record acquired token and release owner across disable and late callbacks | Release only the exact owned lease on every terminal path | nested menu and external interruption, non-unit base speed |
| Camera pops through wall | Compare near-plane corners against a thin obstacle while rotating | Tune supported collision radius, obstruction mask and return damping | low ceiling, corner, reverse and narrow alley |
| Load memory doubles | Compare snapshots before, during activation and after two transitions | Remove actual retained handle or unnecessary overlap, preserve dependencies | repeat cycles and check retained object count |
| Double completion reward | Trace callback count, saved claim key and scene reload | Commit stable claim with balance once at owner | replay callback, crash window and resume |
| Feet slide | Compare clip travel per second against motor speed and root motion authority | Align blend sample speed and import settings, preserve hit timing | turn, stop, slopes, low frame rate |
| City FPS collapses | Compare CPU/GPU plus a controlled render scale change on the same view | If fill-bound reduce measured overdraw. If scripts dominate inspect AI schedule | representative hot route with matched heat and traffic |
| Android build fails | Find earliest meaningful tool error before wrapper failure | Reconcile game-side template or configuration against installed toolchain | rebuild same profile, inspect package and launch |
| Update loses saves | Compare identifier, slot keys, filename and old serialized field values | Preserve keys and migrate on a copy with approval | install old, save, update in place, reload twice |
| Restart memory climbs | Compare retained instances and subscriber roots after warm-up and repeated restarts | Disconnect subscriber at symmetric lifetime boundary | pool reuse and repeated scene changes |
| Cutscene skip locks actor | Compare normal terminal event with skip immediately before the same signal | Factor shared idempotent outcome and cleanup | skip first/last frame, cancellation and completion |

## Worked decision trace

A garage button plays audio twice but grants one car. Check actual grant records, then count pointer dispatch, listeners and audio events separately. If there is one pointer, one serialized handler and an additional listener after each menu visit, inspect OnEnable and OnDisable symmetry. A debounce would conceal the duplicate registration. Choose one binding convention, preserve intended designer listeners, then repeat ten visits and one deliberate double tap. Verify click count, reward ledger and cancellation during close. If dispatch itself duplicates, inspect active input modules before editing a listener.
