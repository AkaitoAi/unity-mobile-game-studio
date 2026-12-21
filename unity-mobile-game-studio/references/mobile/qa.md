# QA, regression and stability

## Select tests by failure mode

- Pure C# unit tests for deterministic invariants. Try zero and maximum values, duplicate objective completion, insufficient funds, old save schemas and forbidden state transitions. Assert exact deltas and original data preservation on rejection.
- Edit Mode fixtures inspect serialized prefab links, assembly boundaries, IDs, persistent UnityEvent targets and scene dependencies. Use isolated fixtures and restore prior scene setup safely. Dynamic listeners require runtime verification.
- Play Mode tests start from a known test scene. Wait for observable state with bounded timeout. Assert exactly one owner, cancellation on unload, clean teardown and no unexpected logs. Run a second time to expose static leaks. Exercise domain reload configuration already in use.
- Use installed test framework only. Target specific assemblies and filters before broad runs. Check test count, XML failures, skips, Unity log and process exit together. Zero matched tests cannot pass. Never edit C# during Play Mode.
- Integration path includes startup → menu → gameplay → walk → enter RCC → drive through traffic → exit → combat → pause/resume → cutscene complete and skip → mission reward → reload. Verify Invector and ControlFreak ownership at each handoff. If existing interruptions affect the path, confirm all pause holders release independently without changing protected services. Time scale and gameplay audio remain paused while held.
- Negative path repeats transition taps, cancels at first and last frame, destroys target in a disposable fixture, retries after low memory and reloads interrupted saves. Stress dense NPCs, traffic, pooled effects and repeated restarts separately before combining. Compare matched view screenshots for clipping, overlays, focus, LOD and lighting. Record real multi-touch separately.

## Device ladder

Smoke 1–3 min, normal route 3–5 min, busy scene 5–10 min, thermal 15–30 min, memory loop 20–30 min and extended soak 30–60+ min are planning presets. Pick relevant tests. Include both clean install on disposable data and update over a known fixture. Cold launch, warm resume, app kill recovery and repeated level restart must preserve expected state. Use a fixed 3D camera path, event timestamps and capture conditions. See [performance](performance.md) and [device tools](tools.md).

## Fault isolation

1. Preserve exact build, platform, repro frequency, first bad event, scene, recent transitions, device state and correlated monotonic timestamps. Redact identifiers. Classify managed exception, native fault, OS memory kill, watchdog or [Android ANR](https://developer.android.com/topic/performance/vitals/anr). A vanished process alone cannot identify the cause.
2. Enable IL2CPP method, file and line stack information where supported in the authorized profile. Verify a controlled diagnostic stack in a test build. Preserve matching symbols, ABI and build IDs. Symbolicate native addresses with the exact unstripped libraries or UUID-matched dSYMs. Without matching trace retain unresolved status. See [Unity stack information](https://docs.unity3d.com/6000.0/Documentation/ScriptReference/Il2CppStacktraceInformation.html).
3. For null or destroyed references inspect scene wiring, child collider owner, object lifetime and delayed callbacks. For index exceptions test negative, Count and empty random selection. For collection mutation remove backwards or defer. For recursion trace event feedback cycles. For disposed resources match ownership to release and finish jobs first. Avoid blanket catches and retry loops.
4. On ANR collect authorized traces near the failure. Examine main thread lock owner, synchronous I/O, waits on tasks needing main thread, JNI calls, scene activation and blocked rendering. Trace cross-thread dependency to the producer. Slice expensive work or move pure data work off-thread and return Unity API calls to main. Cancel on owner teardown and reject obsolete completions. Avoid adding sleeps.
5. For memory growth compare settled snapshots and root chains. Inspect static delegates, unbounded pools, duplicate persistent managers, native containers, textures and unmanaged handles. Distinguish resident high-water marks from live object growth. Confirm the change by identical loop duration and count.
6. Retest exact failure and adjacent routes. Keep development instrumentation scoped. No hot path log spam or errors for normal events. A clean short session cannot close an intermittent crash without diagnostic evidence.

## Test ledger

Record ID, severity, build, preconditions, exact steps and interruption point, expected invariant, observed outcome, repetitions, device, evidence path, owner and next action. Use PASS, FAIL, PARTIAL, BLOCKED, NOT RUN or NOT APPLICABLE per scenario. Implementation stays Unverified until Unity Play Mode or device evidence. Record compilation separately. Keep one repeatable regression for every significant confirmed defect.
