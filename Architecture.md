# Architecture and boundaries

SKILL.md contains the shared contract. The workflow router maps an outcome to evidence and acceptance. The index leads to grouped chapters rather than loading an entire handbook. scripts/plan.py prioritizes read-only scope, first evidence, follow-up and verification. scripts/route.py is an optional English and Roman Urdu keyword shortlist. The model and actual project evidence determine the final selection. A keyword never performs a write.

The source of truth for serialization is the Editor playbook, for layout the engineering architecture, for device cost the performance playbook and for transactions the persistence playbook. The studio chapters compose game design, genre, controllers, world simulation, feel, art, interface, audio and story. Forms and examples are copied selectively. Tests cover deterministic helpers separately from behavioural rubrics. Project-specific state stays in Docs/AI/ where allowed. No service, background agent, custom package or automatic repository hook is installed.

## Installed-skill audit at authoring

Inspected a local inventory of 466 skill records in the agent skills tree, with targeted description and guidance review rather than a line-by-line review of every skill. No original instructions were replaced.

| Candidate | Use | Boundary |
|---|---|---|
| unity-cli and unity-pipeline | Editor discovery, command negotiation and captures | actual connected version and capabilities decide |
| unity-content-replacement | typed asset swap and dependency mapping | preserve local references and verify the actual instance |
| unity-performance and csharp-zero-gc | allocation and profiling hypotheses | evidence on target hardware |
| diagnosing-bugs | reproduction and hypothesis testing | Inspector and all writers take priority |
| new-unity-project | bootstrap planning | omit vendor, service and monetization defaults |
| open-game-skills dispatcher and 3d-games | cross-topic routing and discipline cues | studio works without those trees |
| unity-mobile-development and unity-mobile-studio | older overlapping local descriptions | separate names retained, explicit invocation recommended |

The only mandatory runtime for the packaged Python utilities is the standard library. Production operations may require matching tools. References cite platform and professional sources near relevant decisions. Confirm installed-version documentation before relying on a version-sensitive API.
