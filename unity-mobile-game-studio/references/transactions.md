# In-game economy, save formats and offline play

This module concerns gameplay resources. Store purchases, revenue, campaigns, analytics, Firebase and ad decisions remain outside this version. Follow [persistence](save.md) and the existing project owner.

## Map before changing data

Trace from new game/reset, continue, mission result, upgrades, checkpoint and settings through in-memory mutation, serialization and restore. Search string keys and compiled constants, data callbacks, path derivation, file adapters, platform guards and test substitutes. Record operating profile, schema and catalog revision separately. A renamed package or company path can leave a valid old file behind. Compare both locations before blaming serialization. For preferences follow the existing settings service. Use application-private storage for structured progress. Never persist live scene object IDs as inventory identity.

| Field | Owner and invariant | Backward check |
|---|---|---|
| profile and slot | select exactly one active slot before subscribing | changing accounts cannot present another profile's data |
| revision and schema | increase committed revision once per durable write | retain unknown newer schemas byte-for-byte |
| wallet | nonnegative, bounded quantity per resource | reject overflowing amounts, never silently mint on recovery |
| owned items and equipment | stable catalog IDs, equipped must be owned | remap discontinued IDs using approved table, preserve original |
| mission state | mission version, accepted objective IDs and selected branch | old checkpoints resolve a valid scene anchor |
| tutorial and comfort | preserve language, volume, controls and motion preferences | gameplay reset keeps settings by agreed policy |
| claims | stable source, run and milestone key | repeated reward screen or retried write cannot duplicate |

## Worked recovery example

An old save uses nextLevel=4 in a one-based track. The new model records completedLevels=3. Preserve the original profile, validate the upper bound for the historical catalog, upgrade a copy and round-trip it. Loading the migrated file a second time must leave three completed levels. A missing critical field must not silently deserialize as zero and erase progress. Use the approved migration table for branching games. See [Progress and tests](../examples/README.md).

Inject failure at these boundaries in a disposable fixture. Before temporary write the previous file remains authoritative. During writing, a truncated sibling fails validation. After flush but before replacement, use the documented commit marker policy rather than a newer file timestamp. After replacement but before UI response a replay must see the existing claim. If all generations fail, stop writes and offer explicit recovery. Check platform support for replace and flush. Recover from the last valid version only after reconciling the intended commit and any later player progress.

## Simulation and balance

Use [economy.py](../scripts/economy.py) with [a five-profile input](../templates/economy.json). The model counts attempts until first affordability, including optional failure income. It assumes independent outcomes at the configured win probability, constant attempt duration, no concurrent earnings and one purchase. Collect observed duration and success rates separately. A profile is a hypothesis. Investigate unreachable cases before adjusting rewards.

Calculate net value per successful attempt, expected earnings per minute, and time to a meaningful upgrade. Compare beginner and expert percentiles, the chance of reaching the attempt limit and the effect of a single tuning change. Example: a short route with 60 coins per success in 90 s and a 0.75 win probability yields 30 expected coins/minute without failure pay. A 300-coin upgrade needs five successes. A long failure restart adds time while leaving the reward unchanged. Consider shortening retry before increasing amounts. Playtest the result and examine whether progression gates still teach mastery. Changing the sample file never edits game balances.

## Platform and extension decisions

Local protection should use trusted platform storage for sensitive state where available. A local digest detects damage but confers no player entitlement. Do not embed secrets or make a device file authoritative for online ownership. For existing synchronized progress, persist stable local operation IDs, separate account and guest slots, keep a visible pending state, compare revisions before overwriting, and require an explicit conflict rule. Preserve both versions on an unresolved choice. Test switching accounts offline, reconnect during save and rollback with pending operations. Do not add an online dependency to an offline project.
