# Combat, AI and living worlds

## Combat

Reuse Invector equipment, damage and animation events where installed. Author damage, range, rate, spread, recoil, capacity, reload, projectile speed and feedback in shared definitions. Keep ammunition, timers and combo phase per runtime instance. Map attack intent → eligible state → resource commit → detection → one health owner → feedback. Include source, target, type, point, direction, region, amount and attack identity. Validate faction, invulnerability and life state. Deduplicate multiple hurtboxes by attack, target and intended hit window.

- Hitscan for immediate contact. First solve camera intent, then test muzzle-to-aim obstruction. For travel time use pooled projectiles where measured, sweep previous-to-current path and reset owner, lifetime and contacts when recycled.
- Targeting filters life, faction, cone, range and visibility. Score angular distance and player direction. Use target hysteresis and release on manual override or lost visibility. Keep optional slowdown separate from aim correction. Check aim past cover, target crossing and lock after death.
- Reload has one transfer point. Interrupt immediately before and after to catch duplication. Gate held fire by elapsed gameplay time with bounded catch-up. Recoil moves predictably and recovers without erasing player aim. Tie reticle spread to actual accuracy.
- Melee has wind-up, active window, impact and recovery. Author combo buffer expiry, cancel intervals, parry, block direction, dodge immunity and stagger priority on the same timeline. Close windows on interruption. Avoid global hit-stop writes that release another pause holder. Test at low and high frame rates and when an entire active interval occurs between samples.
- Cover needs capsule clearance, apparent versus actual peek line and exit path. For a finisher reserve both actors, reject invalid ground and recover on cancellation. Bound status stacking by source, expiry and refresh rules. Never leave a modifier on pooled reuse.

## Enemy decisions

Use FSM for simple guard loops, hierarchical states for shared interruptions, behavior trees for authored sequences with abort rules, utility scoring for competing goals with switching penalty, planning only when novel goal sequences justify bounded search. Use steering for local motion, scripted beats for tightly constrained encounters. Record target, last observation time, last known position, confidence and action reason per agent. Share sightings only through intentional group communication.

Cheap distance and angle filters precede occlusion queries. Stagger sensing. Increase awareness on evidence, decay suspicion, investigate heard positions, chase visible targets, search near last sighting then return. Test a target escaping behind a wall. Reserve attack opportunities to limit simultaneous threats, allocate cover positions, let some agents reposition or retreat and telegraph support calls. Difficulty changes reaction delay, positioning and coordination. Always retain readable counterplay.

For police, distinguish witnessed event, dispatch, pursuit, lost sight, search and cooldown. Escalate via verified incidents. Spawn support on valid unseen roads with attainable interception paths. Test changing vehicles behind cover, evasion during a mission and returning after search expires.

Bosses teach one readable tell before combining patterns. Chart reaction time, safe area and recovery window per attack. Stage transitions must handle lethal overkill, arena exit, pause, retry and duplicate reward risks. Avoid simultaneous patterns that remove all safe space.

## Navigation and crowd

Sample valid spawns near intended floor, check path connectivity and collision clearance. Check agent enabled and isOnNavMesh before SetDestination or ResetPath. Respect pending requests, distinguish complete, partial and invalid paths. Replan after material displacement or obstruction. Detect lack of progress over time, wait for temporary congestion, try alternate accessible approach then escalate to recovery. Handle links explicitly. Never warp visible actors merely to hide deadlocks.

Use interest zones and authored activity anchors with limited occupancy. Blend walk, wait, cross, chat, look, phone and sitting states using different phases. Nearby incident → look → move to reachable safety → cooldown → resume interrupted routine. Vary awareness, confidence and reaction time. Keep pedestrian crossings synchronized with road permissions.

## Gley and world streaming

Inspect installed Gley setup, road data, lane directions, junction links, stop lines, signal groups, agent obstacle masks, spawn visibility, vehicle prefabs, player target and supported priority APIs. Check baked data after road edits. Diagnose jams from front to rear: invalid target, blocked outgoing lane, conflicting signals, pedestrian reservation, stopped lead vehicle or insufficient gap. Change supported configuration before considering new behaviour.

Allow a vehicle to enter only when its exit has room where controls support it. Check following distance against approach speed, braking capability and reaction interval. Test mixed-length traffic, turning across lanes, lane merge, emergency response and blocked exits. Bound deadlock recovery. Recover hidden eligible agents through supported recycling only. Maintain mission vehicles and owned seats.

Scale by road capacity and local gameplay importance. Near agents keep collisions and perception. Medium agents decide less often. Distant agents can advance by route distance. Dormant agents retain essential identity. Separate visual culling from simulation. Use different promote/demote thresholds to suppress churn. Never demote a visible threat or active objective.

For streaming measure worst traversal speed × observed high-percentile load time plus margin to estimate preload distance. Verify peak memory with two cells resident. Pin active mission dependencies and crossed boundaries until handoff completes. Register lane links, AI navigation and spawn zones only after readiness. Test racing across a boundary during chase, reversing immediately, teleporting, cancelled loading and return from background. Profile navigation, visibility, animation, physics and allocation separately.
