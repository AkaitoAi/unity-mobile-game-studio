# Working with the studio

Open the actual Unity project in your host or identify its root explicitly. Ask for an outcome and name constraints. Use the exact skill name when multiple Unity skills match. Project instructions, current authorization and available tools remain in force.

| Prompt | First useful result |
|---|---|
| $unity-mobile-game-studio Audit this game read-only and rank mobile risks. | Scoped evidence, unassessed areas and next measurements |
| $unity-mobile-game-studio Prototype a short one-thumb delivery route for low-end phones. | A testable loop and representative device budget before production |
| $unity-mobile-game-studio Fix movement after exiting a car without changing RCC. | Inspector, handoff and caller trace before edits |
| $unity-mobile-game-studio Improve garage UI and verify narrow and tablet layouts. | Screen hierarchy, original direction, editable implementation and comparison |
| $unity-mobile-game-studio Benchmark downtown before and after on the connected test phone. | Matched conditions, frame tails, memory and caveats |
| $unity-mobile-game-studio Review this build for release without publishing. | QA verdict with blocker list and missing checks |

For an audit only, say whether writing a report is allowed. For fixes provide the most specific failure step and expected result if known. For profiling specify the scenario and authorized test hardware. Do not share signing credentials. Runtime behaviour requires a compatible Editor or device. Automated discovery, context retention, independent agents and external tools depend on host support.

For the expanded tools use [the automation map](unity-mobile-game-studio/references/automation.md) and the [scope audit](unity-mobile-game-studio/references/coverage.md). Start with [the topic index](unity-mobile-game-studio/references/index.md). The [project CLI](unity-mobile-game-studio/references/tools.md) covers scanning, health and snapshots. The [mobile CLI](unity-mobile-game-studio/references/mobile/tools.md) covers compiler, Android, build and benchmark utilities. [Examples](unity-mobile-game-studio/examples/README.md) explain safe adaptation to existing owners.

## Automatic Unity routing

After installation or upgrade, opt in to loading the skill even when the Codex skill catalog is truncated. Review [the exact rule](unity-mobile-game-studio/references/global-routing.md) first. This changes the active global Codex AGENTS.md. Existing instructions are backed up before adding the rule. A conflicting custom rule or active override stops the operation.

    python install.py --enable-routing
    python install.py --check-routing

Start a fresh Codex session. Ask a Unity question without naming the skill and confirm a successful SKILL.md read in the session log. The check command verifies configuration only. To undo, remove just the exact added section or restore the reported backup after comparing later edits.
