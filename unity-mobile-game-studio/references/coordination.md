# Coordination, evidence and maintenance

## Scope and collaboration

For local Inspector work use one owner and one focused verification. For a cross-system change write the outcome, exclusions and rollback in Docs/AI/Tasks. Split into investigation, high-risk proof, implementation, integration and regression. Keep an explicit owner per scene, prefab, assembly and shared state. Use parallel agents only when available and authorized for independent work. Assign a clear file boundary, read-only tasks where possible, expected evidence and stop conditions. Unity Editor, device and shared settings have a single operator. Lead reviews diffs, resolves conflicts and verifies end-to-end behaviour. For a blind review give a realistic prompt and fixtures without revealing the expected solution. Require evidence for findings. Avoid duplicating investigation.

## Knowledge maintenance

Use [project memory](project-memory.md) for durable facts and compact handoffs. On resume read the objective, approvals, pending items and last verification. Compare revision, branch, modified objects and Editor state with the current project. Reconcile new instructions without dropping outstanding work. Do not re-run successful irreversible operations. If a solution fails, record the actual error, invalidate the failed assumption and test the next distinct hypothesis. Continue independent work during blockers.

Use project source and installed plugin signatures for local facts. Check official version-matched docs for uncertain APIs, platform policy or deprecations. Verify namespace, assembly, parameters, thread restrictions and lifetime. For design references note a URL or timestamp, observable cue, hardware constraint and original adaptation. Distinguish research, measurement, opinion and inference. Do not export proprietary content to a service without authorization.

## Specialized capabilities

Discover only relevant skills. Prefer Unity CLI or Workbench when actually connected and inspect help for available commands. Confirm the Editor root before execution. For graphics use compatible Blender, image or UI tools. For audio use existing libraries or authorized generation tools. Confirm rights and paid usage. When unavailable choose a safe compatible fallback. Avoid assuming a provider, global companion skill or connection exists. Never silently install packages or replace a pipeline. Keep host and project safety constraints during delegation.

## Gates

Before coding verify preconditions, owners and baseline. Before integration check assembly dependencies, generated artifacts, serialized compatibility and data migration. Before delivery inspect user paths, hot loops, pause and lifecycle cleanup, reference changes, frame and memory cost. Show evidence with platform, build, source revision and steps. Separate static candidates, confirmed root causes, implemented unverified changes, compile results, runtime verification and remaining risk. Do not fabricate independent review or player testing.

## Maintain the skill

Record generic improvements as proposals. Update only with authorization. Version breaking routing or configuration changes as major, compatible playbooks as minor and focused corrections as patch. Check links, YAML, script tests, negative paths, fresh install, upgrade snapshot and realistic task routing. Avoid adding a new rule for a single anomalous incident. No automatic modification of other skills, project guidance or prior sessions.

## Optional networking design boundary

Default to offline. If explicitly requested later, inventory existing Netcode, Photon, Mirror, FishNet or custom packages, transport and authority. Separate local input from authoritative simulation and presentation. For a racing prototype sequence inputs, replay unacknowledged commands after correction, interpolate remote snapshots and measure correction size under jitter. Keep durable ownership and reward commits authoritative. Budget bytes per entity times visible entities times update frequency plus overhead. Test disconnect during lobby join, resume after backgrounding, migration of ownership and duplicate results. Keep matchmaking, cloud services and framework installation outside current implementation.
