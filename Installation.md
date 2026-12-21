# Unity Mobile Game Studio 1.1.4

Extract the whole ZIP into a new folder outside your Unity project. Keep install.py, manifest.json and unity-mobile-game-studio together. Use a trusted Python 3.10+ installation. No pip packages are required. From the extracted directory run

    python install.py
    python install.py --install
    python install.py --verify

The first command checks the package and prints its destination. The second stages a verified package outside discovery, then adds the new skill folder under CODEX_HOME/skills or the current user's .codex/skills. The third compares installed files to the packaged manifest. On Windows py can replace python. If your host uses another discovery directory, pass --skills-dir with that parent directory to each command. Use a fresh host session after installation. Explicit invocation avoids confusion with similarly named skills.

Manual install is also supported. Copy only the entire unity-mobile-game-studio folder into the appropriate skills directory, then verify with the same parent. Do not copy the samples into a game's Assets folder. File digests detect accidental changes. They do not authenticate an untrusted download.

For a stock 1.0.0, 1.1.0, 1.1.1, 1.1.2 or 1.1.3 upgrade run python install.py --compare first. Review changed paths. With explicit upgrade authorization run python install.py --upgrade and then python install.py --verify. This requires a writable skill-backups directory beside the skills parent on the same volume. The installer preserves the exact original folder there, checks the previous manifest and refuses any drift. If interruption occurs inspect the reported installation and backup folder before any retry. To roll back, preserve the current copy externally before restoring the original folder to its prior location with user authorization. Verify with the old distribution. No rotation or automatic deletion.

For custom versions first verify the incoming package in an isolated location. Compare CHANGELOG and local modifications. Preserve any existing installation in a verified external backup. Only after approval move the old folder outside discovery and install into the now vacant location. Reapply compatible local preferences separately. Run the checks in Validation-Report.md and verify a fresh session. For rollback preserve the failed installation separately, then restore the exact prior directory and verify using its own manifest. The installer refuses direct overwrites. If interrupted, retain the partial folder for inspection.

If discovery fails inspect the printed path, current user, host skill inventory, explicit invocation and duplicate names. A file-level pass does not prove host activation. For scripts see the project and mobile command references in the installed skill.

## Automatic Unity routing

After installation or upgrade, opt in to loading the skill even when the Codex skill catalog is truncated. Review [the exact rule](unity-mobile-game-studio/references/global-routing.md) first. This changes the active global Codex AGENTS.md. Existing instructions are backed up before adding the rule. A conflicting custom rule or active override stops the operation.

    python install.py --enable-routing
    python install.py --check-routing

Start a fresh Codex session. Ask a Unity question without naming the skill and confirm a successful SKILL.md read in the session log. The check command verifies configuration only. To undo, remove just the exact added section or restore the reported backup after comparing later edits.

Run `python install.py --enable-routing` after upgrading to add the local reader preference with backup. Check with `python install.py --check-routing`. Existing routing remains valid.
