# Delivery workflows

## New game

Start with a one-sentence fantasy, audience and hardware floor. Sketch input → action → result → next decision. Specify one player verb, one constraint, one failure and recovery, one measurable criterion. For a delivery game, let a player pick a route, drive and stop at a marked bay. Observe time to first drive, accidental exits and restarts. Ask what caused a failed stop before changing difficulty. Build a greybox prototype using installed systems. Validate the core verb with a player where possible. Document uncertainty about enjoyment until observed.

Vertical slice = one complete playable journey through start, success, failure, retry and persisted progress with representative art, controls, feedback and a device capture. Exercise the riskiest technical dependency before producing content. A large city needs a representative dense intersection before road expansion. Keep a living GDD, art and audio direction, system map, budgets and a prioritized risk register. Expand via reusable data and prefabs. Run regression, polish and performance checks at each milestone. Use the release gate before distribution.

## Existing project health audit

On first meaningful access check local instructions, installed Editor version, active target and scene order, pipeline by quality tier, namespaces, asmdefs, existing modules, protected paths, Git and uncommitted work. Read [commands](tools.md) for static scan. For a small change inspect the affected slice and mark other areas unassessed. For full review sample menu, dense gameplay, pause, cutscene, restart and background. Look at player friction as well as implementation.

Write Docs/AI/ProjectHealthAudit.md with scope, revision, confirmed evidence, hypotheses, affected paths, severity, owner, cheapest next verification and rollback. Group Critical (P0 data loss or launch blocker, P1 severe crash or progression block), Errors (P2 functional break), Warnings (P3 localized defect, P4 polish). Prioritize within requested scope. Separate optional improvements in Docs/AI/GameDesignAudit.md. Never repair unrelated findings silently.

## Feature or update

Map prefab → serialized owner → trigger → state → feedback → persistence → cleanup. Identify public extension before adding a new component. State the feature's purpose, player benefit, depth, technical cost and frame cost. Preserve IDs, saves, UnityEvents, prefab overrides, asset ownership and scene indices. For an incremental refactor introduce a compatible entry point, move one responsibility, redirect verified callers, retain old serialized names until migration is validated. Review semantic diff before deleting obsolete code.

Test success, failure, repeated taps, invalid target, mid-animation interruption, pause, cutscene, background, disabled owner, scene reload and update from previously saved state. For UI or gameplay capture before and after on the same path. Complete scene wiring yourself where tools allow. Keep designer controls local or in shared authored config.

## Bug investigation

Record exact build, device, scene and preconditions. Reproduce once without edits. Compare a passing sibling case. Establish a timeline with frame, event, old state, new state, owner and authority. Search by responsibility, property setters, serialized event method names, animation events, plugin callbacks, placeholders, prefab variants, focus handlers and static state. Trace every relevant writer including existing ad open/close paths without touching protected code. Locate the first divergent event. Try a reversible discriminating check. A delayed reset that hides a late callback is insufficient evidence.

Example — car exit leaves input dead. Compare active ControlFreak rig, Invector action locks, EventSystem raycasts and Camera.main before, during and after exit. If touches reach the rig but player remains locked, inspect completion and cancellation owners. If no touches reach it, inspect hidden CanvasGroups and active input context. If aim fails only, inspect camera tag and enabled state. Repair the earliest broken handoff. Verify normal, blocked, pause-interrupted and repeated exits, then walk and rotate. Add a regression case.

For recurring issues list previous assumption, counterexample and untested path. Reopen diagnosis before trying another patch. Never suppress a legitimate failure with broad catches, repeated Find, random waits or per-frame state overrides.
