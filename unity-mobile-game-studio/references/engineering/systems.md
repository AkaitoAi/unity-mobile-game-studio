# Gameplay system contracts and failure probes

Read one row when extending an existing system. Find its actual scene instance, runtime owner and public commands first. Confirm every state mutation, including callbacks on disabled objects. The following are responsibilities, not instructions to add managers. For each row run its failure probe after a nominal path. Capture the first diverging transition.

## Common systems

| Responsibility | Implementation contract | Failure probe |
|---|---|---|
| Bootstrap | Initialize dependencies in explicit order and publish ready once per lifetime | Enter from a test scene, then load another bootstrap additively |
| Game flow | One transition token owns entry, completion and cancellation | Request restart and win on the same frame |
| Scene loading | Submit to existing async loader. Hold input until activation and binding finish | Return to menu mid-load and deliver old completion |
| Pause | Dispose only the caller’s lease. Restore the latest requested base clock | Hold manually then interrupt with another cause |
| Save | Snapshot coherent state, validate schema and preserve previous good copy | Simulate truncated candidate and unknown version |
| Settings | Validate range, apply once, persist changed values at a safe event | Reset twice and relaunch |
| Audio | Route emitters to existing buses. Clear pooled clip and spatial state | Reuse an outdoor emitter indoors after pause |
| Input | One gameplay context under ordered temporary overlays | Close overlays out of order with throttle held |
| Camera | Transfer follow target while preserving enabled main Camera | Destroy seat during transition and verify mask |
| Inventory | Stable item IDs, stack bounds and atomic transfer | Transfer to a full target with no source loss |
| Missions | Unique run ID and one objective owner | Duplicate trigger after checkpoint restore |
| Economy | Validate balance and checked arithmetic before committing a delta | Negative costs, overflow, repeated confirmations |
| Rewards | Commit source claim and result together | Interrupt after commit and replay the same ID |
| Unlocks | Compute eligibility from authoritative progress | Refresh UI during threshold crossing |
| Achievements | Separate cumulative tracking from presentation | Reload a completed milestone without regranting |
| Tutorial | Track demonstrated actions using gameplay events | Skip, replay, switch input device during hint |
| Spawn | Validate clearance, orientation and navigation before activation | Block every candidate and verify safe deferral |
| Pooling | Initialize before activation, unregister and reset on release | Double return and exhausted capacity |
| Damage | Validate contact ID, team and immunity before dispatch | Two colliders report one attack window |
| Health | Clamp once and notify only after mutation | Lethal overkill then a late damage event |
| Interaction | Rank eligible targets with deterministic ties and recheck on commit | Target despawns between prompt and tap |
| Dialogue | Persist stable node ID and choice effects | Resume after a one-shot consequence |
| Localization | Resolve stable keys and localized placeholders on refresh | Switch language with a popup open |
| Notifications | Bound queues and coalesce duplicates by source | Rapid pickups then scene change |
| Quality | Respect user override and hysteresis between measured tiers | Alternate heavy and light scenes repeatedly |
| Debugging | Gate diagnostics to development and bound collected samples | Verify no runtime listeners in production |

## Specialized systems

| Feature | State and extension | Boundary test |
|---|---|---|
| Crafting | Reserve recipe inputs, preflight capacity and commit output atomically | Inventory fills before confirmation |
| Equipment | Keep slot ID and item instance authoritative, derive stats | Swap twice and verify modifiers do not accumulate |
| Skill trees | Validate prerequisite graph for cycles, store learned node IDs | Respec a parent with active children |
| Abilities | Separate authored costs from per-actor cooldown clocks | Interrupt cast before and after resource commit |
| Buffs/debuffs | Key stacks by source, define renewal and maximum stacks | Expire one of two identical bonuses |
| Status effects | Track expiry, immunity and periodic ticks on the intended clock | Pause across a periodic damage boundary |
| Companion AI | Gate follow and combat through owner commands and valid paths | Target enters an inaccessible vehicle |
| Weather | Blend visual and audio profiles through one transition phase | Switch quality midway through rain |
| Day/night | Drive lights, probes and ambience from one cyclic time value | Wrap midnight while restoring save |
| Destruction | Authoritative intact/broken state with capped presentation debris | Reload after object has broken |
| Vehicle customization | Persist part IDs, derive handling once on equip | Preview then cancel and compare base torque |
| Character customization | Validate rig, slots and attachments before applying | Replace outfit while carrying an item |
| Garage | Maintain preview state separately from committed selection | Close during async vehicle load |
| In-game shop | Validate item, balance and capacity before one inventory transaction | Double tap with funds for one purchase |
| Map and minimap | Convert world to map coordinates using explicit origin, axes and scale | Rotate player near each boundary |
| Checkpoints | Store validated pose and mission milestone, separately from transient feedback | Respawn at a newly obstructed pose |
| Racing opponents | Combine racing line, speed targets and local avoidance | Block apex and observe recovery without teleport |
| Procedural spawning | Scope deterministic seed per region, cap retries | Change traversal order and compare region contents |
| World streaming | Reference-count region needs and stagger activation | Reverse direction during pending unload |
| Resource management | Store amounts in consistent units and bound generation by capacity | Resume after long absence and clock reversal |
| Construction | Preview grid footprint, verify collision and reserve before placement | Two overlapping requests in one tick |
| Replay | Version events with tick, seed and correction snapshots | Seek after a physics divergence and verify correction |

## Integration exercise

For an inventory recipe yielding a vehicle part, first take a model snapshot. Compute post-consumption slots before checking whether the output fits. Reject negative counts and checked arithmetic overflow. At commit recheck the model revision and write one transaction containing inventory deltas and the source operation ID. Recompute equipment only when equipped. Publish presentation after durable success. Reject repeated transaction IDs and refresh stale previews on failure. Test exact capacity, two fingers on confirm, loading during save and restart after durable write before feedback. A presentation animation must never own item creation.
