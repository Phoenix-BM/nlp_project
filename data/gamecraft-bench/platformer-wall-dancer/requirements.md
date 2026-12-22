# Overview

Wall Dancer is a complete, polished precision-platformer micro-game built in Godot 4. The game follows a nimble climber ascending crystalline caverns through screen-sized rooms by clinging to walls, jumping away from them, and spending a single directional dash charge. Instant hazards and rapid respawning support repeated attempts, while five sequential chapters introduce new hazards and increasingly demanding room layouts.

The game shall operate as a cohesive vertical slice rather than a prototype: title, chapter selection, gameplay, chapter results, progression, replay, persistent records, authored visuals, animation, and feedback shall all be present and connected without requiring the executable to restart.

## Game Purpose

The player’s goal is to clear each room and complete all five chapters by mastering a commit-recover-commit rhythm:

- cling to a wall or land on safe ground to recover the dash;
- choose a route and launch or dash toward the next safe surface;
- avoid lethal terrain and moving hazards;
- learn each room through near-instant retries and improve chapter death counts and completion times on replay.

# Functional Requirements

## 1. Application Flow and Progression

- The game shall open on a styled title screen before gameplay begins. It shall display the name **Wall Dancer**, thematic crystalline-cavern artwork, a Start action, and access to chapter selection.
- Start shall begin Chapter 1, Room 1.
- The chapter-select screen shall show all five chapters. Chapter 1 shall initially be available; each later chapter shall remain locked until the preceding chapter has been completed.
- A completed chapter shall remain selectable for replay. Completing a chapter for the first time shall unlock the next chapter.
- The complete in-game flow shall be reachable without restarting the executable: title screen to chapter select or Chapter 1, chapter select to gameplay, gameplay to chapter results, and chapter results back to chapter select.
- Completing the final room of a chapter shall end that chapter, record its performance, and show a chapter-results screen. The results shall display the completed chapter, deaths during that run, elapsed completion time, and a rating or grade derived from that run’s performance.
- The results screen shall provide an in-game action that returns to the chapter-select hub. The newly unlocked chapter shall be visibly available there.
- Chapter unlocks, per-chapter lowest death count, and per-chapter best completion time shall persist between application sessions. A record shall update only when the newly completed run improves it.

## 2. Player Movement and Wall Interaction

- The player shall have responsive horizontal movement and airborne directional control sufficient to position for wall grabs, wall jumps, and dashes.
- Walls and safe platforms shall have solid collision; the player shall not pass through them.
- When the airborne player contacts a wall, the player shall automatically cling to it and descend at a slow, controlled sliding speed rather than falling at normal speed.
- Pressing jump while clinging shall launch the player away from the contacted wall. Directional input shall influence the launch trajectory while preserving a clear initial impulse away from the wall.
- Wall contact and release shall respond immediately enough to support precision timing; the player shall not need a menu command or separate grab input to cling.
- Wall clinging shall visibly communicate its state through an authored character pose or animation and sliding particles.

## 3. Directional Dash and Charge

- The player shall have exactly one dash charge at a time.
- Activating dash while airborne with a charge available shall propel the player at high speed in the currently aimed direction. The aiming scheme shall support multiple directions, including horizontal, vertical, and diagonal trajectories.
- Beginning a dash shall consume the charge immediately. Further dash input shall not start another dash until the charge has been restored.
- Landing on safe ground or grabbing a wall shall restore the dash charge. Merely ending a dash or remaining airborne shall not restore it.
- Dash availability shall be clearly visible in the gameplay HUD, with visibly different available and spent states.
- A dash shall have clear audiovisual/visual feedback, including an authored trail or flash that shows its direction and distinguishes it from ordinary movement.

## 4. Rooms, Death, and Respawn

- Every gameplay room shall occupy exactly one 1280×720 gameplay screen. A room shall function as a discrete traversal challenge with an entrance spawn and a clear exit boundary or goal leading forward.
- Room progression within a chapter shall be linear. A player cannot skip ahead through chapter selection to an uncleared room.
- Reaching a room’s exit shall clear that room and transition the camera with visible scrolling or other continuous motion to the next room; room changes shall not use an abrupt static cut or require a manual confirmation.
- The player’s room-entry spawn shall update when a new room is reached.
- Touching spikes, entering a lethal pit, or contacting a lethal moving hazard shall kill the player immediately.
- On death, the current chapter death count shall increment once and the player shall respawn at the current room’s entrance. The death-to-respawn loop shall be near-instant, contain no loading screen, and require no menu interaction.
- Death shall provide noticeable feedback such as an authored particle burst and/or brief screen shake before or during the rapid reset. Hazards and moving elements shall reset to a consistent room-start state so retries are deterministic and immediately playable.

## 5. Chapters and Content

- The game shall contain exactly five chapters, with 8–12 distinct rooms in each chapter.
- Rooms within a chapter shall use meaningfully different layouts and traversal problems, not copies differentiated only by small object shifts. Across a chapter they shall test different combinations of wall cling, wall launch, dash direction, charge recovery, hazard timing, and route planning.
- Chapter 1 shall establish the base vocabulary using static cavern geometry, spikes, and pits before later mechanics add complexity.
- The five-chapter sequence shall introduce the following distinct hazard or environment mechanics: wind currents, crumbling walls or surfaces, moving spikes, gravity flips, and timed gates. Each newly introduced mechanic shall alter the player’s required response rather than functioning as a cosmetic variant of an existing hazard.
- Wind currents shall visibly push or redirect the airborne player within marked areas.
- Crumbling walls or surfaces shall visibly warn and then become unavailable after player interaction, forcing timely movement; they shall reset on room respawn.
- Moving spikes shall follow readable repeated paths or timing patterns and kill on contact.
- Gravity-flip areas or triggers shall visibly reverse the direction of gravity and reorient the player’s traversal until the defined reversal condition is met.
- Timed gates shall visibly alternate between passable and blocking/lethal states on a readable cycle.
- Earlier mechanics may recur in later chapters so that complexity layers onto the unchanged core verbs of cling and dash.
- The final room of every chapter shall be noticeably harder and more complex than its preceding rooms. It shall combine multiple hazards or traversal demands taught in that chapter into a culminating mastery challenge.

## 6. HUD, Statistics, and Feedback

- During gameplay, a readable, non-obstructive HUD shall continuously show the current chapter, current room number and chapter room count, current-run death count, elapsed chapter time, and dash-charge state.
- The chapter timer shall start when a chapter run begins, advance during active gameplay, and stop when the final room is completed. Death and respawn shall not reset the chapter timer or current-run death count.
- Chapter selection shall show each chapter’s locked, unlocked, or completed state. Completed chapters shall also show their persisted best time and lowest death count.
- HUD and menu information shall remain legible at 1280×720 and shall be placed in reserved margins or compact overlays that do not conceal traversal-critical geometry or hazards.
- Interactive controls shall provide visible focus, hover, or pressed feedback as applicable to the active input method.

## 7. Visual and Presentation Requirements

- The title screen, chapter hub, gameplay rooms, character, hazards, HUD, and results screen shall share a coherent crystalline-cavern precision-platformer art direction, unified palette, typography, and visual hierarchy.
- The game shall use authored sprite, pixel-art, illustrated, or textured assets for the player, walls, platforms, room backgrounds, and hazards. Core presentation shall not consist solely of programmatic geometric shapes, plain solid fills, untextured primitives, or default Godot widgets.
- Each chapter shall have a visually distinct environment treatment through meaningful differences in its authored backgrounds, tiles, decorative assets, or hazard artwork, while remaining part of the same overall art direction. Chapter identity shall not rely only on a color swap or text label.
- Spike, pit, moving-spike, crumbling-surface, wind, gravity, and gate visuals shall be distinguishable from one another and from safe walls and platforms at gameplay scale.
- The player silhouette and state shall remain easy to locate against every chapter background. Decorative detail shall not obscure collision boundaries, room exits, safe landing surfaces, or hazard timing.
- Menus, HUD, chapter cards, buttons, counters, and results shall use themed UI chrome such as custom panels, icons, frames, and styled controls rather than raw default Godot presentation.
- Important state changes shall not occur silently: dash, wall slide, death, hazard activation, room transition, chapter unlock, and chapter completion shall each provide visible feedback. Room transitions shall use motion.

## 8. Runtime and Boundary Behavior

- The deliverable shall be a Godot 4 project located at `/workspace/game/` and shall launch successfully with `godot --headless --path /workspace/game --quit-after 5`, exit with status 0, and produce no fatal errors.
- At 1280×720, the entire active room and its critical traversal information shall fit within the gameplay view.
- Input received while the player is dead, transitioning between rooms, or viewing results shall not create duplicate deaths, consume a future dash, or move the player before control is restored.
- A locked chapter shall not begin when selected; the interface shall keep the player in chapter selection and visibly communicate that it is locked.
- Completing or replaying a chapter shall not erase previously unlocked chapters or worsen stored best records.

# Acceptance Criteria

The implementation is accepted when all of the following observable checks pass:

- **AC-M1 — Cling and wall launch:** In an authored gameplay room, airborne contact with a solid wall produces a slow wall slide; jump launches away from that wall with directional influence, and wall collision prevents pass-through.
- **AC-M2 — Dash economy:** With charge available, the player can aim and execute a high-speed horizontal, vertical, or diagonal airborne dash. The charge becomes spent, blocks a second airborne dash, and visibly restores only after landing or grabbing a wall.
- **AC-M3 — Lethal retry loop:** Spikes, pits, and moving hazards each kill on contact. One death is counted, death feedback plays, and the player returns near-instantly to the current room entrance without a loading screen or menu action.
- **AC-M4 — Room progression:** Each room fits one 1280×720 screen. Clearing it moves the camera with a seamless motion transition to the next room and updates the respawn entrance; rooms progress linearly.
- **AC-M5 — Chapter progression:** Five chapters exist. Only Chapter 1 is initially available, completing a chapter unlocks its successor, and distinct later chapters introduce wind, crumbling surfaces, moving spikes, gravity flips, and timed gates without changing the core cling-and-dash vocabulary.
- **AC-D1 — Room depth:** Every chapter contains 8–12 rooms with distinct, authored layouts; at least five in each chapter visibly test different wall-climb and dash configurations.
- **AC-D2 — Hazard diversity:** At least four—and in the complete game all five—introduced hazard/environment mechanics are mechanically and visually distinct and require different responses, in addition to base spikes and pits.
- **AC-D3 — Replay and persistence:** Completed chapters can be replayed from chapter selection. Unlock state, best time, and lowest death count per chapter remain correct after closing and reopening the game.
- **AC-D4 — Culminating rooms:** Each chapter’s final room combines multiple hazards or demands taught in that chapter and is observably more complex than its earlier rooms.
- **AC-D5 — Results:** Finishing a chapter displays that run’s actual death count, elapsed time, and computed rating or grade before allowing return to chapter selection.
- **AC-V1 — Opening presentation:** Launching the game shows a styled Wall Dancer title screen with thematic art, Start, and chapter-select access rather than beginning directly in gameplay.
- **AC-V2 — Complete flow:** A player can navigate title → chapter select/gameplay → sequential rooms → chapter results → chapter select entirely through the running game, without relaunching or developer intervention.
- **AC-V3 — Gameplay HUD:** While playing, dash state, deaths, timer, chapter, and room are legible and do not cover critical play space.
- **AC-V4 — Visual readability:** At 1280×720, the player, safe terrain, walls, exits, and every hazard type can be distinguished at a glance, including when the background and effects are active.
- **AC-A1 — Coherent direction:** Title, gameplay, UI, character, and hazards consistently present an authored crystalline-cavern aesthetic with coordinated typography, palette, and hierarchy.
- **AC-A2 — Authored environments:** Walls, platforms, backgrounds, hazards, and chapter variants use actual illustrated, textured, tile, or sprite assets; chapter differences are more substantial than labels or color swaps.
- **AC-A3 — Styled UI:** Title controls, chapter cards, HUD, and results use custom themed panels, icons, frames, and control states; primary interfaces are not raw default Godot widgets.
- **AC-A4 — Animation and feedback:** Dash shows a directional trail or flash, wall sliding shows particles, death shows a burst and/or shake, and room transitions visibly move rather than cut instantly.
- **AC-BUILD — Launch stability:** Running `godot --headless --path /workspace/game --quit-after 5` completes with exit code 0 and no fatal errors.
