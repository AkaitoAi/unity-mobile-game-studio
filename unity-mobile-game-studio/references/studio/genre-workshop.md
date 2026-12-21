# Genre design workshops

Use the matching exercise alongside [genre profiles](genres.md), [vertical slice experiments](labs.md) and [design](design.md). Each exercise is an original test case, not a request to add a feature. For hybrid games pick a primary loop, then write handoff rules for only the supported secondary systems.

## Design intelligence and the first five minutes

Research an interaction from current gameplay footage and a recurring player complaint from a separate source. Record platform, timestamp, control layout, visible response, likely friction and an alternative explanation. Reproduce the problem on the actual build before redesign. Use professional footage to judge observable timing, never to infer internal code or copy a game. Create an original variation that fits the game's identity.

Write a decision card for each mechanic: player intent, action, readable change, skill to master, interaction with another rule, smallest experiment, technical owner, CPU/GPU/memory cost hypothesis, abandonment condition and risk to existing progress. Reject ideas that duplicate another mechanic without a distinct decision. Explain weak ideas and propose a smaller experiment for creative approval. Low-risk feedback within the requested feature can proceed. Do not expand the whole project.

At first launch capture the opening five minutes without coaching. Record time to control, first meaningful choice, wrong direction, first success, visible reward, stated next goal and voluntary stop. Compare returning players after a gap. If they cannot recall the goal, restore context at a safe landmark. If they understand the goal but leave after repetition, investigate missing decisions rather than increasing payout. Measure natural stopping points, unskippable seconds, taps before retry and travel with no input choice. Compare before and after the largest friction fix. No external analytics is required.

| Motivation | Design experiment | Failure signal |
|---|---|---|
| Competence and mastery | Repeat a short challenge with visibly better lines or timing | players credit luck or hidden assistance |
| Autonomy and creativity | Two valid approaches, one using existing environmental interactions | same dominant solution every time |
| Curiosity and discovery | Show a partial landmark and let the player investigate | reward requires blind wandering |
| Ownership and expression | Preview a reversible cosmetic or meaningful upgrade trade-off | player cannot explain the difference |
| Purpose and achievement | Show how a completed goal changes the next playable space | reward screen has no visible consequence |

## Mission and balance exercises

Use a mission graph with prerequisite and failure precedence. Every objective needs a visible goal, authoritative signal, validation condition, progress display and explicit reset rule.

| Objective | Commit only when | Recovery proof |
|---|---|---|
| Reach, race, escape | correct actor and ordered gate, correct crossing direction, exit condition sustained if required | reverse through gate, cross at timeout boundary, resume after last checkpoint |
| Escort or rescue | designated actor reaches valid destination alive and released | obstruct path, move player far away, stream target out and back |
| Collect or deliver | unique item and destination accepted by inventory owner | two colliders, full bag, quit immediately, repeat |
| Investigation or stealth | evidence registered or exposure threshold met | lose line of sight at edge, guard despawns, restore clue count |
| Defense or survival | critical object valid through required elapsed gameplay time | pause during final wave, kill and lose simultaneously, retry |
| Multi-stage | current step committed and next step eligible | reload just before and after transition, reject late events from previous step |

For every economy-bearing new game simulate a free route. Let initial balance be 20 and a required upgrade cost 200. Three attempts with outcomes success, failure, success earn 120, 0, 120, with cost 10 each. Balances after settlement are 130, 120, 230. One purchase leaves 30. Test a second purchase, restart before confirmation and a player who fails twice at 20. If the next attempt costs 10 with no free path, the game is blocked. Provide a zero-cost recovery route and test progression again.

Run this recurrence per attempt with recorded or seeded outcomes across novice, casual, average, skilled and completionist profiles. Preserve attempt order, optional pickups, upgrades, caps and retry cost. Record cumulative time, first affordable opportunity, first successful unlock, unmet prerequisites, peak surplus and worst stall. Compare sparse and dense content routes. If one upgrade multiplies earnings, recompute the entire remaining progression. Keep unlocks meaningful and optional branches attainable. Use visual before/after and measured ability changes. Never simulate actual player preference as fact.

## Genre stations

Each station pairs a playable experiment with an observable rejection condition. Use the paired profile for control, camera and validation.

| Station | Design decision and audiovisual cue | Load or failure experiment |
|---|---|---|
| Open world | fork to quiet alley or crowded square, use skyline and ambient change | turn back mid-stream and check peak resident memory |
| City action | approach with witness present or use a concealed route, radio marks alert | test unseen vehicle change and distant dispatch budget |
| Third-person action | dodge early or commit to counter, silhouette telegraphs attack | cross controller and animation ownership during hit stun |
| Driving | brake before bend or take outside line, engine load and lane edge guide speed | compare oversteer under reduced FPS |
| Racing | overtaking lane against safer apex, audio confirms sector | overlapping opponents at finish and worst-case tire effects |
| Car simulation | downshift or coast on slope, tachometer and engine braking agree | change surface under load and verify traction recovery |
| Police | intercept or follow at distance, retain direction through siren and map | break sightline across cell border and measure dispatch spikes |
| Shooting | choose cover and aim window, expose muzzle obstruction | burst into cover with several hitboxes and capped effects |
| Vehicle simulation | align tool before lifting, pressure audio indicates load | drop input during attachment and verify no duplicated payload |
| City simulation | invest in capacity or alternate route, heatmap with symbols | disconnect feeder during save and inspect queue cost |
| Hypercasual | timing challenge in one thumb gesture, bold silhouettes | low-end phone must retain readable cue before failure |
| Hybrid casual | short skill attempt unlocks choice of competing upgrades | test poor-income route without retry dead-end |
| Puzzle | preview a chain and undo, sound steps track actual chain | worst cascade must settle and leave a legal state |
| Tycoon | identify slowest worker or machine from motion and badges | saturate exits, check occupancy and simulation tick time |
| Idle | decide how to spend accrued resources on return | repeated restore and changed clock must not duplicate rewards |
| Horror | choose quiet route or fast exposed route, directional caption | mute sound and confirm threat remains perceivable |
| Survival | make shelter or save supplies, show resource burn | verify depleted zone still allows recovery and culls distant AI |
| Fighting | bait, block and punish, hit frame must match pose | opposite simultaneous inputs at different frame caps |
| Adventure | choose tool after contextual clue, nearby prop reacts | return from another scene with inventory already acquired |
| Platformer | short safe jump or long risky jump, visible landing | test moving platform and one-way edge during camera scroll |
| Parking | choose alignment versus speed, directional proximity pulses | reverse into a narrow bay with one corner outside |
| Off-road | crawl or approach at speed, visible suspension and soil | measure contact and live particle count across seam |
| Truck | wide entry versus short path, swing guide and engine strain | test trailer clearance near obstacles and reset articulation |
| Bus | accurate stop versus schedule, door light and chime | blocked door must inhibit departure and preserve passenger count |
| Strategy | commit units or hold a reserve, clear fog boundary | mass path orders and dead target recovery |
| Tower defense | coverage versus cost, placement preview | path-blocking tower must fail before spending |
| Card | sequence effects with inspectable costs, restrained commit cue | empty deck and simultaneous triggers under fast-forward |
| Sports | pass versus shot, focus follows possession | contested score at buzzer must resolve once |
| Endless runner | choose lane before crest, visible safe path | validate procedural window against speed and reaction time |
| Arcade | protect streak or try risky target, bounded pitch accent | high score threshold, input burst and instantaneous replay |
| Educational | apply concept twice with different surface presentation | accessible alternative separates wrong answer from gesture error |
| Physics puzzle | adjust one variable then predict motion, force direction overlay | replay settling from saved initial conditions, bound retries |
| Sandbox | create, modify and undo, placement silhouette | measure large scene serialization and undo resource cleanup |
| RPG | choose build for quest, preview stat and story consequences | respec while item equipped and branch already saved |

## Emergent play and review

Test one shared world rule in two systems, such as a noisy vehicle distracting a searching NPC. Confirm correct evidence propagation, interrupt on exit and trace unintended exploits. If every guard reacts through walls, fix perception boundaries. Check if the alternate route is enjoyable and legible before preserving it as a supported tactic.

At major milestones rank documented friction by opportunity frequency, consequence and reversibility. Review core loop, onboarding, comprehension, difficulty, progression, variety, pacing, feel, controls, readability, replay, mobile reach and implementation cost. For each high-impact issue give the observed cue, competing hypothesis, smallest reversible change and test to disprove it. Flag subjective judgments, collect human playtest evidence and keep a separate record of unresolved creative decisions.
