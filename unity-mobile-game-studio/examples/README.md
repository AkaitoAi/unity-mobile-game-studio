# Executable reference kit

These isolated examples demonstrate ownership and interruption handling. Adapt the relevant piece to the current architecture. Keep Tests.cs outside Assets. Never add a second manager to a production project. For dependencies, select the connected sample below and compile against the target project's own references before entering Play Mode.

## Run the pure logic checks

In a disposable directory with a .NET SDK, use the following commands from this examples folder. Choose a new output directory. The commands below use PowerShell.

```powershell
$target = Join-Path ([IO.Path]::GetTempPath()) ([Guid]::NewGuid().ToString())
dotnet new console --no-restore --output $target
if ($LASTEXITCODE -ne 0) { throw "Console creation failed" }
Copy-Item -LiteralPath Rules.cs,InputContexts.cs,Tuning.cs -Destination $target
Copy-Item -LiteralPath Tests.cs -Destination (Join-Path $target Program.cs) -Force
dotnet run --project $target
```

The generated console Program.cs is replaced only in the new disposable directory. Expected output is “Passed 27”. Alternatively compile Rules.cs, Tuning.cs, InputContexts.cs and Tests.cs with an available C# 7.3+ compiler and compatible framework. Tests exercise interruption, duplicate checkpoints, lethal damage, duplicate disposal, bounded pooling, save migration and stale async completion. Unity behaviour requires separate tests.

## Vertical slice for a two-checkpoint mission

1. In a disposable test scene use Rules.cs, MissionDefinition.cs, CheckpointRun.cs, CheckpointInteraction.cs, CompletionPresenter.cs and PanelFade.cs. Match the project's runtime assembly. Wait for a clean Unity compile.
2. Create a Checkpoint Mission asset via Create → Studio. Add unique case-sensitive IDs A and B. Assign it to one active CheckpointRun. Reuse this asset for two independent runs to verify isolated mutable progress.
3. Place two CheckpointInteraction objects six units apart, radius two. Set IDs, link the same run and player transform. Bind each interaction through the existing interaction selector or two test buttons calling Interact. Eligibility here is distance only. In production apply existing obstruction, input, pause and state gates before invocation.
4. Add PanelFade to an always-active UI panel with CanvasGroup, initially hidden. Bind a close button to Show(false). Put CompletionPresenter on a separate active object. Assign the run and panel. Keep run and panel active throughout the presenter's lifetime. Do not call Show before the panel's Awake.
5. From outside both circles, press each button and expect no change. Inside B press B twice. Remaining must be one. Visit A. The panel should open once and accept input only when fully visible. Test closing midway, reversing, pause and scene restart. Re-enabling the presenter resynchronizes from mission completion and redisplays a completed result. Track separate dismissal state if UX requires persistence.
6. Unassign a required reference in the test scene to verify the diagnostic, then restore it. Test duplicate authoring IDs separately. The example rejects invalid definitions with an exception. Production tooling should catch those at authoring time. A mission completion notification is transient. Persist any important claim by stable run ID before rendering it.

## Additional contracts

- **Seat** is represented by the Seat class in Rules.cs. Reserve an available seat externally before Entering. Commit Driving after the actual animation handoff. Reject direct OnFoot → Driving. A rollback from Entering returns to OnFoot. The physical exit resolver must validate the exit before requesting OnFoot from Driving.
- **Health** receives positive integer damage. A lethal hit clamps to zero and emits a single changed value. A HUD subscribes on enable, reads Current immediately and unsubscribes on disable. Resolve armor or invulnerability through the existing combat rules before damage.
- **PauseClock and PauseHolds** require a single active main-thread owner with nonthrowing synchronous application. Initialize before clients and outlive all leases. Each caller keeps its IDisposable until close or disable, then disposes once and clears its field. SetBase changes the intended clock during a hold without unpausing. Test base 0.5, acquire twice, request base 1, release in reverse order and verify zero time and paused audio until final release, then base 1. Inspect sources with ignoreListenerPause and all external clock writers. Route them through existing ownership where authorized.
- **Pool<T>** uses a hard concurrency limit, a factory for new distinct plain objects and a nonthrowing reset. Require stable equality and hash codes. Reject double returns. Do not retain a borrowed object after return. For Unity objects use the existing lifecycle-aware pool instead and explicitly clear listeners and effects.
- **Progress.Upgrade** models a v1 single linear track with one-based next level changing to a v2 count of completed levels. Validate required fields before constructing the model. Upgrade a copy, serialize and read back, then use the existing atomic save mechanism. Preserve the original on unknown schema or corruption. Do not infer a track from a branching progression.
- **LatestRequest** allows only the newest request to publish a managed value. Start and cancel on the Unity main thread with its synchronization context. Call Cancel on disable. Await the returned Task and observe producer faults. Pass cancellation into cooperative I/O. A stale producer may finish. Use resource-specific disposal for loaded handles or native buffers. The example accepts managed values without release requirements.

Review the [engineering guide](../references/engineering/architecture.md) before integrating. No scene, device or Play Mode verification is implied by the pure tests.
Optional Editor/MissionInspector.cs belongs only in an editor assembly referencing the mission runtime. Select the mission asset, validate once with valid IDs and once with duplicates. The button builds a disposable model and never writes to the asset.



## Tuning, input, tooling and runtime checks

- In a sandbox use Tuning.cs with SpeedProfile.cs. Create a Speed Profile asset and call Create once per motor. Feed the resulting instance scaled motor delta and a held flag once per motor tick. Consume Current as a speed target in the existing motor. Never introduce a second transform writer. Compare two motors sharing the asset, brake midway through acceleration and switch to linear only for comparison. This template uses equal acceleration and braking duration.
- Preferences accepts normalized gain settings and announces only changes. Bind the view to Gain on enable, call TrySet from the slider and persist the final value through existing settings on commit. Preserve mute separately if the mixer uses decibels.
- InputContexts handles a base walk/drive state plus temporary modal leases. Assign one adapter to Changed and apply Current on bind. Flush the previous action map’s held values and require a fresh press. Dispose a modal claim when its owner closes or disables. Handlers must be nonthrowing and avoid reentrant mutations.
- MissionWindow.cs is a read-only EditorWindow counterpart to MissionInspector.cs. Open Tools → Studio → Mission Check, select the asset and run Check IDs after editing data. Keep both in an editor-only assembly.
- In an isolated Play Mode scene add Checks/PanelSmoke.cs to a separate active harness object, assign the active fade component, and set timeout longer than both configured durations. Enter Play Mode with no competing presenter. Inspect Passed through the debugger after settling. It must be true with no exception. Repeat under paused gameplay. This coroutine fixture requires no extra package. Exclude it from builds.
