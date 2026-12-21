# Story, dialogue and cinematic handoff

## Narrative

Start from the player's verb and what changes after the action. For each mission write motivation, risk, complication, resolution, resulting world fact and follow-up. Use three acts for focused escalation, episodes for short sessions, environmental clues for optional history and branching only when consequences can be maintained. Store stable facts once through existing progress owner. Audit each route for actor availability, location, equipment, prior outcomes, player knowledge and timeline consistency.

Give important speakers a goal, vocabulary, emotional range, relationship and one speech habit. Read lines aloud over gameplay. Move exposition out of action peaks. Use radio in vehicles, short barks for immediate threats, environmental details for optional lore and staged dialogue for consequential choices.

## Dialogue graph

Record stable node ID, speaker, text key, voice reference, expression, animation, shot cue, prerequisites, choices, consequences and destination. Keep authored definitions separate from current node and chosen facts. Validate unique IDs, entry reachability, valid exits, unintended cycles, missing speakers, text and audio. Test no eligible choice and absent voice. Apply a consequence once at a defined commit point and restore it by identity after reload.

First tap completes text, next advances after release. Prevent held input selecting the first branch. Offer manual, adjustable and automatic timing as appropriate. Sync readable captions and labels to actual performance, allowing independent voice language. Keep pronunciation sheet, approved voice provenance and emotional takes. Use amplitude-driven movement for simple distant speech or authored phoneme shapes for close-ups. Reset mouth and eyes on stop or actor reuse.

## Storyboard

Give every shot a purpose, subject, lens or FOV, screen direction, movement, duration, cue and exit match. Use a wide shot for geography, medium action, over-shoulder dialogue and restrained inserts. Preserve eye lines, headroom and action axis. Re-establish orientation before crossing the line. Cut on motion and inspect transitions at playback speed.

Example garage reveal: hold an establishing view showing exit direction, cut to ignition detail on sound, track low alongside the front wheel as it turns, blend behind the vehicle before restoring throttle. Verify actual wheel rotation, camera clearance, focus, HUD reentry and driver pose. Avoid excessive post effects and check low-tier framing.

## Timeline and interruptions

Reuse installed Timeline and camera integration or a simple existing sequence owner for short beats. Map actor, animation, camera, audio, signal, subtitle, VFX and activation bindings. Check exposed references against the actual scene instance. Disable conflicting gameplay commands through ownership, keep main Camera enabled and ensure one listener. Use a clock consistent with pause and skip policy.

Validate actors before acquiring state. Capture existing controls, masks, transforms requiring restoration and current audio ownership. Apply required world outcomes separately from cosmetic signals. Normal finish and intentional skip share idempotent completion. Cancellation such as scene unload follows explicit rollback policy. Never rely solely on seeking to the last frame to dispatch every outcome. Invalidate pending callbacks, detach listeners and temporary actors, restore gameplay target, audio and input conditionally and release only acquired holders.

Test missing bindings, early skip, final-frame skip, double skip, restart, focus loss, background, pause mid-blend, destroyed actor and exit to menu. Verify mission outcome once, valid final position, no retained locks and usable camera. Review recorded picture and sound for framing, foot contact, lips, text duration, cuts and performance.
