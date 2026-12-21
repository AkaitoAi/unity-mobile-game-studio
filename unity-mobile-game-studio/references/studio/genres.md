# Genre profiles

Pick one primary loop and add secondary modules only at explicit handoffs. Apply [mission and balance](design.md), [control](motion.md), [simulation](world.md) and [feedback](feel.md) tests to the selected row. Vary one demand at a time, capture actual phone footage and verify the player can explain success and failure.

| Genre | Player promise and system boundary | Control, presentation and decisive test |
|---|---|---|
| Open world action | Choose destination, traverse, resolve, change world fact. Separate streamed location from persistent mission identity | Landmark-led chase view and context prompts. Cross two cell boundaries during pursuit then restart without losing objective or duplicating actors |
| City crime adventure | Choose approach, evade witnesses, escape and face consequences. Separate faction memory and wanted state | Original districts with distinct silhouettes and radio cues. Swap cars unseen and verify search uses last evidence |
| Third-person action | Read range, commit, recover. Motor owns displacement across animation and combat | Shoulder camera, reach indicator and buffered action. Dodge into a wall during lock-on and check view and immunity |
| Driving | Read road, choose line and stop accurately. Coordinate RCC and input context | Speed look-ahead, engine load and road-edge contrast. Compare stopping distance at several frame rates |
| Racing | Learn braking markers, corner exit and overtaking. Track ordered gates and route progress | Chase camera, lap delta, shift sound. Test reverse gate, shortcut, respawn, photo finish and AI recovery |
| Car simulation | Manage gears, grip and precision. Preserve vehicle-specific torque, brake and surface profiles | Cockpit or orbit with legible instruments. Compare uphill start, neutral rev, low-grip transition and return to tarmac |
| Police | Identify, pursue, contain and resolve. Dispatch owns escalation and target continuity | Readable threats and directional dispatch cues. Verify roadblock fairness, pedestrian clearance and pursuit lost across tunnels |
| Shooting | Acquire, aim, fire, reposition. Separate recoil, aim and confirmed damage | Thumb aim, guarded assistance, impact sounds. Test muzzle behind cover, reload interrupt and unseen target exclusion |
| Vehicle simulation | Select attachment, align, operate and secure. Gate hydraulics or payload by actual conditions | Precision control and tool camera. Test wrong attachment, overload and safe release |
| City simulation | Plan services, build, observe bottleneck, adapt. Budget updates spatially | Zoomable layers, demand map, warnings. Verify peak load and save while paused |
| Hypercasual | One gesture, immediate readable result, quick retry | One-thumb view, silhouette and clear impact. Test first attempt without instructions |
| Hybrid casual | Short dexterity loop funds a meaningful choice | Separate run and upgrade UI. Verify weak builds can recover |
| Puzzle | Read constraints, try, undo and infer rule | Snap, contrast, optional hints. Validate solvability and restore after undo |
| Tycoon | Invest, see throughput, relieve bottleneck | Zoom and readable rates. Check long queues and unaffordable upgrades |
| Idle | Allocate, return, collect bounded progress | Show elapsed breakdown. Test clock rollback and duplicate resume |
| Horror | Anticipate, discover, escape and decompress | Restrained light, captions and spatial cues. Verify muted warning and fair escape |
| Survival | Scout, gather, craft and survive resource pressure | Legible meters. Test empty inventory and recovery from depleted area |
| Fighting | Read tell, defend, punish and reset | Stable framing, distinct hit response. Compare timing at varied FPS |
| Adventure | Discover clue, use tool, open route | Visible affordances. Verify backtracking and missed clue recovery |
| Platformer | Read gap, launch, steer and land | Stable vertical framing, jump buffer. Test last-edge press and low ceiling |
| Parking | Approach, align and hold within bay | Reverse view, clearance markers. Reject partial overlap and rolling pass |
| Off-road | Read terrain, choose line and regain grip | Horizon stability, wheel response. Verify diagonal articulation and rollover recovery |
| Truck | Plan wide turn, protect cargo, deliver | Mirrors or helper view. Test trailer sweep and heavy braking |
| Bus | Approach stop, board safely, maintain timetable | Door and curb view. Test departure lock, missed stop and congestion |
| Strategy | Scout, allocate, command and counter | Hierarchical selection. Test stale selection and fog of war |
| Tower defense | Place, assess wave, upgrade | Range rings and enemy tells. Reject blocked routes before spending |
| Card | Read hand, pay cost, resolve ordered effects | Large inspect mode. Test simultaneous effects and empty deck |
| Sports | Position, commit and recover possession | Follow purpose of play. Verify ownership change at scoring boundary |
| Endless runner | Anticipate lane, commit, chain | Stable lead view. Validate generated reachability at maximum speed |
| Arcade | Learn pattern, score and retry | Distinct danger and score cues. Test escalation and quick restart |
| Educational | Attempt, receive useful explanation, retry | Accessible instructions. Separate concept mistakes from touch errors |
| Physics puzzle | Predict, manipulate, observe and reset | Show forces clearly. Replay resting and near-tipping states |
| Sandbox | Place, simulate, edit and restore | Tool preview and undo. Stress object budget and save consistency |
| RPG | Choose build, explore and progress | Inspectable effects. Verify respec, inventory overflow and branch restoration |

## 2D production variant

Keep 2D colliders, query masks and rigidbodies in the same physics world. Inspect pixels per unit, pivots, sorting layers, sprite order, atlas padding and camera framing before changing motor code. For tilemaps check seams, one-way surfaces, composite shape updates and edge contact. Evaluate pixel snapping with actual render scale and avoid snapping physics transforms. Give parallax bands controlled offsets and test camera reversals for jitter. Check sprite animation pivot stability, overlapping alpha, 2D light coverage and phone fill rate.
