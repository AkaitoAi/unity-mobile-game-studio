# Unity Mobile Game Studio

**Skill and installer v1.2.1**

[Project memory](unity-mobile-game-studio/references/project-memory.md) stores concise decisions and evidence in Docs/AI/Memory inside each Unity project. Existing stock v1.1.4 or v1.2.0 users run `python install.py --compare`, review the changes, then `python install.py --upgrade` and `python install.py --verify`. Previously enabled direct routing remains valid.

A portable Codex skill for building, updating and testing Unity mobile games on Android and iOS. It covers scene and prefab diagnosis, C# architecture, game feel, mobile performance and QA. User-facing replies default to Roman Urdu. Technical guides are in English.

## Install

Download and extract the repository or clone it, then run these commands from the repository root with Python 3.10 or newer.

```sh
python install.py
python install.py --install
python install.py --verify
```

The first command checks the package and shows the destination. The installer adds a separate skill directory and refuses to overwrite an existing install. For updates see [installation](Installation.md) or [Roman Urdu instructions](Installation-Roman-Urdu.md).

Open a fresh Codex session in a Unity project and try this prompt.

> $unity-mobile-game-studio Review my Unity project for mobile performance risks. Keep the audit read-only and prioritize measurable issues.

## Explore

- [Usage guide](Usage-Guide.md) · [Roman Urdu guide](Usage-Guide-Roman-Urdu.md)
- [Playbooks](unity-mobile-game-studio/references/index.md) · [C# examples](unity-mobile-game-studio/examples/README.md)
- [Automation commands](unity-mobile-game-studio/references/automation.md) · [Configuration](Configuration.md)
- [Validation results and limitations](Validation-Report.md) · [Changelog](CHANGELOG.md)

Run local checks with `python -B unity-mobile-game-studio/tests/run.py --distribution .`. Unity and Android tools are needed only for the corresponding workflows. Keep the skill outside your game's Assets folder.

## License

[MIT](LICENSE). Third-party tools and Unity plugins are not bundled.

## Automatic Unity routing

After installation or upgrade, opt in to loading the skill even when the Codex skill catalog is truncated. Review [the exact rule](unity-mobile-game-studio/references/global-routing.md) first. This changes the active global Codex AGENTS.md. Existing instructions are backed up before adding the rule. A conflicting custom rule or active override stops the operation.

    python install.py --enable-routing
    python install.py --check-routing

Start a fresh Codex session. Ask a Unity question without naming the skill and confirm a successful SKILL.md read in the session log. The check command verifies configuration only. To undo, remove just the exact added section or restore the reported backup after comparing later edits.
