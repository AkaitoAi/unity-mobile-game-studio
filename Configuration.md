# Local configuration

Copy [the template](unity-mobile-game-studio/templates/environment.json) to a private local configuration folder. Leave unknown paths null. Use machine-provided absolute paths or environment variable references and escape backslashes in JSON. Pass this file explicitly with studio.py env --config. The command reports resolved values. Build, backup and device commands take explicit paths. The file does not grant permission or silently redirect writes.

Tool discovery checks PATH and SDK variables. Use scripts/discover.py --project PROJECT --hub EDITOR_DIRECTORY to probe version-specific candidates. Inspect Hub installations for the exact recorded Editor and installed modules. Use --adb for an explicit trusted platform tool. Choose writable external locations separately for backups, builds, profiling and caches. Confirm disk capacity at the destination. No machine account, Unity version, device serial, drive or project path is required at authoring time.

Python helpers run independently from the model. PowerShell is optional. C# compilation requires the correct compiler and project references. Device capture needs an authorized Android device. Native iOS build and device checks require the appropriate Apple toolchain. Changes to platform settings, packages, user data, other skills and external publishing remain separate decisions.
