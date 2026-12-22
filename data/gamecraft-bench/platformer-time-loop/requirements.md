# Overview

**Time Loop** is a complete, polished Godot 4 platform-puzzle micro-game built around repeated 30-second attempts. Each completed attempt is recorded and replayed by a physically interactive past-self ghost in subsequent attempts. The player solves spatial and timing puzzles by coordinating the current character with as many as four recorded loops.

The game contains 24 levels arranged as four chapters of six levels. Its presentation uses a coherent temporal/clockwork theme, authored sprite or tile artwork, styled UI, and visible animation and feedback suitable for a shippable vertical slice rather than a prototype.

## Game Purpose

The player's goal in each level is to reach the exit crystal while every required world condition is satisfied. Because one character cannot maintain all conditions alone, the player records actions over successive loops so ghosts can repeat those actions at the necessary times. The experience must reward planning, execution, and refinement of a coordinated sequence across time.

# Functional Requirements

## 1. Application and Game Flow

- The project shall run in Godot 4 and launch successfully as a playable game at 1280x720.
- On launch, the game shall display a styled title screen containing the name **Time Loop**, overlapping clock-hand imagery, ghost silhouettes, and a control that opens chapter selection. [V1]
- Chapter selection shall expose four chapters with six selectable levels per chapter. It shall show completion progress and the earned rating for each completed level. [D1, D5]
- The normal flow shall support title screen -> chapter selection -> level gameplay -> one or more loop cycles -> completion results -> chapter selection without restarting the application. [V2]
- The player shall be able to return from gameplay to chapter selection without completing the current level.
- Controls needed to play—including movement, jump, interaction, and reset—shall be communicated in-game before or when first needed.

## 2. Player Movement and Interaction

- During a level, the player shall be able to run left and right, jump, stand on pressure plates, and operate applicable switches or objects.
- Movement and collision shall support reliable platform traversal; the player shall not pass through solid platforms, closed doors, or other explicitly solid obstacles.
- Interactive elements shall display an observable inactive/active state and give immediate visual feedback when their state changes. [V3, A4]
- If the player falls outside the playable area or enters a lethal hazard, the current loop shall restart from its beginning without adding the failed partial attempt as a new ghost, unless the level explicitly presents that hazard as a deliberate replayable action.

## 3. Thirty-Second Loop

- Every attempt shall begin with the player at the level's defined spawn point and a visible timer set to 30.0 seconds. [M1]
- The timer shall count down during active gameplay and shall stop while gameplay is paused or while a transition or completion screen prevents control.
- When the timer reaches zero, player input for that attempt shall end, the complete attempt shall be stored, and a visible flash/temporal-rewind transition shall play. The world, timer, and current player shall then return to their defined start-of-loop states. [M1, A4]
- A newly reset loop shall preserve the recordings of prior loops unless the four-recording limit is being resolved or the player requests a full reset.
- Loop transitions shall visibly communicate rewinding through temporal distortion rather than changing state silently. [A4]

## 4. Recording and Ghost Replay

- While an attempt is active, the game shall record sufficient time-indexed player state and actions to reproduce the player's route and interactions for the entire 30-second window.
- On the next attempt, a translucent ghost shall replay the immediately preceding recording concurrently and in synchronization with the current loop timer. Its position, movement, jumping, and interaction timing shall match the recorded attempt. [M2]
- Recordings from successive attempts shall be layered so multiple ghosts replay together. The game shall support no more than four simultaneously active recorded loops. [M2]
- When four recordings are already active, the game shall not silently discard or replace one. It shall prevent another recording from being committed and visibly tell the player to complete the level or use the full reset.
- Every ghost shall participate in gameplay collision/interaction rules required by the puzzle: it can press and sustain pressure plates, activate recorded switches, hold doors through linked controls, stand on moving-platform controls, block lasers, and perform other authored interactions supported for that level. Ghosts shall not be merely visual replays. [M2, M3]
- Ghosts shall not respond to current player input or deviate from their recording when the current player or another ghost takes a different route.
- Simultaneous ghost interactions shall resolve deterministically, so replaying the same set of recordings produces the same puzzle state.
- Ghosts shall have a translucent shimmering or pulsing treatment and shall be individually distinguishable, using numbers and/or distinct authored visual treatments. [V4, A2, A4]

## 5. Interactive Puzzle Elements

- The complete level set shall use all of the following six distinct element types, each with authored artwork and a clearly readable state: pressure plates, toggle switches, timed doors, laser blockers/lasers, switch-activated moving platforms, and conveyor belts. [D2]
- A pressure plate shall remain active only while a valid player or ghost occupies it and shall deactivate after no valid occupant remains. [M3]
- A sustained-control door shall remain open only while its linked sustained switch or pressure plate is active; its open/closed state shall be visible. [M3]
- A toggle switch shall change its linked target state when activated and retain that state according to the level's authored rules until toggled again or the loop resets.
- A timed door shall open when triggered, remain open for a visibly communicated finite interval, and close when that interval expires unless retriggered according to its authored rules.
- An active laser shall be hazardous or obstructive as indicated by the level and shall be interrupted when a player, ghost, or designated laser blocker occupies its beam path. Beam continuity shall make blocked/unblocked state readable. [M2, V4]
- A switch-activated moving platform shall follow its authored path while its linked activation condition is met and shall visibly carry supported players or ghosts.
- A conveyor belt shall move supported players and ghosts in its displayed direction at the level-defined rate.
- Loop rewind shall restore all puzzle elements to their authored start-of-loop state before recordings replay; their subsequent state shall be driven again by current and recorded interactions.

## 6. Exit and Level Completion

- Each level shall contain an exit crystal that cannot complete the level until all level-defined required conditions are simultaneously satisfied. Required conditions may include held switches, active plates, open paths, or disabled hazards. [M4]
- Every level shall require cooperation from at least one ghost to make the exit reachable or valid; the current player alone shall not be able to complete a level from a fresh reset. [M4]
- The exit crystal shall visibly distinguish locked and accessible states and shall glow or animate when accessible. [V4, A4]
- Contact between the current player and an accessible exit crystal shall complete the level. Ghost contact alone shall not complete it.
- Completion shall stop gameplay and display the number of recorded loops used, the exit time within the final 30-second loop, and a rating. [D5]
- The completion screen shall provide controls to replay the level and return to chapter selection; saved progress and the best earned rating shall be reflected in chapter selection. [D5, V2]

## 7. Reset and Timeline HUD

- Gameplay shall include a clearly labeled reset control. Activating it shall clear all recorded ghosts, restore the entire level to its initial state, return the current player to spawn, and restart the timer at 30.0 seconds. [M5]
- The gameplay HUD shall continuously show the countdown, active ghost count, and a 30-second timeline bar without covering critical play space. [M5, V3]
- The timeline shall contain one visually distinct track or marker per active ghost and shall show each ghost's current replay position within the common 30-second window. It shall update continuously during the loop. [M5]
- Relevant linked element states shall be readable in the world and/or HUD, including whether switches are active, doors are open, and lasers are blocked. [V3]

## 8. Level Set and Progression

- The game shall contain exactly 24 playable levels: four chapters of six levels each. [D1]
- Chapter 1 shall teach basic movement, recording, reset, and single-ghost cooperation, then introduce puzzles using one or two ghosts. [D1, D3]
- Chapter 2 shall introduce timing-critical mechanics such as timed doors, moving elements, lasers, or conveyors while continuing to use one or two ghosts. [D1, D3]
- Chapter 3 shall introduce puzzles requiring coordination among three ghosts and the current player, including overlapping sustained activations. [D1, D3]
- Chapter 4 shall combine the established element types in precise orchestrations that require as many as four recorded ghosts. [D1, D3]
- Difficulty shall escalate through the number of coordinated recordings, interaction timing, and combinations of previously taught mechanics; a new mechanic shall be introduced in a context that allows its effect to be understood before it is combined with others.
- Some levels shall permit at least two valid solutions using different routes, timings, or ghost-role assignments. [D4]
- The game shall define a par-loop target for applicable levels and award an optional efficiency distinction or improved rating for meeting or beating that target; failing the optional target shall not block progression. [D4]
- Chapters and their environments shall be visually distinct through authored background, tile, prop, or interactive-element art differences, not solely color swaps or text labels. [D1, D2]

## 9. Visual Presentation and Feedback

- Title, chapter selection, gameplay, HUD, and completion screens shall share a coherent temporal/clockwork art direction and unified palette. [A1]
- Platforms, backgrounds, player, ghosts, switches, plates, doors, lasers, moving platforms, conveyors, and exit crystals shall use authored sprite, tile, or illustrated assets. Plain solid rectangles, untextured geometry, and default Godot widgets shall not serve as the final presentation. [M1-M5, D1-D5, V1-V4, A1-A3]
- HUD panels, buttons, timer, timeline, chapter cards, and results panels shall use themed UI assets and styled states for normal, focused/hovered, pressed, selected, locked, and disabled conditions as applicable. [A3]
- At 1280x720, the current player, each ghost, traversable platforms, switches, doors, lasers, and exit crystal shall remain visually distinguishable from one another and from the background. [V4]
- Pressure plates and switches shall animate when activated; ghosts shall shimmer or pulse; the accessible crystal shall glow; and rewinds/loop changes shall use flash and temporal-distortion effects. [A4]
- Visual effects shall not obscure player position, hazard state, the countdown, or necessary interaction timing.

# Acceptance Criteria

1. **Build:** Running `godot --headless --path /workspace/game --quit-after 5` exits with status 0 and reports no fatal errors. [BUILD]
2. **Loop operation:** Starting a level displays a 30-second countdown. Allowing it to expire visibly rewinds the level and respawns the player at the original spawn with the timer reset. [M1]
3. **Replay fidelity:** A recorded route containing movement, a jump, and an interaction is reproduced at matching times by a translucent ghost during the next loop. [M2]
4. **Physical cooperation:** A ghost can remain on a pressure plate and keep its linked door open while the current player passes through; removing the occupant deactivates the plate and closes the sustained-control door. [M2, M3]
5. **Layering limit:** Successive completed attempts can produce four concurrent, individually distinguishable ghost replays; the game does not accept or silently replace a fifth recording. [M2]
6. **Exit gating:** From a fresh reset, the current player cannot complete a level alone. With the required ghost-held conditions active, the exit crystal changes to its accessible visual state and current-player contact completes the level. [M4]
7. **Reset:** After at least one ghost exists, activating reset removes every ghost, restores initial world state, respawns the player, and restarts the 30-second timer. [M5]
8. **Timeline:** With multiple ghosts active, the HUD shows the timer, active ghost count, and a distinct moving position marker/track for each ghost over a 30-second scale. [M5, V3]
9. **Interactive breadth:** Across the playable levels, pressure plates, toggle switches, timed doors, lasers or laser blockers, switch-activated moving platforms, and conveyor belts can each be encountered and have distinct authored visuals and observable behavior. [D2]
10. **Content:** Chapter selection exposes 24 launchable levels grouped into four chapters of six, with later chapters observably requiring more ghost layers and more tightly coordinated combinations than early chapters. [D1, D3]
11. **Solution variety and efficiency:** At least one level can be completed with two different ghost configurations or timings, and at least one level displays an optional par-loop target that affects its completion rating without blocking completion. [D4]
12. **Completion and persistence:** Completing a level displays loops used, final-loop exit time, and a rating. Returning to chapter selection shows the level as completed with its rating, and the player can launch another level without restarting. [D5, V2]
13. **Screen flow:** A fresh launch opens the styled title screen; its menu reaches chapter selection, chapter selection launches gameplay, completion returns to selection, and gameplay can be replayed. [V1, V2]
14. **HUD/readability:** At 1280x720, HUD elements do not overlap critical play space, all required status information is legible, and the player, individually identified ghosts, switches, doors, lasers, and exit crystal are visually distinct. [V3, V4]
15. **Art and animation:** Inspection of every major screen and representative levels from all four chapters shows authored sprite/tile/illustrated assets, themed UI rather than raw defaults, a consistent clockwork palette, translucent animated ghosts, animated switch activation, a glowing accessible exit, and an authored rewind/distortion transition. [A1-A4]
