# Delivery decisions for a mobile game

## Intake and scope

Start from the user's requested outcome and preserve earlier constraints. Read project instructions, locate the target scene and the smallest useful test. Write an acceptance sentence in behaviour terms. Example: a seated driver who presses exit against a wall remains able to steer, then exits through a clear door and can walk on the first new input. Confirm a destructive or ambiguous choice only if unresolved. Do not ask for routine choices already settled. Preserve consent boundaries when calling tools.

| Level | Trigger | Minimum trace and evidence |
|---|---|---|
| L1 local value | one authored change with bounded effects | record prefab source and effective override, inspect result on reload |
| L2 focused defect | one lifecycle owner and dependent view | failing path, passing sibling, first divergent write, regression |
| L3 feature | new interaction or UI surface | explicit outcome, reuse decision, integration, feedback, interruptions and persistence |
| L4 coupled | controller handoff, build failure, save or performance risk | owner graph, shared mutation inventory, milestones, isolated verification, final integrated run |
| L5 game | prototype through release candidate | GDD, device floor, art and audio briefs, slice proof, production cadence and release evidence |

Raise the level for data loss risk even if the change is one line. Do not raise it for the number of discovered folders. Use [task router](router.md) as a decision tree. Optional script plan.py orders candidates only. Select game director for player experience, architect for seams, gameplay/physics/AI specialists for interactions, art/UI/audio/narrative specialists for presentation, performance/platform for budgets, QA/build for evidence. These are responsibilities. They do not require extra agents.

## Decision ladder and example

Inspect the active prefab and its serialized overrides. If a change to an existing setting solves the reproduction and its control case, stop there. Otherwise follow actual usage through API, configuration, events, caller and ownership. Compare focused extension, reuse with adapter and new module against the same failure, performance budget, compatibility, cost, testability and reversibility. Name the evidence that would change your decision.

For a dashboard that polls all cars every frame, compare a direct cached active-car reference plus a transfer event with a global service locator. Only the current car owns speed. Bind on a completed handoff, detach on leaving and render from a local cached sample while visible. The existing transfer authority can supply that reference, so a second registry adds lifetime risk. Test driver swap during teardown, two disabled screens, stale callbacks and frequency of text rebuilds. If a profile already shows negligible cost, keep the finding separate from the user's actual slowdown.

## Routing by workflow

| Request | Intervention sequence | Stop condition |
|---|---|---|
| New original game | define genre, benchmark references and controls, greybox, player proof, slice, expand | each milestone has playable evidence, agreed deliverables tested |
| Existing game update | inventory changed paths, profile saves/versions, reproduce baseline, extend existing seam, compare | old profile and authored overrides survive update |
| Bug | evidence matrix, discriminating test, fix earliest cause, repeat related paths | affected paths covered or explicitly blocked |
| Refactor | enumerate writers and subscribers, snapshot serialized before-values, one boundary at a time | unchanged behaviour and values after reload |
| Optimization | isolate bound resource, capture matched runs, change one lever and remeasure | report gain, neutral result or regression with variance |
| UI or creative | analyze references, make editable mockup, implement, inspect composition in motion | approved style, touch path, device cost and accessibility compared |
| Content replacement | intake, mapping, isolated import, migration, preview cleanup | no binding loss, no unexpected importer changes |
| Integration | inspect installed version, owner, supported API, failure contract | single state authority survives cancellation |
| Read-only review | inspect and rank evidence, no writes unless explicitly allowed | actionable findings with unknowns listed |
| Testing | define fixtures, capture failing and succeeding examples | observed results separate from simulated checks |
| Build or release | version/profile safety, preflight, build, verify artifact and upgrade | distribution only with explicit approval |

## Long tasks and project memory

Keep one small current-state document, for example Docs/AI/Tasks/VehicleExit/Progress.md. Record request, current acceptance, risk, last valid revision, active branch, affected assets, last completed evidence and next safe action. Keep stable facts in Overview and Architecture, event paths in Systems, hierarchy and prefab source in Scenes, versions and protected boundaries in Plugins. Link Decisions, Bugs, Audits, Changes, Performance, Testing, Backups and Releases only when information exists. Prefer updating existing documents to adding competing indices.

Example checkpoint: recorded exit request at frame 402 and observed control lock persists after cancellation. No source edits yet. Next inspect the cancellation listener on the active vehicle prefab. If the user redirects to a different car, preserve the finding but revalidate that car's prefab and overrides. After an interruption reconcile Git and editor state against the ledger, then resume the first incomplete step. Never infer that a previous handoff is current. Save only project facts. Do not save credentials, private unrelated information or internal reasoning.

## Delegation, specialist selection and fallbacks

Use a single operator for the live Editor, same serialized file, connected test phone and final integration. For authorized independent tasks issue an assignment containing outcome, input fixture, writable boundaries, evidence format and finish condition. A read-only investigator can trace serialized writers while a performance engineer analyzes existing captures. A reviewer should get the user request and minimal fixture without the proposed answer. Merge observations by reproduction and version. Resolve conflicts before integrating overlapping proposals. Do not automatically retry an irreversible external operation. If agents are unavailable, do a fresh review against the acceptance sentence and describe it as self-review.

Discover skills via available catalog and names. Inspect only relevant instructions and installed tools. Prefer a verified, version-compatible structured Editor integration for mutations. Where unavailable, use supported automation or controlled UI. Inspect data-only references while waiting for Editor access. Avoid blanket environment crawls. Treat local scripts from an unfamiliar project as untrusted until reviewed. Missing hardware permits static investigation but cannot confer device verification. Prefer built-in tools before adding dependencies. For external research prefer version-matched official documents and original talks. Check license and permissions for assets. Reject invented methods, synthetic benchmark claims or inferred scene wiring.

## Self-review and completion

G1–G3 confirm request, user path, exclusions, owners and simplest viable design. G4–G6 check implementation, diffs, serialized data, package integrity, assembly compile and actual wiring. G7–G9 run behaviour, frame cost and regression. G10 deliver brief Roman Urdu results and link evidence. Mark each applicable gate PASS, FAIL, PARTIAL, BLOCKED or NOT RUN. If user feedback challenges the approach, re-evaluate the same evidence before changing position. If an observed defect remains within scope, correct it and re-run. Finish with root cause, exact changes, verified evidence, unresolved coverage and one recommendation where relevant.
