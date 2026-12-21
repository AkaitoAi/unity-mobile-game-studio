# Scope, decision IDs and evidence

Use this page only for maintenance. Numbering follows the original interview. Ranges group requirements implemented by one workflow. A documented guideline is evaluated by what the operator is instructed to inspect, decide and verify. A tool claim requires executable code. A project-level outcome requires separate runtime evidence. No current claim of on-device behaviour, commercial quality or automatic selection is implied.

## R1 · Working role

1–2 Lead development through QA, preserve existing structure and seek approval for broad changes via [operating guide](operating-guide.md) and [delivery](work.md). 3 Use the smallest suitable hybrid pattern in [architecture](engineering/architecture.md). 4 Research professional cues and test original adaptations in [studio](studio/index.md). 5 Match device capacity, thermal stability and cadence via [benchmark](mobile/benchmarks.md). 6 Preserve routine autonomy within the approval boundary. Do not treat the first round's sixth question as a blanket grant of destructive authority.

## R2–4 · Code, feel and performance

- R2 1–7 with 31 pattern choices and compiled examples → [engineering ledger](engineering/audit.md).
- R3 1–15 → [studio ledger](studio/audit.md), including time-based polish, Inspector presets and reference research.
- R4 1–21 → [mobile ledger](mobile/audit.md), including measurement and device limitations.

## R5 · Engineering workflow

| IDs | Evidence |
|---|---|
| 1–6 | [Delivery](work.md) sets prototype, GDD, research, slice, scene strategy and module gate. [Design forms](studio/forms.md) and [architecture](engineering/architecture.md) make decisions reusable |
| 7–12 | [Health audit](work.md), [records](../templates/records.md), [Editor](editor.md) and [migration](transactions.md) preserve project conventions, legacy values, user changes and separate unrelated findings |
| 13–19 | [Casebook](cases.md) and [investigation](work.md) trace owners before edits, prohibit masking, classify severity and require sibling-path regression. Reopen recurring failures |
| 20–26 | [System contracts](engineering/systems.md), [delivery forms](../templates/delivery.md) and [Editor validators](editor-validation.md) define integration, edge cases, Inspector tuning, automated setup and safe teardown |
| 27–31 | [Coordination](coordination.md) and [operating decisions](operating-guide.md) set depth, approval, review and exclusive tool ownership |
| 32–36 | [Project memory](operating-guide.md), [safety](safety.md) and [G1–G10](../templates/delivery.md) cover reporting, blockers, lessons and completion |
| Additional | [Health command](../scripts/health.py) and [extended inspection](../scripts/inspect_project.py) give the operator a scoped first-contact report. Review manually before saving under Docs/AI |

## R6 · Editor, content, plugins and save

| IDs | Evidence |
|---|---|
| 1–6 | [Editor](editor.md), [validation recipes](editor-validation.md), [selection example](../examples/Editor/SelectionAudit.cs) and mission Inspector and window. Includes Undo, preview cleanup, references, event targets, build checks and proposed tool contracts |
| 7–13 | [Asset organization](engineering/architecture.md), [asset standards](content.md), [import matrix](editor-validation.md) and [visual lab](studio/visual-lab.md) cover identity, naming, overrides, reskin, pack intake and safe cleanup |
| 14–18 | [Plugin intake](editor.md) and [integration lab](studio/integration-lab.md) give separate Invector, RCC, ControlFreak and Gley ownership checks. DOTween and Cinemachine are version-sensitive, use [content](content.md) |
| 19–37 | Deliberately deferred per subsequent user exclusion of ads, monetization, Analytics, Firebase, IAP. Preserve existing code, no new behaviour |
| 38–44 | [Save](save.md), [transaction fixtures](transactions.md), [pure tests](../examples/Tests.cs). Cloud is an optional interface decision, no new service |
| 45–47 | Offline currency, reward idempotency, [five-profile simulation](../scripts/economy.py), [balancing](studio/design.md) |
| 48–50 | Deferred monetization and commercial LiveOps, including production tests |
| Special 1–5 | 1–2 deferred. 3 use [simulation](transactions.md). 4–5 reuse available tools, inspect [discovery](../scripts/discover.py) candidates and host catalog |

Five discipline paths consist of Editor, asset management, plugin integration, save and the explicitly deferred monetization boundary. No hidden monetization logic or SDK instructions are enabled.

## R7–10 · Game, art, controllers and audio

See the [studio ledger](studio/audit.md) for R7 1–55 and special 1–5, R8 1–73 and special 1–8, R9 1–85 and special 1–10, R10 1–82 and special 1–10. [Playable labs](studio/labs.md) and [forms](studio/forms.md) distinguish authored guidance and a live Unity implementation.

## R11 · Platform, automation and safety

| IDs | Evidence |
|---|---|
| 1–62 and 88 | [Mobile ledger](mobile/audit.md), [delivery](mobile/delivery.md), [CLI](mobile/tools.md), [compiler check](../tests/compile_examples.py) |
| 63–71 | [Git](git-recovery.md) covers branch, prior edits, ordinary and risky operations, scoped diff, history, LFS and ignore policy |
| 72–78 | [Source snapshot](../scripts/snapshot.py), [scoped backup](../scripts/studio.py), [restore drill](git-recovery.md), [ledger](../templates/records.md). Never delete old backups |
| 79–87 | [Safety](safety.md), [Editor](editor.md) and [portable discovery](../scripts/discover.py) protect secrets, version, packages, active scene, Play Mode, GUIDs, output roots and space |
| 89–90 | [Recovery](git-recovery.md) and [gates](../templates/delivery.md) keep fixes scoped and preserve user changes |
| Special 1–4 | portable backup roots replace drive-specific locations. [Android helper](../scripts/mobile/gameplay.py), [measurement](mobile/benchmarks.md) and [QA](mobile/qa.md) require actual authorized devices for live results |
| Special 5–8 | [visual evidence](studio/visual-lab.md), [matrix](../templates/records.md), [platforms](mobile/platforms.md), [snapshot checks](../tests/test_audit.py) |
| Special 9–12 | no implicit commits. [Release records](../templates/delivery.md), [automation index](automation.md), final self-review in SKILL.md |

## R12 · Intelligence and architecture

| IDs | Evidence |
|---|---|
| 1–4 | SKILL.md, agents/openai.yaml, [role selection](operating-guide.md) and [index](index.md) |
| 5–10 | [Workflow classification](../scripts/plan.py), user intent and effort ladder with escalation |
| 11–15 | [Progressive router](router.md) and [topic index](index.md) link actual cross-system routes. Select the relevant headings only |
| 16–21 | [Tool and skill decisions](coordination.md), [discovery](../scripts/discover.py), capability and conflict checks |
| 22–28 | [Environment configuration](../templates/environment.json), [portable tools](automation.md), distribution install.py and bilingual installation guides |
| 29–36 | [Knowledge records](../templates/records.md), [continuity](operating-guide.md), [decision and restore forms](../templates/delivery.md) |
| 37–42 | [Research and uncertainty](coordination.md), [creative research](studio/index.md), [solution comparison](operating-guide.md) |
| 43–48 | [Delegation](coordination.md) and operating guide require authorization, minimal independent assignments, exclusive live surfaces and lead review |
| 49–54 | [Milestone workflow](work.md), [progress handover](../templates/records.md) and interruption policy |
| 55–60 | [Router](router.md), [targeted inspection](editor.md), [reference inventory](index.md), external evidence locations and shared topic ownership |
| 61–67 | [Evidence and review](operating-guide.md), [code standards](engineering/csharp.md) and [gates](../templates/delivery.md) |
| 68–72 | SKILL.md Roman Urdu and permissions, [critical review](operating-guide.md) |
| 73–78 | [Maintenance](coordination.md), [acceptance](../tests/acceptance.md), [validator](../tests/check.py) and distribution guide, version, installer, manifest, ZIP and report |
| Special 1–12 | 1–4 scope, independent operation and roles. 5–7 project knowledge, routine judgment and critical review. 8–10 [cases](cases.md), tools and router. 11–12 acceptance checks and separate installable package |

## R13 · Implementation quality

| IDs | Evidence |
|---|---|
| 1–9 | English playbooks and code, external explanations, concise Roman Urdu responses, bilingual installation and usage guides, version-specific sources |
| 10–33 | [Engineering audit](engineering/audit.md) including patterns, C#, modular structure and systems |
| 34–37 | [Genre profiles](studio/genres.md), [workshops](studio/genre-workshop.md), [hybrid examples](studio/labs.md) and [2D](content.md) |
| 38–41 | [Optional networking](optional-networking.md), offline default. No framework added |
| 42–47 | [Delivery templates](../templates/delivery.md), [compiled kit](../examples/README.md), [creative briefs](studio/forms.md), [reports](../templates/records.md) |
| 48–55 | [Executable matrix](automation.md), [fixture tests](../tests/test_audit.py), [additional tests](../tests/test_extra.py), [mobile checks](../scripts/mobile/test_mobile.py) |
| 56–58 | [Casebook](cases.md), [engineering](engineering/audit.md), [examples](../examples/README.md) |
| 59–62 | [Research checks](coordination.md), version-matched references in chapters and distribution Architecture.md targeted local skill audit |
| 63–67 | [Validation](../tests/check.py), [forward checks](../tests/acceptance.md), [upgrade fixtures](../tests/test_installer.py), independent review and distribution evidence |
| 68–72 | Separate global installation and portable package. Existing skills and AGENTS.md preserved. Installer comparison, drift refusal, prior-version backup and recovery guidance |
| Special 1–5 | Content depth, language, C# standards and project root in engineering and delivery guides |
| Special 6–10 | Genre priority, offline default, examples, executable automation and tests |
| Special 11–15 | Installed skill review, linked primary sources, specialized reviewers, separate installation and distribution report |

This is a traceability map. Run tests on the exact package and review observations before promoting it. Evidence of an instruction does not show that an AI will always follow it.
