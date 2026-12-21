# Git review and restoration

## Inspect and preserve

Run from the resolved project root. Inspect repo root and actual worktree before assuming the Unity folder is the whole repository. Use these read-only probes with trusted local tools. Inspect specific paths if the repository is large.

    git rev-parse --show-toplevel
    git --no-optional-locks status --short --branch
    git diff --stat
    git diff --cached --stat
    git diff --no-ext-diff --no-textconv -- Assets/_Project
    git diff --cached --no-ext-diff --no-textconv -- Assets/_Project
    git log -5 --oneline -- Assets/_Project
    git check-attr filter diff merge -- Assets/_Project

Check actual attributes against each changed binary. If Git LFS is configured, confirm that source assets contain their content and not just pointers. Compare the paths tracked by LFS with editor import failures. Do not rewrite history or automatically fetch private content. Inspect existing ignores with git check-ignore -v on a concrete generated path. Never ignore all .meta or asset types. Record unexpected generated changes before editing. For nested repositories check each project's root. A path outside a subfolder can still alter a shared assembly or package.

Choose the existing branch workflow. Propose a dedicated branch before major risky changes. No automatic stash, stage, commit, merge, rebase, reset, force-push, deletion or external upload. When commits are authorized, keep a functional unit together including metadata and targeted tests. Use existing convention or a subject such as fix(camera) with observed symptom, not speculative FPS impact. Inspect the staged diff and test scope before submitting. Restore no unrelated changes.

## Snapshot and isolated rehearsal

For one asset use studio.py backup with explicit files. For broad work run these from the skill folder. Always choose a new private destination on an authorized volume outside active projects.

    python -B scripts/snapshot.py source PROJECT SNAPSHOT
    python -B scripts/snapshot.py source PROJECT SNAPSHOT --write
    python -B scripts/studio.py verify SNAPSHOT
    python -B scripts/snapshot.py recover SNAPSHOT EMPTY_NEW_FOLDER
    python -B scripts/snapshot.py recover SNAPSHOT EMPTY_NEW_FOLDER --write

Pause active writes before copying. Check SnapshotScope.json for excluded files and the final consistency check. Reject incomplete folders. The source utility enumerates files in Assets, Packages, ProjectSettings and optional Docs. It rejects linked inputs, omits known sensitive names, checks space, verifies byte hashes, and checks the file list again. Inspect all inclusions and exclusions first. Filename heuristics cannot detect secret content. Do not use the broad snapshot if private data is embedded in unapproved files. Handle ACLs, external dependencies, signing files, ignored configuration, submodules, LFS content and platform permissions separately. No generated directories, empty folders or filesystem permissions are reconstructed automatically. Unknown additional source roots need explicit file snapshots. This is a source recovery aid, not a complete disk backup.

Before a restore verify the local trusted manifest and compare its path list with the task ledger. Recovery writes exclusively to a new directory. Refuse overlapping destinations. For partial restores overlay only after identifying later edits and obtaining approval where needed. Compile with the original Editor, inspect asset import, open a representative scene and run the old-save and current-save paths. On a failed hash check stop and retain both copies.

## Post-change gate

Review diffs, untracked assets, pairwise GUID changes, packages, project settings, build scene order, prefab overrides and protected paths. Confirm no temporary state or newly introduced sensitive files. Compare the set of touched files against the original plan. Re-run the original failure and a sibling path after any correction. Document verified revision, source map, snapshot location, size, checksum, restore rehearsal and retention decision in Docs/AI/Backups. Report disk usage before proposing cleanup. No expiry rule deletes old backups automatically.
