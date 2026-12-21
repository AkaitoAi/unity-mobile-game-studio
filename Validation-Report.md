# Validation evidence · Unity Mobile Game Studio 1.1.0

## Results on the authoring host

| Check | Observed | Boundary |
|---|---|---|
| Official skill-creator validator | PASS | metadata and structure |
| Local validator | 395 internal link occurrences and 12 routing examples passed | paths and static content, not remote URL uptime |
| Python tests | 25 passed across project, health, audit, extra and mobile suites | synthetic files and mocked ADB, no phone activity |
| Installer | Fresh installation with spaces and Unicode, exact comparison, drift detection, tamper rejection, duplicate refusal, authorized upgrade and preserved predecessor | Current Windows host with Python 3.15 |
| C# examples | Unity 2022.3.62f3, 6000.3.21f1 and 6000.4.5f1 Roslyn compiled the example assemblies. Mono ran 27 pure assertions per version | Exact local compiler profiles. Project-specific assemblies still require their own tests |
| Play Mode | Final isolated Unity 2022.3.62f3 and 6000.4.5f1 batch runs exited 0. Each wrote the expected panel and nested pause result. Final logs had no matching C# warnings, C# errors or exception markers | Blank test scenes, headless, built-in modules only |
| Static scene inspection | Real generated smoke scene parsed with no unresolved inline local reference candidates | Does not validate all types of reference |
| Workflow and review | Independent engineering, mobile and creative reviews led to backup safety, focus checks, read-only priority and coverage fixes | No universal AI behaviour guarantee |

## What the runtime exercise proves

The test creates a CanvasGroup panel, interrupts opening, reverses closing, confirms interactable and raycast behaviour at full opacity, closes it and confirms the object remains active. The clock starts at 0.5, acquires two independent pause holders, releases one while checking zero time scale and paused AudioListener, then verifies original scale and audio after the last release. It tests state values, not actual speaker output or visual appeal. The runner and Editor method are confined to a new disposable project.

The first 6000.4 run returned success with an ArgumentOutOfRangeException in UnityEditor.Search.SearchDatabase startup. Requiring log inspection detected it again in the next trial. The final fixture defers setup to EditorApplication.delayCall. The two final runs were clean. Treat future similar diagnostics as failures to investigate. Do not infer that the Editor itself was patched.

## Reproduction

From the distribution root run python install.py --verify after installation. From the skill folder use python -B tests/run.py --distribution .. when in the extracted distribution. To run against an installed copy, pass the actual distribution root instead. Add --editor and a trusted compatible Editor executable for the isolated compiler test. For an authorized fresh Play Mode exercise follow the last section of [automation](unity-mobile-game-studio/references/automation.md). The official skill validator is a host tool with its own YAML dependency.

## Limits

Production Android deployment, actual ADB streaming, multi-touch, sustained profiling, iPhone/iPad, Apple toolchain, macOS/Linux portability, third-party controllers and an actual shipped game were not tested. Running the skill on a new host still requires discovery, tool compatibility and explicit permission for external effects. There are no claimed performance gains, crash fixes, store approvals or real-player results.
## Patch 1.1.1

96 skill files. The optional rule was tested in a temporary Codex home with a fresh install, original instruction backup, repeat enable, duplicate prevention, custom block refusal and override detection. The real global installation upgraded from stock 1.1.0 and passed --check-routing without rewriting existing instructions. The 25 Python fixture tests, 12 routing examples and 396 local link occurrences passed. The same rule previously loaded the full skill in three fresh Unity sessions and skipped one unrelated question on the authoring host. Other hosts may differ. The Play Mode results above apply to unchanged 1.1.0 gameplay samples.

## Patch 1.1.2

97 skill files. All 25 Python fixture tests passed. Verified a stock 1.1.1 upgrade with backup and checked installed routing. Entry length fell from 5,488 to 1,588 characters with normalized line endings. Session token savings vary by task and were not measured.

## Patch 1.1.3

Three fresh read-only Unity sessions loaded the skill. A fourth arithmetic prompt skipped it. The profiling checklist required no additional playbook reads. The host also preferred a direct file reader in its personal instructions. That preference is optional and is not installed by this package. Complex editing workloads were not benchmarked.

## Installer 1.1.5 with skill 1.1.4

The 97 installed files and manifest remain unchanged. Routing tests exercise a fresh install, older rules with and without the local reader preference, UTF-8 BOM, LF and CRLF, backup integrity, repeated enable, custom rule protection and override refusal. Machine-specific helpers and private preferences are excluded. Usage varies by host, cache and task.

## Version 1.2.1

Local tests covered 100 packaged skill files, scoped project memory, stale source detection, selective asset reads and routing. Three paired continuation tasks retained 15 selected handoff facts. Generated code passed 27 checkpoint and 19 health assertions under Mono after Unity 2022.3 Roslyn compilation. The static review identified three seeded pause and UI defects. Cache reuse and tool selection varied. No device performance or universal token savings are claimed. Project memory is stored separately from the skill installation.
