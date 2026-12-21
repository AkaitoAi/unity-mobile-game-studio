# Game design intelligence

## Prove a loop before scaling

Write the player promise as a verb plus a consequence, for example "read the corners and pick a shortcut to deliver fragile cargo intact." Identify the fun decision, a failure the player can explain and a skill visible on the second attempt. Prototype one decision using existing art or grey shapes. Compare a novice's first attempt with their next unaided attempt. Watch what they actually do and ask what they expected. If they win by holding one button, change the decision before spending on content.

Use four horizons. Immediate action has an observable result. One session resolves a goal. Multiple sessions unlock a new option. Long-term mastery invites replay through alternate routes or constraints. Keep natural stopping points and accurate resume summaries. Avoid punitive streaks, manufactured scarcity and pressure. When reviewing an existing game write prioritized evidence to Docs/AI/GameDesignAudit.md. Separate bugs, friction and creative bets. Rate responsiveness, satisfaction, clarity, depth, variety, agency, fairness, feedback, accessibility and replay value only when evidence exists.

## Build a readable level

1. Block out to actual controller dimensions, turning circle, jump envelope and camera clearance. Mark decision points and safe routes. Measure travel time using real movement speeds. Reserve run-up and stopping room at doors, crests and objectives.
2. Arrange reveal, practice, complication, peak, payoff and recovery. At each choice place a landmark readable before commitment. Use sight lines, light, road markings and silhouettes before adding HUD arrows. Test routes backwards and at maximum speed. Check occlusion and where the player looks on arrival.
3. Trace shortest, exploratory and failure routes. Look for unreachable or soft-locked objectives, exits blocked by traffic, unintended shortcuts, long empty travel, invisible boundaries, checkpoints inside hazards and spawn traps. Retry from every checkpoint and restore after a quit.
4. Lock traversal before decoration. Use modular kits and constrained variants. For procedural variation record seed, validate connectivity and objective reachability, cap retries and provide a known valid fallback. Verify again after lighting, navigation bake, collision and LOD passes.

## Mission authoring

Reuse the existing mission owner. Define stable ID, prerequisites, actor references, ordered or parallel conditions, outcome priority, interruption policy, checkpoint state, reward key and follow-up. Keep definitions immutable. Store progress per player/run. Accept events only while the current stage is eligible. Commit completion and granted reward identity together through the existing save path before celebration. Reconcile pending grants after load. Never grant again from UI reopen or cutscene skip.

Example delivery: collect parcel once, choose safe road or shortcut, reroute after bridge closure, arrive before deadline with cargo intact. Tie-break an arrival on the final tick explicitly. Test two colliders at pickup, target despawn, route blockage, restart before closure, time expiry inside the finish trigger, quit during celebration and reentry. A long route merits a checkpoint after the choice. Keep short mastery trials fast to restart. Change the skill tested across missions through pursuit, defense, investigation, stealth, escort, rescue, survival and route planning. Alternate objectives should change a decision.

## Economy and challenge

Start with one meaningful currency. Define every source, sink, prerequisite and cap. Keep a single transaction owner with positive amount checks, balance bounds, reason, unique operation identity and post-commit notifications. Reject stale purchases or repeated grants. Simulate beginner, casual, average, skilled and completionist routes with their observed or explicitly assumed completion rate, attempts, optional pickups, losses and upgrade choices.

For identical attempts expected net per minute = (success probability × payout + guaranteed earnings − expected cost) / minutes including retries and menus. Example: 75% of attempts earn 120, each costs 10 and takes two minutes. Expected net is 40 per minute. A 400 unlock suggests ten minutes before variance. Simulate discrete sequences to reveal unlucky tails, impossible recovery after spending and compounding upgrades. For nonpositive net or a required entry cost above balance, stop and repair the route. Compare median and slow routes to intended pacing on actual runs. Change one parameter and replay. Avoid thresholds copied across games.

Introduce one skill in safety, challenge it, combine with a familiar skill, then relax. Raise complexity through positioning, tells and strategic options. Before adjusting health or timers inspect camera, latency, impossible routes and missed information. Optional assistance must respect selected difficulty and competitive rules.

## Onboarding and returning players

Plan first impression, first input, understandable challenge, first success, meaningful reward and next goal within a genre-appropriate opening. Record time to control, mistaken taps, hints required and restarts locally in test notes. Show the next needed control near its action, allow replay or skip and fade prompts after demonstrated mastery. On repeated confusion add a contextual hint before escalating assistance. Returning players need previous progress, current objective, a quick recap and a safe resume. Check restarting during each tutorial step, skipping before a gate, switching controls and loading older saves. Remove redundant taps, unclear losses and replayed exposition.
