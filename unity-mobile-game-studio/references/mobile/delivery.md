# Delivery runbook

## Preflight to rollback

Preserve user edits and profile settings. Record revision, original target, scenes, temporary assets, build flags, defines and result directory before mutating. Build with a unique path beneath the resolved external build root. Use GameName/Platform/Profile/Version-BuildNumber for artifacts, separate Symbols, BuildReports and Logs by the same ID. Example filename Drift_Android_1.2.0_120_QA.apk. Preserve existing conventions. Where none exist propose semantic major/minor/patch for user-facing changes and separately tracked platform build numbers, no automatic production increment.

| Profile | Use | Verify |
|---|---|---|
| Development | Script iteration, reproduction | Needed diagnostics only, device launch, no unrelated hooks |
| Profiling | Attribution | Match production scenes, backend and quality where possible, attach Profiler deliberately, no deep profiling by default |
| QA | Regression | Reproduce exact save and language fixture, production-like permissions, symbols retained |
| RC | Candidate | Same intended release content, stripping and defines, diagnostic flags off, no developer UI |
| Production | Authorized artifact | Signing identity, final identifiers and platform acceptance, archived symbol mapping |

Check project profile scene overrides, startup scene order, missing scripts and references, renderer and target overrides, graphics API, backend, architecture, SDK support, quality defaults, shader variants and debug resources in Editor. Compare original console to current diagnostics. For Android inspect minimum and target API, required permission prompts, network and write settings, feature declarations, ABI splits and merged manifest. Record color space, texture fallback and orientation. Inspect shipped R8 rules against reflected code if managed tests pass and native release fails. On iOS check bundle identifier, deployment target, generated plist keys, entitlements, provisioning and Xcode dependencies. If platform modules are missing, preserve unresolved platform checks.

Use existing automation in a trusted project, actual same-version Editor executable and an established entry method. Example argument vector for a closed project: Editor executable, -batchmode, -projectPath, resolved project folder, -buildTarget, Android, -executeMethod, fully qualified existing build method, -logFile, unique absolute log path. Use -quit only if the synchronous builder and Editor version allow. Never pass passwords in command arguments or publish raw logs. Verify method exit, BuildReport summary, output timestamp and digest against intended destination. On success or failure restore scoped temporary state, including profiler connection, script debugging, target selection and defines. Wait for compilation after restoration before diff review.

| Symptom | Separate causes before deciding |
|---|---|
| Duplicate class or dex failure | Identify exact duplicate module and both dependency owners in resolved graph. Check custom library directories and export templates. Avoid removing plugin artifacts speculatively |
| Manifest merge failure | Inspect merge report and source priorities for the conflicting attribute. Check application ID substitutions and exported component intent |
| Native link or missing symbol | Match target architecture, scripting backend, library import filters and dependency load order. Preserve first linker diagnostic |
| Runtime-only stripped type | Compare reflected entry points and generated linker output. Confirm exact type missing before scoped game-side preservation. Avoid global stripping changes |
| Editor launch succeeds but device has pink materials | Compare variant stripping, renderer, API, target tier and fallback. Reproduce on compatible GPU before adding variants |
| Cache suspected | Compare generated intermediates against inputs. Test a separate clean output with approved free space. Do not wipe active caches to hide an unknown error |

## Device deployment and controls

For an explicitly requested test deployment, discover trusted ADB and list devices. Select one authorized serial. Verify game identifier, installed version, signing certificate lineage, data compatibility, available space and user profile. Inspect APK using apkanalyzer manifest application-id, manifest version-code and apksigner verify --print-certs. Match against a trusted installed-version record or known signing history. If not confirmable and existing data is at risk, stop that installation and continue non-destructive diagnostics.

1. For a new disposable install use adb -s SERIAL install -R APK. For confirmed compatible update use adb -s SERIAL install -r APK. Require success output and recheck version. No automatic permission grants, downgrade, data clear, uninstall or silent replacement on mismatch. For AAB use authorized bundletool-generated device-specific splits, never direct AAB install.
2. Resolve actual launcher using adb -s SERIAL shell cmd package resolve-activity --brief PACKAGE. Verify returned component belongs to PACKAGE. Launch using adb -s SERIAL shell am start -W -n COMPONENT. Treat activity startup as one milestone. Capture controllable gameplay separately.
3. Confirm focus and bounds from fresh game screenshots. Use a single intended operation per observation. A tap uses input tap X Y, a hold uses input swipe X Y X Y MS, drag uses input swipe X1 Y1 X2 Y2 MS, Back uses input keyevent KEYCODE_BACK. For disposable non-sensitive fixture text use simple alphanumeric input only on a verified game field. Never type device credentials. Recheck focus on keyboards, interruptions and app transitions. Do not interact with other apps. For multi-touch use a supported test harness or physical touch.
4. Record expected response, resulting screen, touch feedback, state owner and relevant game logs. Stop if an external surface appears. Keep captures short and private. Use real touch for latency and ergonomics. A scripted command timestamp includes transport cost. Controlled physical measurement needs a visible touch and response in a sufficiently high-rate capture.

## Automated test execution

Use the installed Unity Test Framework version. Inspect test assembly definitions, target restrictions and fixture dependencies first. For an isolated trusted closed project, pass the exact Editor -batchmode -projectPath ROOT -runTests -testPlatform EditMode -testResults UNIQUE_XML -logFile UNIQUE_LOG. Run PlayMode independently with fresh outputs. Do not force early exit. Add a supported test filter only after verifying exact eligible names. Confirm XML belongs to this run, expected cases appeared, process exited successfully and logs contain no unhandled errors. Use the nunit command described in [tools](tools.md). Skips and zero tests remain open. On failure rerun the smallest reproducer from a clean fixture then full affected suite. Preserve setup and teardown isolation across scene reload configurations.

Prepare a versioned Docs/AI/Releases record with ReleaseNotes.md for player-visible changes, Changes.md for revision and technical changes, TestResults.md for exact cases and remaining defects, PerformanceReport.md for matched evidence, CompatibilityReport.md for OS and device gaps, KnownIssues.md for severity and ownership, RollbackPlan.md for prior artifact, save compatibility and user-safe recovery. Store binary captures outside sources. Gate production on blocker closure, explicit unresolved risk assessment and supported release checks. Production signing, upload and public rollout each require authorization.
