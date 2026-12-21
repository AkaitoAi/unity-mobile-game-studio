# Mobile CLI

Start with the [assessment ledger](audit.md), [device budget and route design](benchmarks.md), [optimization probes](performance.md), [platform checks](platforms.md), [delivery and test execution](delivery.md) or [stability triage](qa.md) as appropriate.

Run Python 3.10+ against [mobile.py](../../scripts/mobile/mobile.py) from the skill root. Use python or py on Windows. JSON stdout, nonzero exit on errors. Use trusted binaries and local files. Store raw captures and logs privately outside the project, redact sensitive content and report only relevant evidence. Run python -B scripts/mobile/test_mobile.py for fixture tests.

## Device

Use only during authorized game testing. See [ADB](https://developer.android.com/tools/adb). Resolve the Editor's Android module SDK/platform-tools if PATH, ANDROID_HOME or ANDROID_SDK_ROOT do not select the correct binary. Pass --adb with the full executable path. Select the confirmed serial if several devices appear. Never unlock a device or confirm USB trust on the user's behalf.

    python scripts/mobile/mobile.py devices
    python scripts/mobile/mobile.py specs --serial SERIAL
    python scripts/mobile/mobile.py memory com.example.game --serial SERIAL
    python scripts/mobile/mobile.py logs com.example.game --serial SERIAL
    python scripts/mobile/mobile.py shot com.example.game view.png --serial SERIAL
    python scripts/mobile/mobile.py record com.example.game route.h264 --seconds 10 --serial SERIAL
    python scripts/mobile/mobile.py sample com.example.game --seconds 30 --serial SERIAL

Sample is an experimental read-only Android probe for a single unambiguous game SurfaceView. It polls the legacy SurfaceFlinger latency ring, requires overlap and subtracts consecutive actual-present nanosecond timestamps. It cannot certify device support or measure CPU, GPU or touch latency. Verify on the specific OS with Perfetto. Reject runs with interruptions, stale surfaces, gaps, unstable focus or observer overhead. The first interval crosses the start boundary. Record the returned wall_s and compare against interval sum. Add a conditions object as below using a matching planned duration. Unsupported devices must use a verified presentation trace instead. Device specs include best-effort battery, thermal, GLES and active mode lines. Missing values mean unavailable.

Memory returns raw process diagnostics. Logs require a single running PID and omit prior crashes. Capture checks foreground at both ends, cannot detect interruptions in between or notification overlays. Use only a controlled test display. Files use exclusive creation. Recording requires supported screenrecord H264 streaming, has no audio and buffers up to 30 seconds. Inspect output before using. For gameplay input inspect current screen and resolution before each command. Use adb -s SERIAL shell input tap X Y or swipe with measured coordinates and duration on confirmed game screens. Stop on external app, unexpected dialog or lost focus. Never replay stale coordinates blindly. Single-pointer scripts cannot certify multi-touch.

## Benchmark

    python scripts/mobile/mobile.py compare before.json after.json

Optional matching metrics include load_ms, managed_mb, native_mb, pss_mb, batches, setpass, triangles and battery_drop_pct. The slowest-percent FPS is 1000 divided by the mean of the slowest ceil(N/100) intervals, available for N ≥ 100. Inspect flags before reporting. A 5% sample-window warning is a diagnostic only. Capture source and overhead must be validated regardless of flags.

One JSON per run. Replace illustrative tiny samples with full ordered present intervals in milliseconds. Include all conditions except the intervention, even optional keys must match. Record the intervention and build identity outside conditions. Check sample coverage against duration manually. CPU and GPU fields are optional matched summaries. FPS uses total frames over total time. Tail percentiles use nearest rank. Delta equals after minus before. Report each repeated run, sampling gaps and uncertainty.

    {"conditions":{"device":"test handset","scenario":"city route","quality":"medium","duration_s":0.06,"profile":"qa","source":"present","resolution":"1280x720"},"frame_ms":[20,21,19],"cpu_ms":12,"gpu_ms":14,"peak_mb":512,"gc_bytes_frame":0}

## Compiler and artifact

Run python scripts/mobile/mobile.py prebuild PROJECT NEW_OUTPUT --min-bytes ESTIMATE with an estimated byte requirement. Exit 3 indicates findings. Only default scene list, scene metadata presence, essential paths and output space are probed. Verify active profile overrides, package scenes and build flags in Unity. PowerShell callers can replace python scripts/mobile/mobile.py with ./scripts/mobile/Invoke-Mobile.ps1 and pass the same arguments.

    python scripts/mobile/mobile.py artifact game.apk
    python scripts/mobile/mobile.py nunit test-results.xml
    python scripts/mobile/mobile.py compile PROJECT UNITY_RSP CSC --host DOTNET
    python scripts/mobile/mobile.py compile PROJECT UNITY_RSP CSC --host DOTNET --execute

NUnit takes trusted UTF-8 NUnit 3 test-run XML. Exit 3 for failed, skipped, absent or inconsistent results. An all-pass file does not establish intended filter coverage. Check names, process exit and Editor logs.

Artifact inspects APK, AAB or IPA central directory metadata and digest only. Independently validate manifest, signing and installability with [platform tools](platforms.md).

For each changed assembly choose current target-specific Unity-generated Library response, checking sources, defines, dependencies, language version and installed Editor's Roslyn. Use the matching runtime for csc.dll, omit --host for a native compiler executable. Inspect dry-run and every nested response before execution. A compiler can run analyzers and generators. Never execute untrusted projects. The wrapper redirects main and reference outputs to temporary storage, disables debug output and cleans temporary results. It is not a sandbox. Avoid conflicting flags or secondary outputs including docs, logs, resources and generated files. When the installed compiler does not support these flags or a generated response needs extra inputs, use the verified original Unity invocation in an isolated copy. A stale response may omit new files or use old dependency DLLs. Refresh in Edit Mode, compile in dependency order and verify the Editor build graph separately. Inspect diagnostics even on exit 0.

