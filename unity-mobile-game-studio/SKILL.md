---
name: unity-mobile-game-studio
description: Develop, update, diagnose, reskin, profile and verify Unity mobile games for Android or iOS, including Roman Urdu requests for C#, Invector, RCC, Gley, ControlFreak, gameplay, mobile UI, scenes, builds and game design. Exclude unrelated C#, native apps, desktop-only projects and monetization work.
---

# Unity Mobile Game Studio

Prioritize project structure, code ownership, player feel and sustained mobile performance. Default to original offline single-player games. Answer in Roman Urdu in 3–5 lines for routine results. Use English technical reports, identifiers and paths. Write no comments inside generated code. Explain logic externally.

## Route by outcome

1. Identify the requested result, constraints, intended platform, observable pass condition and risk. For questions answer directly. For small local edits work directly. For complex work share a short plan and track independent milestones. Ask only where an unresolved choice changes the result or requires approval.
2. For mixed requests use [classification and gates](references/operating-guide.md) and the optional scripts/plan.py shortlist. Use the [workflow router](references/router.md) to load only relevant entries in the [topic index](references/index.md). Combine a symptom route with the owner and verification routes. Prefer observed project behaviour over a stale note. Use [delivery workflows](references/work.md) for a new project, significant feature, audit or recurring bug. Use [Editor and asset safety](references/editor.md) before scene, asset or importer changes and [persistence](references/save.md) before changing progress.
3. Inspect project guidance, shared configuration, Git state and installed tools. For changes apply [safety and recovery](references/safety.md). For automation use the [capability map](references/automation.md) and [project commands](references/tools.md). On first meaningful project contact save a scoped health audit in Docs/AI/ where writes are allowed. Use [templates](templates/records.md) selectively. Respect read-only requests.
4. Inspect scene and prefab hierarchy, Inspector, imports, overrides, references and UnityEvents before editing scripts. Trace all readers, writers, callbacks, initialization, editor substitutes and teardown. Check asmdefs, package APIs, plugin settings and relevant serialized data. Verify actual wiring. GUID presence alone proves nothing about execution.
5. Fix the originating defect. Reuse the existing owner, configuration or supported extension. Preserve serialized data, APIs and working behaviour. New projects use Assets/_Project/ by category with feature subfolders. Existing layout wins on updates. No forced migration. No C# edits during Play Mode. Keep player-facing tuning serialized.
6. Verify scoped diffs, compile batch C# changes with project Roslyn references, verify exit code zero and Unity Console, then exercise intended paths and interruptions. Mark changes Unverified until Play Mode or device verification. Report actual coverage, limitations and next recommendation. Never infer FPS gains or crash resolution from compilation or static checks.

## Invariants across routes

- Never change Unity version, SDKs, Packages/ or pipeline to fix an issue without explicit approval. Preserve protected folders, MaxMediation, AdmobManager, AdsController, Firebase, IAP and services. AdsWrapper is project-owned. Ads, monetization, Analytics and Firebase work remain outside this edition. Record discovered concerns separately. Check existing pause interactions without changing those integrations.
- Use Inspector first for Invector, RCC, Gley and ControlFreak. Require demonstrated absence of a setting or supported extension, side-effect explanation and approval before permitted vendor edits. Report Layers and Collision Matrix impact before applying.
- Keep one holder-based pause authority. Pause and ad paths must hold timeScale at zero and pause audio until last release. Keep main gameplay Camera enabled, preserve and restore its cullingMask when hiding rendering. UI panels stay active with CanvasGroup, open and close animations, interaction and raycast gates. Use unscaled UI timing during pause. Route scene changes through the existing async loader.
- Fix wiring before guards. Cache in Awake/Start, use explicit Unity object null checks, never ?. or ?? on UnityEngine.Object. Resolve child hits via TryGetComponent or GetComponentInParent. Check both index bounds, nonempty random pools and remove backwards. Sample NavMesh spawns and verify isOnNavMesh before destination/reset. Balance listeners, stop coroutines and invokes on disable, link DOTween to gameObject or kill on destruction. Avoid hot-path logs and normal-event errors.
- For swaps use unity-content-replacement and its relevant asset guidance when available. If a project explicitly requires an unavailable skill, locate it or report the dependency. Never assume another PC has this machine's tools.
- Research professional references for polish. Keep feedback proportional, preserve input and physics, and test reduced motion. Prefer stable 30 FPS on low and 60 on capable devices, validate actual frame times. No iOS high-tier gate requiring eight CPU cores. Preserve Android thresholds.
- For long work use [coordination and maintenance](references/coordination.md). Continue safe independent work through blockers. Keep existing user edits and never claim tests that did not run.

