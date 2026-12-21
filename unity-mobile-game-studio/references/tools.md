# Portable project CLI

Run from the skill folder using a trusted Python 3.10+ executable. On Windows use python or py. All commands below use illustrative arguments. Replace PROJECT with the actual root containing Assets and ProjectSettings. Quote paths. Keep raw output private, redact before sharing. No third-party dependency needed for these scripts.

    python scripts/studio.py env
    python scripts/studio.py env --config templates/environment.json
    python scripts/studio.py changes PROJECT
    python scripts/studio.py scan PROJECT
    python scripts/studio.py backup PROJECT NEW_EXTERNAL_FOLDER Assets/Example.prefab
    python scripts/studio.py backup PROJECT NEW_EXTERNAL_FOLDER Assets/Example.prefab --write
    python scripts/studio.py verify NEW_EXTERNAL_FOLDER
    python -B tests/test_studio.py

env reports local platform, executable candidates, temp location and free space for the working directory. Check the selected output volume separately. For machine overrides copy [environment.json](../templates/environment.json) outside shared source. Supply absolute local paths or environment variables. Pass resolved values to individual commands. Resolve exact Unity Editor from ProjectVersion.txt and installed Hub or Editor inventory. A unity CLI executable is not proof that the matching Editor or a connected bridge exists. Verify CLI help, project identity and module availability. Use the matching Android SDK, never infer it from a drive letter.

changes inspects Git porcelain including branch for the project. Null means unknown. scan inventories scenes, prefabs, scripts, materials, assembly definitions, package names, build scene paths, plugin filename hints, import fields, large files, GUID references and suspicious code. Output is JSON to stdout. Redirect to a fresh private file if large. An inaccessible tree fails. Linked subtrees, hidden folders and package cache are excluded. Static matches include comments, method boundaries are heuristic and indirect calls can be missed. Large source files are not equivalent to runtime cost. Check duplicate material candidates by comparing shader, keywords, textures and actual overrides. Check mesh cost by visible LOD, vertices, skin weights, passes and overdraw in Unity. Confirm asset candidates via AssetDatabase and current profile. No deletion from scan results.

backup takes one or more explicit project-relative file names. It includes existing sibling metadata and checks byte hashes. Dry-run unless --write. Use a new private, trusted external folder with adequate space. Never pass secrets. Interrupted writes may leave an incomplete folder. Only a verified manifest and complete expected path set constitute a snapshot. verify checks listed file integrity, not completeness, authenticity or restoration. Nonzero exits require investigation. Do not delete partial copies automatically.

For ADB, prebuild, benchmark, compiler and package checks use [mobile commands](mobile/tools.md). For verification capture command, revision, environment, expected observations, exit and limitations in [records](../templates/records.md).
For a static health draft run python -B scripts/health.py PROJECT. Add --json to include local asmdef edges, cycles and exact material file duplicates. Resolve package references and conditional assemblies separately. Matching bytes alone never authorize consolidation. Review the report before saving it under Docs/AI/. Run python -B tests/test_health.py for the cyclic assembly fixture.
