# Calibrating a device matrix and proving a change

## From target to budgets

Choose actual representatives with model, OS, GPU family, graphics API, physical RAM, render dimensions and refresh rate. Keep the slowest supported Android device, a mainstream device and a high-refresh outlier. Cover Adreno, Mali and other shipping families including PowerVR where relevant. Include Samsung, Xiaomi and Oppo/Vivo lifecycle variations according to the audience. Include a small iPhone and an iPad where possible. An emulator run verifies a different set of properties. Mark missing coverage explicitly.

Use the project's existing tiers. Without project targets the starting hypotheses are Low 30, Mid 60, High 60, Flagship 60 with opt-in 90/120. Map a supported frame cadence to the actual display. Record first-run defaults separately from player overrides. With the same camera and input trace, sweep optional settings on one device at a time. Pick the highest stable tier with capacity left for a heavy event and extended heat. Test threshold crossings with hysteresis and cooldown if adaptation exists. Never promote quality during a brief menu or change persisted preferences on thermal fallback. Compare input lag and frame interval variance, not average throughput alone. Keep Android thresholds unchanged when fixing iOS selection.

Allocate limits from worst representative scenes, measured slack and design constraints. A 60 FPS tier with GPU P95 14 ms leaves roughly 2.67 ms nominal slack before presentation overhead. A 3 ms full-screen effect on that route is already suspect. Check actual GPU counters, repeated P99 spikes and dropped presents. Do not subtract CPU and GPU durations from the same interval. A general percentage of system RAM is not a safe OS kill threshold.

| Budget | Measurement | Acceptance |
|---|---|---|
| Main, render, GPU ms | Profiler timeline and supported hardware tools | Each stage within signed-off budget under load, no new repeated stalls |
| Presented intervals | Stable surface, median, P95/P99, worst, cap misses | Cadence meets approved route target with acceptable variance |
| GC B/frame | Allocation stacks disabled for timing pass | No new avoidable steady allocations |
| Resident and peak MB | Same memory definition, warm and transition peaks | Below device-tested ceiling and returns to stable band across restarts |
| Draws, SetPass, visible triangles | Same camera, gameplay state, passes, shadows | Investigate increases against frame cost and visible benefit |
| Load ms | Launch until controllable frame, level request until input restored | Measure cold vs warm and report deliberate waits separately |
| Delivery bytes | Same ABI, build type and split conditions | Compare installed, archive and download estimates independently |

## Repeatable routes

Use relative timestamps, normalized input scripts where supported, fixed seed and reproducible save fixture. Run a familiarization pass to cache shaders separately. Disable unrelated diagnostic capture for the measurement itself. Preserve the existing power, charging, network and refresh settings. Store captures in a unique external folder keyed by revision, profile, device alias and run number.

1. **Cold and warm** — record startup, first menu interaction, level load, first rendered and controllable frames. Confirm actual app process restart for cold process measurements. Never clear data to approximate cold cache. Separate shader compilation spikes.
2. **City** — idle at a known checkpoint, turn camera 360°, accelerate to a fixed intersection, drive past repeated district boundaries and reverse the route. Log loaded sectors, visible LOD tier, traffic and NPC counts. Compare with the same seed and arrival times. For streaming, estimate preload distance from peak speed × observed high-percentile load-to-ready seconds plus stopping and camera margin. Test turnarounds during outstanding requests. Anchor mission entities independently of visual unloading. Prevent duplicate activation on late callbacks. Keep cells resident only until all consumers release them.
3. **Combat** — spawn a controlled encounter on a disposable save. Sweep through peak simultaneous attacks, impacts and camera impulses. Measure path requests, perception checks, skinned meshes, particles and audio voice stealing. Stagger far-agent decisions while preserving damage and close-range perception. Test enemies crossing tier boundaries.
4. **Lifecycle** — pause, background, foreground, resume, interrupt a cutscene, finish, restart repeatedly. Observe active input context, camera owner, event counts, timescale, audio, checkpoint, live assets and native handles. If an existing ad interruption affects this requested route, use only an authorized test environment, retain pause holders and log integration defects separately. No protected service changes.
5. **Soak** — compare equivalent early and late windows within 30–60 minutes. Record thermal status, charge level, device conditions, median, tails, memory trend and visual degradation. Unsupported data stays unknown. Repeat on another day when battery or room conditions differ materially.

## Targeted profiler selection

- CPU and allocation attribution: short Unity Profiler capture, one sample group at a time. In Profile Analyzer compare distributions on equivalent frame ranges. Exclude load phases from steady-state totals and report them separately.
- Draw diagnosis: use Frame Debugger to inspect which pass duplicates a draw, then Rendering Debugger where installed for overdraw or lighting diagnostics. Instrumented draws distort timings. Return to a normal frame for performance acceptance.
- GPU or synchronization ambiguity: use [Perfetto](https://perfetto.dev/docs/) frame timeline, scheduling and thread tracks or [Android GPU Inspector](https://developer.android.com/agi) on supported target hardware. Correlate scheduler stalls with the start of the long present interval. On iOS compare Metal captures, Instruments time and memory tracks. A blocked present may signal healthy frame pacing.
- Snapshot expensive retained assets with Memory Profiler where already available. Compare object counts, linked managed/native sizes and paths to roots. Snapshot overhead affects the observed peak. Collect timing and memory investigations separately. Inspect package manifests without adding profilers automatically.
- Authoring: separate normal maps, terrain, skyboxes, lightmaps and atlas groups by usage. Confirm actual on-device compression and fallback before changing assets. For ASTC 6×6 a 1024² mip is 171 × 171 × 16 = 467,856 bytes before alignment. Include every mip. Do not use file bytes as a runtime budget. Reprofile render distance, occlusion, shader variants and audio decoding when changing residency.

## Evidence and authority

Before changing code or assets, record baseline captures, proposed cause, affected paths, trial, stop criterion and rollback. Fix localized evidence-backed issues. Explain broad effects and obtain any required permission before bulk conversion, global physics changes, destructive cleanup or architecture replacement. If real data is absent, report investigation leads and measurable acceptance criteria only.

For each repeated run keep build ID, profiler mode, collection method, elapsed sample window, temperature band, spawn counts and test verdict. Compare run medians and ranges, never combine unmatched samples. Label an isolated improvement inconclusive when it trades rare input stalls, noise, battery or memory for mean FPS. Publish the matched route, raw evidence location, variance and remaining uncertainty in Docs/AI/Performance.
