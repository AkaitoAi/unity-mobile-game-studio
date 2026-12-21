# Mobile coverage ledger

This is a capability audit. “Guide” means a documented executable procedure, not a product or device test. “Fixture” means the named path has a synthetic exercise. No live mobile device, Xcode signing, store or game claim follows from these checks.

Keys: [P — optimization](performance.md), [B — budgets and routes](benchmarks.md), [A — platforms](platforms.md), [D — delivery](delivery.md), [Q — QA](qa.md), [T — tools](tools.md), [C — CLI](../../scripts/mobile/mobile.py), [F — tests](../../scripts/mobile/test_mobile.py).

## Round 4

| # | Evidence and remaining gate |
|---|---|
| 1 | B device matrix, Low/Mid/High/Flagship, Android GPU selection, iOS exception in A. Classify actual hardware before tuning |
| 2 | B cadence targets and slack example, P frame budgets. Measure sustainable cadence on device |
| 3 | P CPU probes, scheduling, physics, searches and event-based HUD. Trace jobs before parallelization |
| 4 | P GC and allocation call stacks, Q ownership roots. Measure real B/frame |
| 5 | P submit vs fill, passes, instancing, shader, shadow and stacking probes. B profiler selection |
| 6 | P authoring and B block calculation. Confirm platform fallback and approval before bulk edits |
| 7 | P LOD, materials, mesh channels, deformation, impostors, read/write. Inspect actual rig, import compression and collision |
| 8 | B city/streaming route and P culling tests. Confirm streaming boundary continuity |
| 9 | P FixedUpdate probe and global matrix risk. Check high-speed contacts, sleeping and wheel workload |
| 10 | B combat and P city probes, priority simulation and path budget. Verify mission-critical agents |
| 11 | P UI rebuild/virtualization and hidden panel handling. Verify layout and focus |
| 12 | P transition peaks, ownership, duplicate bundle and release checks. Check dynamic dependencies before changes |
| 13 | P audio import and concurrency trade-offs. Validate DSP and voice stealing |
| 14 | P VFX coverage and trails. B close encounter and priority feedback |
| 15 | B metric table and T compare. Establish project-specific limits before enforcing |
| 16 | B profiler decision tree. Installed tools and device counters remain conditional |
| 17 | B five routes, Q lifecycle and D real controls. Protected service work excluded |
| 18 | P packed assets and dynamic dependencies, C artifact compressed entries. No automatic removal |
| 19 | Q fault isolation, symbols, memory, ANR and async cancellation. Require matching build evidence |
| 20 | B scope and authority, A protected configurations. Changes require scoped evidence |
| 21 | B matched repeated runs, C compare, F test_compare and test_tail. Verify run variance and flags |

## Round 11

| # | Evidence and remaining gate |
|---|---|
| 1 | B representative hardware, A compatibility strategy |
| 2 | D preflight Android settings and A merged manifest, ABI, stripping and SDK checks |
| 3 | A Vulkan/GLES comparison. No default API switch |
| 4 | B hardware evidence, C specs. Confirm capabilities in player |
| 5 | A Android lifecycle, B interruption route. Use disposable fixtures for termination |
| 6 | A JNI crossing, wrapper and thread ownership checks |
| 7 | A page-size and dependency audit, D failure isolation |
| 8 | B GPU family, manufacturer and refresh matrix |
| 9 | A platform-specific boundaries and shared runtime checks |
| 10 | A iOS no eight-core gating, B device tier calibration |
| 11 | A Metal capture and bandwidth checks |
| 12 | A phone/tablet, cutouts, safe zones and orientations |
| 13 | A working set, pressure warnings and B peaks |
| 14 | A iOS interruptions, Q save and input restoration |
| 15 | A Xcode and dSYM gates. Actual Apple hardware verification required |
| 16 | D existing builder invocation, A workflow |
| 17 | D five profile rows with different evidence |
| 18 | D logical external paths and symbol grouping, no fixed drive |
| 19 | D platform-version-build-profile naming example |
| 20 | C prebuild, F test_prebuild and D manual profile review. Static check cannot replace Editor |
| 21 | D existing builder and explicit target arguments. Project entry point must exist |
| 22 | D restoration on both outcomes, verify after domain reload |
| 23 | D diagnostic table, A first-error analysis |
| 24 | D incremental and isolated clean build conditions |
| 25 | C artifact, F test_archive, A native verification. Signature and install separate |
| 26 | C devices and specs, T trusted SDK selection. Live ADB outstanding |
| 27 | D authorization and T foreground checks, F test_android |
| 28 | D command-based tap, hold, swipe, text and Back. Confirm state per action, real multi-touch separately |
| 29 | T shot, record and logs. Validate actual visual and log correlation |
| 30 | Q device ladder and B route coverage, disposable updates |
| 31 | B instrumentation selection and C sample, F test_sample with mocked transport |
| 32 | Q benchmark duration presets, B soak windows |
| 33 | T compare and optional counters, B evidence policy. Unavailable metrics remain unknown |
| 34 | D compatible install/update and signing checks, no automatic data loss |
| 35 | Q risk-based automated and manual test selection |
| 36 | D framework and assembly discovery. Preserve existing test boundaries |
| 37 | Q deterministic logic invariants and duplicate processing |
| 38 | Q Edit Mode serialization and D execution |
| 39 | Q Play Mode teardown and D execution |
| 40 | Q cross-plugin and scene ownership path |
| 41 | Q repeatable ledger, rerun fixture and adjacent route |
| 42 | Q negative input, interruption and optional reference faults |
| 43 | Q stress, B dense encounters and thermal soak |
| 44 | Q camera-matched regression. Separate intentional differences from visual defects |
| 45 | Q reuse tests, prioritize repeatable risky paths |
| 46 | Q scenario status ledger, C nunit and F test_nunit. Check expected test names manually |
| 47 | Q fault capture, diagnosis and prevention |
| 48 | Q managed exception causes and native classification |
| 49 | Q IL2CPP line information and platform symbols. Real trace required |
| 50 | Q reference retention and P snapshot workflow |
| 51 | Q ANR thread dependency tracing and B Perfetto |
| 52 | Q cancellation, thread boundaries, stale completions and late callbacks |
| 53 | Q runtime recovery, B ownership and save continuity. Use recovery table below |
| 54 | Q evidence to regression workflow |
| 55 | Q development instrumentation and redaction, T bounded PID log collection |
| 56 | A release gates and D candidate profile |
| 57 | A preflight and D release evidence packet. Check QA matrix against actual supported targets |
| 58 | D existing version convention, fallback semantic version and independent platform numbers |
| 59 | D five-profile promotion and explicit production gate |
| 60 | D versioned release filenames, rollback and known issues |
| 61 | D separate signing, upload, rollout authorization |
| 62 | A live official release checks. Revalidate on the planned release date |

Q63–87 and Q89–90 cover repository, backup and project-wide safety under [change safety](../safety.md) and the parent audit. Q88 uses T compile, an isolated Roslyn smoke exercise, then actual Unity compilation and Play Mode verification. The latter two are project-specific.

## Recovery checks for Q53

| Failure | Immediate containment and verification |
|---|---|
| Interrupted load or transition | Invalidate request generation, release only its own holds and handles, restore previous usable UI and retry once under a fresh token. Assert no double activation |
| Missing camera or input | Inspect lifetime, wiring and last handoff. Rebind through the existing authority only if supported. Return to a safe screen when ownership cannot be recovered |
| Invalid spawn, agent or trapped player | Validate nearby reachable navigation and collider clearance, then fall back to last safe checkpoint. Cap retries. Preserve progress and inspect authored anchors |
| Save read error | Preserve original bytes, validate schema and a verified backup in isolation. Stop automatic writes until recovery is confirmed |
| Missing mission target | Resolve stable ID and sector readiness, rehydrate from the last valid checkpoint when intended. Avoid awarding progress or creating duplicate entities |

For every branch restore the actual prior pause state, avoid repeated callbacks, capture one actionable diagnostic, fix the original defect, then test both normal completion and the interrupted route.
