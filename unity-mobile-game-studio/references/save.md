# Progress, inventory and persistence

## Owner and format

Trace keys, storage path, save slot, bootstrap/load order, currency writers, checkpoint commits and reset behavior first. Preserve old player data. Get approval for format migrations. Use existing storage for preferences. For structured saves identify schema version, profile ID, monotonically increasing revision, stable content IDs, mission phase, inventory quantities, pending operations and granted reward IDs. Never persist scene instances or localized names as identity. Persist settings independently where player reset should preserve comfort options. Local checksums detect accidental damage only.

## Example transaction

For a one-time race reward key by profile, race and milestone. For a replayable reward use a persisted run ID. Obtain completion from mission authority. Validate active run, requirement, prior ledger entry and arithmetic bounds. Compute the next balance, unlock and claim marker on a copy. Save the new snapshot through a serialized queue. After durable success replace live state and notify presentation once. On failure retain the prior state and retry the same identifier. Keep animation and UI callbacks free of reward grants. Repeated network or scene callbacks must resolve to the same outcome. Test restart between save and presentation.

## Storage failure drill

Use platform-supported storage under the app's persistent data location. Write a temporary sibling on the same filesystem, flush and validate by reading it back. Preserve a last known good revision and use a platform-tested atomic replacement where available. Verify fallback semantics on target devices. Never remove the only good copy first. Serialize writers and ignore late completions from an older revision. Save on important commits, checkpoints and backgrounding, coalescing noncritical settings writes. No quit-only strategy. Test storage exhaustion, truncated temporary file, missing primary, invalid quantities, incompatible future schema, corrupted backup and repeated load. Quarantine damaged data without overwriting it. Offer recovery before an irreversible reset.

## Migration

Use a sanitized old save fixture per supported version. Validate types and ranges before converting. Apply deterministic one-version steps to a copy. Validate invariants after every step, including stable IDs, duplicates, removed catalog items, inventory caps and total value. Preserve unknown future data by rejecting incompatible writes. Compare first and second loads. Run old build → update → resume → gameplay → save → restart. A downgrade may require the preserved old snapshot. Verify rollback before deployment.

## System recipes

| Feature | Source of truth and transition | Counterexample to test |
|---|---|---|
| Inventory, crafting | validate capacity and ingredients together, debit and credit atomically | full bag or double tap consumes nothing |
| Equipment, customization | catalog eligibility, stable slot IDs, commit after validation | removed cosmetic falls back without deleting ownership |
| Skills, abilities | prerequisites, action reservation, cast, cooldown, cancellation policy | disable during wind-up cannot double spend |
| Buffs, status | unique source and stacking policy, derive current stats from base and active modifiers | remove in reverse order, pause and resume |
| Missions, achievements | accepted trigger IDs, ordered prerequisites, one completion transition | reload just after final objective |
| Checkpoints, unlocks | persist valid world anchor and unlocked IDs | scene updated with removed spawn |
| Shop, garage | in-game currency balance and ownership in one transaction | repeated equip never repurchases |
| Construction | snap preview, validate occupancy and resources at commit | two requests target one cell |
| Tutorial, notifications | persistent step and once-only flags, disposable views | scene unload before acknowledgement |
| Replay | versioned input or snapshots and explicit time source | non-deterministic physics needs correction snapshots |

Cloud progress is optional and out of current implementation scope. For an existing integration preserve account separation, revision checks, offline queue and conflict handling. Never silently merge balances or replace newer progress by wall-clock time.
