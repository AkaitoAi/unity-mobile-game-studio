# Change safety and recovery

## Before mutation

Resolve the actual workspace and repository root. Inspect applicable AGENTS.md, current branch, staged and unstaged diff for affected files, untracked files, LFS attributes, disk space and Editor dirty state. Respect existing changes. A Git working tree alone does not protect unsaved scenes or modified files. Never stash, reset, restore, clean, stage, commit, push, merge or rewrite history without the relevant authorization. Avoid saving unrelated scenes. Never edit C# in Play Mode. Check the editor instance belongs to the intended project. If a running user's session blocks an edit, continue read-only investigation.

Choose external storage using project/user configuration or an authorized writable destination outside the project. No fixed drive. Keep builds, captures, downloads, backups and configurable caches away from active sources. Never relocate existing installations or caches by default. If location is ambiguous and material, ask. Avoid sync and public directories for private data.

## Snapshot decision

For clean tracked localized changes record base commit and relative paths. Snapshot original uncommitted or non-Git files and every major or risky change including binary scenes, settings and related metadata. Use [backup](tools.md). Verify size, hashes, relative mapping and free space before editing. Register new files separately. Store ledger at Docs/AI/Backups/BackupLedger.md. For full source recovery include Assets, Packages, ProjectSettings, Docs and required local configuration. Check submodules and actual LFS payloads. Exclude regenerated Library, Temp, Obj, caches and builds. Keep secrets in their approved secure store. Never put keys, tokens, credential files, signing passwords or private logs in reports or commits.

## Recovery drill

Restore into an isolated copy first. Match revision and check later user edits. Compare the saved hash against the source snapshot, strip only the final .original suffix and restore matched pairs including .meta. Reopen with the original Unity version, verify GUIDs and imports, compile and exercise the same scenario. Check migration compatibility before rolling back code over newer data. Stop on mixed revisions or a hash mismatch. For assistant-introduced failures revert only owned hunks if safe. Obtain approval before overwriting user work, deleting assets, purging backups, clearing caches or resetting save data.

## Review

Inspect name-status and scoped diffs including untracked assets, scene YAML churn, settings, package lock and generated files. Confirm no Editor test object or diagnostic logging survives. Ignore rules should cover generated IDE output, Library, Temp, Obj, Logs, UserSettings, profiling captures and private credentials, preserving Assets, metadata, ProjectSettings and required package configuration. Evaluate large binary LFS tracking with existing repository policy. History migration needs separate approval. Prefer a small reviewed branch for high-risk work when authorized. Use existing commit conventions or e.g. fix(input) with concise behaviour and reproduction details.
