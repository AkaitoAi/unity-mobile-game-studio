# Pattern selection for mobile games

Identify the state owner first. Write one concrete problem a simpler direct call or serialized value cannot solve. Select the smallest matching row. Never introduce all rows as infrastructure. Instrument the example failure before changing architecture and compare equivalent loads on target hardware.

| Pattern | Use and Unity example | Avoid when | Mobile cost and decisive test |
|---|---|---|---|
| Finite state machine | Gate vehicle entry through on-foot, entering and seated states | Two independent toggles can coexist | Enum dispatch is small. Reject exit while entering and test interruption |
| Hierarchical FSM | Share a damage response across grounded sub-states | One state needs a local condition | Nested exit order is subtle. Test death during vault |
| Observer | Health owner emits changed values to HUD and audio after committing | Recipient must approve a mutation | Delegate churn on bind. Toggle pooled UI 100 times and count callbacks |
| Strategy | Inject racing-line or pursuit steering into one motor | Only top speed differs | Avoid per-tick construction. Swap at rest and verify traction state |
| Factory | Build an NPC with its faction and target configured before activation | Prefab defaults suffice | Instantiation spikes. Measure first wave separately from warm pool |
| Object pool | Recycle frequent impact effects after measured churn | Rare large assets waste resident memory | Set a retention cap and clear callbacks, particles and trails. Check peak memory |
| Command | Queue discrete actions with tick IDs for replay | Continuous raw movement needs no history | Bound queue. Verify held input is discarded on context switch |
| Facade | Expose one enter-seat operation across camera and input owners | It only adds forwarding layers | Extra state can drift. Simulate failed seat reservation |
| Adapter | Map RCC speed units to HUD contract at one boundary | Existing API already matches | Cache references. Test mph versus km/h with a known value |
| Repository | Hide versioned save decoding behind Load and Save | Data lives only within one scene | Disk latency and temporary buffers. Test truncated and future saves |
| Manual dependency injection | Construct a score calculator with rules and wire its view via Inspector | Service locator would hide a dependency | Prefer explicit startup validation. Disable the view before initialization |
| Model View Presenter | Garage presenter binds selected vehicle model to multiple widgets | A single static label needs no orchestration | Unbind listeners. Reopen and count selection notifications |
| Singleton | A proven process-wide device bridge requires one owner | Scene-specific or replaceable state | Static retention. Test additive load and reload-disabled Play Mode twice |
| Decorator | Stack temporary shield and resistance rules around damage | One multiplier field suffices | Wrapper allocations and order. Test expiry after stacked bonuses |
| Flyweight | Share immutable ScriptableObject weapon definitions across instances | Mutable ammo belongs to one weapon | Shared asset keeps dependencies alive. Fire one gun and inspect its twin |
| Builder | Stage a seeded encounter from validated spawn constraints | A constructor is clear | Discard scratch state between builds. Confirm identical seeds |
| Chain of Responsibility | Sequential interaction gates return first failure and reason | All failures must be collected | Linear checks. Put cheap gates first and verify priority on ties |
| Mediator | Coordinate tutorial, input and navigation through a scoped flow owner | One caller owns both sides | Avoid a global hub. Cancel midway and inspect subscriptions |
| Composite | Evaluate nested all-of and any-of objectives | A flat count suffices | Bound recursion and reject cycles. Test empty group semantics |
| Proxy | Resolve expensive preview assets only when a garage card becomes visible | Data is already cheap and resident | Async retention. Recycle the card before the load finishes |
| Template Method | Fixed validated import pipeline calls asset-specific processing | Variants differ in unrelated steps | Deep inheritance complicates initialization. Test one failed import cleanup |
| Null Object | Inject silent diagnostic sink into optional plain C# telemetry-free debug path | A required dependency is missing | Reuse stateless object. Ensure required storage still fails visibly |
| Specification | Reuse an unlock predicate in UI and authoritative equip logic | One local comparison suffices | Avoid building expression graphs per frame. Verify threshold equality |
| Blackboard | Per-agent memory stores target, observation time and confidence | One local variable suffices | Per-agent memory scales with count. Invalidate expired targets on pooling |
| Memento | Snapshot a puzzle move for bounded undo | Reversible delta is much smaller | Cap history and deep-copy mutable values. Undo after editing source |
| Dirty Flag | Recompute inventory totals after mutation at next read | Values change every read | Invalidation complexity. Test load, remove and bulk replace |
| Double Buffer | Read stable traffic positions while producing a new simulation step | In-place updates are independent | Twice the storage. Swap only after writers finish and reverse iteration order |
| Spatial Partition | Query nearby pedestrians through a uniform grid | Tiny populations fit a linear pass | Update membership on movement and despawn. Compare border queries with brute force |
| State stack | Push a modal over a garage and restore focus from the surviving top | Parallel overlays have independent ownership | Bound depth, clear destroyed references and test interrupted Back |
| Event channel | A shared authored checkpoint notification reaches unrelated HUD and audio listeners | A caller needs a synchronous result or order matters | Balance registration per lifetime. Reopen the scene and assert one response per owner |
| Type Object | Configure enemy archetypes as authored data consumed by one controller | Variants require incompatible lifecycles | Shared references can load large assets. Validate IDs and missing definitions |

## Combining patterns without losing ownership

For a mission requiring three unique checkpoints, let one instance own visited IDs. Feed validated enter events into that instance. An Observer can animate progress. A completion command can cross a persistence boundary with a stable mission-run ID if retries are possible. Keep the eligibility check in the mission owner. Neither the button nor the HUD grants progress. If the only input is a local trigger and the only consumer a label, one direct call and a render method are enough.

For a race field of 24 cars, compare a linear proximity pass against maintaining the grid under representative lane changes. Count grid updates, candidates and actual hits. Dense intersections may still approach quadratic work. Choose based on the busiest representative frame and retained bytes, not average asymptotics alone.

