# C# engineering and mobile hot paths

## Write for ownership

Preserve the established style. Otherwise use a project namespace and feature suffix, PascalCase types, methods, public properties, constants and events, camelCase private serialized fields and locals, meaningful boolean predicates and I-prefixed interfaces. Place constants, authored inputs, runtime state, public properties, events, lifecycle, operations, private helpers and handlers in readable order. No code comments. Explain contracts outside code. Split a class when two independent reasons to change compete. Avoid a UtilityManager or empty abstraction layers.

Keep serialized references private and expose a narrow operation. Use Unity object equality, including for destroyed references. Resolve a child-collider hit via TryGetComponent or GetComponentInParent once per interaction. Check bounds including negative indices, reject empty random candidate sets, remove in reverse or compact into a second buffer. Never swallow unexpected exceptions. Distinguish a valid rejected action from configuration failure.

### Serialization changes

Record current effective field values for base prefabs, nested instances and scene overrides. Use FormerlySerializedAs with the exact old field name for a compatible rename. Type conversions, method-name UnityEvents and animation property paths need their own migration. Verify reopened instances, missing scripts and persistent listeners before removing compatibility support. Inline serializable objects may lose reference identity. Use SerializeReference only when null, shared managed references within a host, cycles or polymorphism justify it. For cross-host authored sharing prefer a ScriptableObject. Store dictionaries through validated serialized records and rebuild the index once, reporting duplicate keys. Do not mutate shared data as per-player save state. See [serialization rules](https://docs.unity3d.com/6000.0/Documentation/Manual/script-serialization-rules.html).

## Allocate deliberately

| Work | Choice | Trap and measurement |
|---|---|---|
| Fixed slots | Array, O(1) indexing | Verify bounds and cost of copying large structs |
| Dense iterations | Pre-sized List, amortized O(1) append | Mid-list remove shifts O(n). Swap-remove only with unordered stable-ID mapping |
| ID lookup or membership | Dictionary or HashSet, average O(1) | Reserve expected capacity. Validate equality and collision-heavy inputs |
| Pending actions | Queue FIFO, stack for undo | Set explicit overflow policy. Clear retained references |
| Frame history | Fixed ring buffer | Track valid sample count. Wrap index only with nonzero capacity |
| Earliest scheduled work | Binary heap O(log n) push/pop | Verify runtime API availability. Tie-break by stable sequence ID |
| Nearest target | O(n) minimum squared distance | Avoid O(n log n) full sort. Filter invalid candidates first |
| Large neighborhood | Spatial grid | Worst case O(n²) in one cell. Test moving clusters |
| Batch simulation | Native containers and Jobs where installed | Schedule independent data, chain dependencies and dispose after final consumer |

Compare representative warm frames, GC.Alloc call stacks, retained bytes and high percentiles. Profile a real device separately from Editor diagnostics. Aim for zero avoidable managed allocations in steady hot paths. Reproduce before optimizing. A one-time setup allocation can be cheaper than an idle pool.

A common expensive selection inside Update is

```csharp
var best = candidates.OrderBy(x => (x.position - origin).sqrMagnitude).First();
```

For a list of transforms with a meaningful order, a first-wins scan handles empty and destroyed entries without a sort or closure.

```csharp
Transform best = null;
float distance = float.PositiveInfinity;
for (int i = 0; i < candidates.Count; i++)
{
    Transform candidate = candidates[i];
    if (candidate == null) continue;
    float squared = (candidate.position - origin).sqrMagnitude;
    if (squared >= distance) continue;
    distance = squared;
    best = candidate;
}
```

Avoid boxing through object parameters, struct-to-interface conversions and non-generic iteration. Inspect delegates and captured locals before caching them. Unsubscribe with the same delegate instance. Reuse bounded buffers where appropriate. A full nonallocating hit buffer may truncate results, so verify a dense overlap and define a retry or safe fallback. Update text only when the displayed value changes. Audit string formatting, LINQ, iterator creation, repeatedly returned array properties, coroutine state machines, material instancing and persistent UnityEvent overhead in call stacks. Do not replace clear cold-path code based on grep alone. See [Unity allocation guidance](https://docs.unity3d.com/6000.0/Documentation/Manual/performance-garbage-collection-best-practices.html).

## Lifetimes and async

Wire authored values first. Cache once in Awake, bind and resync in OnEnable, release subscriptions, leases, coroutines, Invoke and outstanding work on disable. Link DOTween to its owner or kill on destruction. For reused objects also stop incompatible work on release. With domain reload disabled, initialize owned static state at the documented subsystem entry point and explicitly clear static listeners. Verify two Play sessions, additive scene unload and recycled objects.

Use coroutines for frame sequencing with explicit owner cancellation. Use Task for supported I/O with cancellation passed through to the producer. Use Unity Awaitable or existing UniTask only when the installed API supports the operation. Never wait synchronously on the main thread. Avoid async void except a guarded event boundary. Capture a request generation, cancel stale work and check validity after every await. Return to Unity's main thread before touching objects. A cancellation request does not guarantee the producer stopped. Release resources in finally and keep errors observable. Reusing a pooled Awaitable across multiple awaiters is unsafe. See [Unity async guidance](https://docs.unity3d.com/6000.0/Documentation/Manual/async-await-support.html).

Evaluate Burst and Jobs only when compatible packages exist and the bottleneck is parallelizable. Compare total gather, schedule, synchronization, copy and apply time to the original loop. Remove managed object access from jobs. Dispose allocated containers on all exit paths after completing dependencies. Never block per item to retrieve results. Keep the original simpler path if scheduling and packing dominate. DOTS migration is an architectural decision requiring explicit approval.
