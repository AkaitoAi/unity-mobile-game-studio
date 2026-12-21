# Optional networking decision record

Offline gameplay is the current target. No online package, endpoint, backend, cloud service or store implementation is included. Apply this reference only when the project already uses multiplayer or the user explicitly expands scope.

## Framework intake

| Existing stack | First ownership question | Compatibility evidence |
|---|---|---|
| Netcode for GameObjects | Who owns spawn, network object lifetime and synchronized state? | installed package and transport versions, scene registration, ownership transfer and disconnect callbacks |
| Photon Fusion | Which runner and topology control input, simulation and state? | runner configuration and tick settings, resimulation-safe effects, object authority |
| Photon PUN | Which room lifecycle and object owner survive a host change? | installed client and actual view registration, cached events, reconnect flow |
| Mirror | Which server owns spawn and validates commands? | installed transport, prefab registry, authority transitions and interest filtering |
| FishNet | What is predicted, observed and reconciled? | installed manager configuration, tick scheduling and observer conditions |
| Custom | Who can commit a result, how are versions negotiated and how is failure handled? | documented packet schema, transport delivery guarantees, timeout and compatibility tests |

Do not infer actual method names from this table. Inspect installed interfaces and version-specific docs. A stack choice is a separate decision involving topology, existing deployments, latency needs, operating cost and maintenance.

## Design exercise

Model signing into a lobby, matchmaking, joining one session, loading the same content revision, assigning a seat, racing and releasing ownership. Permit one session owner and one run result per player. Handle a late join with a current snapshot before accepting input. Sequence inputs for a locally predicted car, accept authoritative snapshots and replay outstanding inputs after the acknowledged sequence. Smooth cosmetic error on a presentation transform. Remote cars interpolate between buffered samples. Prevent resimulation from replaying visible rewards or sound. Reject stale session messages after reconnect. Measure positional error, correction duration and input age against a local control. A turn-based game can instead wait for validated moves and a new revision.

**Bandwidth exercise.** Twenty visible entities at 24 payload bytes and 10 updates per second yield 4,800 payload bytes per second per receiving player before transport overhead, acknowledgements, retransmission, snapshots and join bursts. Measure actual per-client send and receive. Prioritize nearby interactions, reduce distant frequency and verify critical events survive packet loss. Compare observer filtering against the CPU required to maintain it.

**Mobile coverage.** Record latency, jitter and loss conditions. Interrupt joining, loading, seat transfer, finish and results. Exercise Wi-Fi handoff, resume after background, host disconnect and duplicate packets in a controlled fixture. Either rehydrate one verified session or release pending claims and return to a usable UI. Do not silently merge local balances into online state. Keep optional online failures away from offline game startup.
