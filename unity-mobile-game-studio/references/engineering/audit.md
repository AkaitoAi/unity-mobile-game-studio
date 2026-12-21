# Engineering coverage ledger

Scope is Round 2 and the engineering portion of Round 13. Guidance means an implementation decision is documented. Compiled means the example passes Roslyn compilation. Neither status establishes runtime behaviour in a project. Links use skill-relative files. Consult [architecture](architecture.md), [patterns](patterns.md), [C#](csharp.md), [system contracts](systems.md), [example setup](../../examples/README.md) and [pure checks](../../examples/Tests.cs).

## Round 2 decisions

| ID | Guidance evidence |
|---|---|
| 1 | Architecture covers pluggable composition, feature boundaries, presentation → domain dependencies and mixed state/data/event models. Choose only what fits complexity |
| 2 | Patterns manual DI and SpeedProfile factory demonstrate Inspector and constructor wiring |
| 3 | Patterns Observer and Health.Changed cover typed notifications. Use an existing project event channel for independent serialized listeners across scene boundaries only if its reset lifetime is defined |
| 4 | Architecture category ownership and Missions subtree |
| 5 | Architecture assembly migration and reverse callers |
| 6 | Architecture preserves serialized wiring, C# field migration and incremental verification |
| 7 | Architecture exportable module inventory and disposable import test |

Pattern matrix includes 31 decisions with examples, use, avoid, cost and verification. No blanket pattern requirement.

## Round 13 engineering items

| ID | Evidence |
|---|---|
| 10 | C# ownership, readable APIs and private runtime state |
| 11 | Architecture and patterns apply SOLID through single ownership, substitutable policies, narrow contracts and dependency inversion. Keep related behavior cohesive, hide mutations, avoid surprise side effects, remove duplication only for a shared rule and decline speculative features |
| 12 | C# naming conventions, inherited project style first |
| 13 | C# member order from constants to handlers |
| 14 | CheckpointRun private serialized inputs and read-only Remaining |
| 15 | MissionDefinition data, Checkpoints rules, CheckpointRun Unity boundary |
| 16 | C# responsibility review. Split unrelated lifecycles and hidden state writers before addressing long parameter lists, repeated branches or deeply nested control flow |
| 17 | Patterns matrix includes all advanced rows Builder through Type Object, including Flyweight and Decorator |
| 18 | C# collections table |
| 19 | C# costs, nearest selection and grid density |
| 20 | C# lifetime and cancellation guidance, LatestRequest stale completion test |
| 21 | C# Jobs scheduling, Burst requirements, DOTS decision |
| 22 | C# allocation sources, retention and comparative profiling |
| 23 | C# static lifetime and disabled reload verification |
| 24 | C# serialized rename, managed reference, prefab and collection migration |
| 25 | Architecture root and populated categories |
| 26 | Architecture Missions subtree |
| 27 | C# project namespace fallback |
| 28 | Architecture assembly selection and checks |
| 29 | Architecture standalone module import test |
| 30 | C# limited responsibility helpers. Group shared helpers by proven purpose such as math, physics, collections, timing, serialization or validation |
| 31 | Systems table covers 26 common contracts with specific failure probes |
| 32 | Systems table covers 22 specialized contracts and integrated transaction exercise |
| 33 | Architecture reuse sequence before a new owner |
| 43 | Compiled template inventory below |
| 57 | C# allocation example contrasts sorting with a one-pass nearest lookup, tie behaviour, null and empty cases |
| 58 | Compiled feature examples below. Unity runtime remains unverified |

## Example inventory and validation

| Requested template | Files and behaviour |
|---|---|
| Lifecycle, typed event, UI presenter | CompletionPresenter.cs and CheckpointRun.cs synchronize state and balance subscriptions |
| State machine, health and damage, pooling, pause, async loading, migration | Rules.cs contains Seat, Health, Pool, PauseHolds, LatestRequest and Progress. PauseClock.cs connects holds to Unity |
| ScriptableObject and data-driven objective | MissionDefinition.cs builds a per-run Checkpoints model |
| Interaction | CheckpointInteraction.cs validates distance and active owner |
| Input context | InputContexts.cs supports out-of-order release |
| CanvasGroup | PanelFade.cs handles reversal and unscaled timing |
| Settings, strategy, tuning and factory | Tuning.cs and SpeedProfile.cs create independent ramps |
| Validation, Editor window and Custom Inspector | Editor/MissionWindow.cs and Editor/MissionInspector.cs inspect asset IDs |
| Unit and Play Mode tests | Tests.cs console checks and Checks/PanelSmoke.cs coroutine fixture |

Unity 2022.3.62f3 bundled Roslyn compiled the reference files, including Editor and Checks, against Unity and Mono framework assemblies with exit code 0. Mono executed 27 assertions. This isolated compile does not establish editor assembly placement, runtime Inspector configuration, Play Mode, IL2CPP, target device performance or integration with third-party controllers. Follow the example setup for these checks.
