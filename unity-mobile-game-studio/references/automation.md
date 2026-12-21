# Executable workflow map

Use Python 3.10+ from the installed skill directory. Commands use relative paths and illustrative arguments. On Windows py is fine. Run with -B to avoid generating caches. All tools use help via --help. PowerShell accepts ./scripts/Invoke-Studio.ps1 TOOL ARGUMENTS or ./scripts/mobile/Invoke-Mobile.ps1 COMMAND ARGUMENTS for mobile.py. Keep user and machine data local. The interview's suggested per-operation filenames map to implemented entry points below. There is no requirement to install one wrapper per command.

| Approved operation | Actual executable | Output or test |
|---|---|---|
| Inspect Unity project | scripts/inspect_project.py PROJECT --area project | version, packages, inventory, pipeline, scenes, plugin hints |
| Detect Unity version and dependencies | scripts/discover.py --project PROJECT --hub HUB_ROOT --skills SKILL_ROOT | recorded version, installed matching candidates, modules, ADB and tool paths |
| Inspect assemblies | scripts/health.py PROJECT --json | name and GUID asmdef graph, cycles |
| Health audit and report | scripts/health.py PROJECT | Markdown triage on stdout. Confirm severity and add runtime evidence before saving |
| Validate GUIDs, imports and dependencies | scripts/inspect_project.py PROJECT --area assets | missing metadata, duplicate GUIDs, references outside Assets, material byte equality, mesh source sizes |
| Performance scan | scripts/inspect_project.py PROJECT --area code | method-local lexical probes, allocation hints, duplicated names and event cleanup candidates |
| Inspect serialized references | scripts/inspect_project.py PROJECT --area serialized | local IDs, UnityEvent names, required nulls and binary review list |
| Compile Unity assembly | scripts/mobile/mobile.py compile PROJECT RSP CSC --host HOST | dry run, then --execute only with trusted inputs |
| Inspect compilation errors | scripts/diagnostics.py LOG | first error and deduplicated locations, exit 3 for compiler errors |
| Device, specs, screenshot, recording, logs | scripts/mobile/mobile.py devices, specs, shot, record, logs | [mobile CLI](mobile/tools.md) and fake-device tests |
| Collect performance data | scripts/mobile/mobile.py memory or sample | process and present evidence, hardware dependent |
| Prebuild and artifact | scripts/mobile/mobile.py prebuild or artifact | readiness probes and APK/AAB/IPA structural check |
| Backup and integrity | scripts/studio.py backup or verify | paired originals and byte-level verification |
| Source recovery | scripts/snapshot.py source or recover | review first. See [restore](git-recovery.md) |
| Git changes and safety | scripts/studio.py changes PROJECT or scripts/inspect_project.py PROJECT --area safety | branch and paths, sensitive/global review signals, linked roots and possible Editor lock |
| Generate audit report | scripts/health.py PROJECT | review stdout before creating a non-overwriting report under Docs/AI |
| Compare benchmarks | scripts/mobile/mobile.py compare BEFORE AFTER | rejects mismatched conditions, reports measured deltas |
| Validate QA results | scripts/mobile/mobile.py nunit TEST_XML | requires actual passing tests |
| Task classification | scripts/plan.py "request" | primary and related task, effort suggestion, initial and conditional references, verification |
| Localization | scripts/locales.py STRINGS.csv --characters COVERAGE.txt | header key,en plus locales. Duplicate/empty keys, missing translations, brace tokens and optional character coverage. Exit 3 on issues |
| Economy | scripts/economy.py templates/economy.json | five-profile simulation. See [interpretation](transactions.md) |
| Compile isolated examples | tests/compile_examples.py EDITOR_EXECUTABLE | uses installed bundled compiler, transient assemblies and pure checks |

Tool discovery is optional and scoped. Supply actual local skill roots only when helpful. The inventory is filename-based, not authorization to execute third-party code. --hub accepts the directory containing version folders. Use studio.py env --config for machine overrides. Check for a license and the correct running instance independently. Static probes cannot determine dynamic address keys, precise allocation costs, intentional null slots or all assembly constraints. Verify manually in the Editor using [validation recipes](editor-validation.md). Missing outputs are not a clean bill of health.

## Authorized gameplay automation

Use [gameplay.py](../scripts/mobile/gameplay.py) for a single reviewed action on an authorized isolated Android test device. Confirm device, package, testing scope, build, signer, screen content and coordinates. Do not touch payment, publishing, system or unrelated app UI. Never clear data, uninstall, unlock or approve USB trust. Use the dry run first. Add --execute only for an authorized action after inspection.

    python -B scripts/mobile/gameplay.py install com.example.game --serial SERIAL --apk QA.apk --aapt AAPT
    python -B scripts/mobile/gameplay.py launch com.example.game --serial SERIAL --activity .GameActivity
    python -B scripts/mobile/gameplay.py tap com.example.game --serial SERIAL --size 1920x1080 --points 800 520
    python -B scripts/mobile/gameplay.py swipe com.example.game --serial SERIAL --size 1920x1080 --points 300 700 600 700 --duration 250

Install requires the --confirm-sha256 value from the reviewed dry run along with --execute, an exact package identifier from aapt and absence of the app from package inventory including retained data. The fresh installation requests Android no-replace with -R. A digest identifies the artifact, it does not authenticate the signer. The helper does not handle an in-place update. Follow [delivery](mobile/delivery.md) and compare signing certificate, version code and save recovery first. Existing installs are never removed. Verify actual activity name from the manifest. Tap and swipe check the foreground window and logical display size before input and check focus afterward. These checks cannot prove the screen contents or exclude a race with a dialog. Inspect a fresh capture for each step. No multi-touch claim from single-pointer events.

## Failure semantics

Script errors stop that operation. Check exit status, parse JSON only after checking command-specific status, preserve private logs for failed tests, and never report a dry run as applied. For large projects prefer a targeted Editor inspection before inventorying all content. Use read-only context inspection while blocked. Do not broaden installation, change package versions or issue an unrelated destructive command to bypass a failure.

## Reproduce the skill verification

Run python -B tests/run.py from the skill folder. Add --distribution PACKAGE_ROOT for installer and package integrity checks. Add --editor EDITOR_EXECUTABLE for a trusted supported Editor layout. This compiles separate runtime, editor and example check assemblies and runs the console logic suite. Use the host skill validator separately. These checks never deploy a game.

Optional Play Mode check, only with an authorized licensed Editor and a fresh disposable output path outside all games and the skill. Use python -B tests/play_fixture.py NEW_EXTERNAL_FOLDER EXACT_EDITOR_VERSION --editor EDITOR_EXECUTABLE. Omitting --editor prepares only a fixture. The utility creates its own minimal source tree including built-in modules, copies the example kit, builds an isolated temporary scene through an Editor method, verifies an interrupted CanvasGroup animation and nested pause, then exits. Review smoke.log for diagnostics and result.txt for the assertions. The process may use the Editor's normal local cache and licensing resources. It refuses an existing destination. Never import tests/StudioSmoke.cs into a production project. A passing exercise is limited to this scene. Keep failures, distinguish an Editor startup exception from a gameplay assertion, and never bypass a nonzero exit.
