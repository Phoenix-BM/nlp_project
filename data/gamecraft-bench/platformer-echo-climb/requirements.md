# Overview

Echo Climb is a polished, single-player tower-climbing platformer for Godot 4. The player repeatedly climbs a sparse vertical tower. Each ended attempt is recorded and replayed by a physically solid ghost on later attempts, allowing the player to use past selves as temporary moving platforms. Across multiple attempts, these ghosts form the scaffold needed to cross otherwise impossible gaps. Progress, recorded ghosts, permanent solidified platforms, cosmetic unlocks, and statistics persist between sessions.

The game shall be designed and presented as a complete vertical slice suitable for release, not as a mechanics prototype. It shall run legibly at 1280x720 and use authored sprite, tile, illustration, effect, and UI assets rather than relying on untextured geometry, solid-color placeholders, or default Godot controls for its final presentation.

## Game Purpose

The player's goal is to reach progressively greater heights and ultimately climb the tower by planning across attempts. On each attempt, the player chooses between pursuing a new height record and deliberately creating a useful ghost path or stopping point for a future attempt. Every fifth completed attempt adds a separate strategic decision: one recorded ghost may be irreversibly converted into a fixed ledge.

The intended progression shall require accumulated help from at least 5 ghost layers and be substantial enough to support roughly 5–10 layered attempts. The fixed tower layout alone shall not permit completion, and ghosts shall be necessary rather than merely advantageous.

# Functional Requirements

## 1. Application States and Game Flow

- The game shall open on a styled title screen rather than entering gameplay immediately.
- The title screen shall display the name **Echo Climb**, an illustrated view of the tower extending upward, visible ghost silhouettes, a control to start or continue climbing, and a control to open the statistics screen.
- Starting an attempt shall place the current player at the tower base and start all non-solidified recorded ghosts replaying simultaneously from the beginning of their recordings.
- An attempt shall end when the current player falls out of the playable tower area or uses the in-run quit/end-attempt action. Quitting an attempt shall count as ending it, not as discarding it.
- When an attempt ends, the game shall record the attempt, update progress and statistics, save persistent state, and show an attempt-end screen before the next attempt begins.
- The attempt-end screen shall show at least the height reached in that attempt and the number of active replay ghosts.
- If the completed attempt makes a solidification choice available, the flow shall proceed from the attempt-end screen to the solidify interface before starting the next attempt. Otherwise, the player shall be able to proceed directly to the next attempt.
- The complete flow—title, attempt, attempt end, optional solidification, and next attempt—shall work without restarting the application.

## 2. Player Movement and Camera

- The current player character shall support horizontal running, jumping from valid supporting surfaces, and wall-sliding while in contact with a vertical wall and descending.
- Movement shall provide enough air and wall control to navigate the fixed platforms and to land on or ride moving ghosts.
- The camera shall follow vertical progress while keeping the current player, nearby landing surfaces, and relevant ghosts readable. It shall not expose unintended areas beyond the tower presentation.
- Falling shall trigger dramatic, visible feedback such as a camera response and/or authored particle effect before or during the transition to the attempt-end state.

## 3. Attempt Recording and Ghost Replay

- For the full duration of each attempt, the game shall capture enough time-based player state to reproduce the player's route and body position with collision-appropriate fidelity.
- Every ended attempt, including one ended through the quit action, shall produce a recorded ghost unless that recording is subsequently solidified.
- On later attempts, each non-solidified ghost shall replay its entire recorded movement according to the original attempt timeline. Multiple existing ghosts shall replay concurrently.
- A replay ghost shall be semi-transparent and visually distinct from the current player while retaining recognizable character sprite art.
- Ghosts shall have a visible translucent shimmer, trail, or equivalent authored animation/effect during replay.
- Each replaying ghost body shall behave as a physically solid moving platform for the current player: the player can land and stand on it, jump from it, and be carried by its movement without immediately slipping or passing through.
- Ghost collision shall support simultaneous replay bodies without allowing ghost-to-ghost interactions to alter their recorded paths.
- When a ghost reaches the end of its recording, its behavior shall be deterministic for the remainder of the attempt and shall preserve its usefulness at its recorded endpoint; it shall not begin an unrequested second loop within the same attempt.

## 4. Tower Layout and Progression

- The level shall be a substantially tall, vertically scrolling tower with a defined base and reachable upper objective.
- Fixed platforms and vertical wall surfaces shall be placed sparsely, with varied arrangements and large vertical or horizontal gaps at multiple heights.
- The fixed geometry shall allow an initial player to begin climbing but shall contain progression gates that cannot be crossed using player movement and fixed platforms alone.
- Useful ghost routes and endpoints shall permit those gates to be crossed over successive attempts. The overall layout shall require at least 5 accumulated ghost layers and shall be sized and paced to support up to roughly 10 layers in a normal successful progression.
- Platform placement shall create distinct climbing situations at different heights rather than repeating one arrangement throughout the tower.
- The current player, replay ghosts, normal fixed platforms, permanent solidified platforms, walls, hazards/fall space, and background shall remain visually distinguishable at 1280x720.

## 5. Height, Records, and In-Run HUD

- Height shall be measured consistently from the tower base, increase as the player ascends, and never display a negative altitude.
- During an attempt, a themed HUD shall continuously show the current altitude, the saved best-ever altitude, and the number of active replay ghosts.
- A persistent best-height marker shall be visible in the world or height-meter presentation so the current attempt can be compared directly with the previous best.
- The best-ever altitude shall update when the player exceeds it, remain available after the attempt ends, and persist after closing and reopening the game.
- Crossing the prior best shall trigger clear celebratory audiovisual feedback rather than updating silently.

## 6. Ghost Solidification

- Exactly one solidification opportunity shall become available after every fifth completed attempt (attempts 5, 10, 15, and so on).
- An opportunity shall allow the player to select at most one eligible non-solidified ghost. It shall not permit unlimited conversions or conversion of multiple ghosts for the same five-attempt interval.
- The selection interface shall identify eligible ghosts sufficiently for the player to make a strategic choice, including a visual representation of each candidate's route and/or final useful position.
- Confirming a choice shall be explicit. Once confirmed, the choice shall be irreversible during normal play.
- A solidified ghost shall stop participating in replay and shall become a stationary, permanently collidable ledge at a useful position derived from that ghost's recorded run.
- Solidified platforms shall be visually distinct from replay ghosts and normal fixed platforms and shall use authored platform/crystal art.
- Solidification shall produce a visible crystallization animation or effect and clear confirmation feedback.
- A used solidification opportunity shall not be recoverable by restarting the application. If the player defers or skips a choice, the interface shall clearly communicate the resulting availability; skipping shall never create more than one conversion entitlement per five-attempt interval.

## 7. Height Tiers, Art, and Cosmetics

- The tower shall contain at least three visually distinct height tiers.
- Each tier shall have authored differences in backgrounds, platform/wall art, and/or atmospheric effects; tier distinction shall not rely only on tint changes or text labels.
- Title screen, tower, character, ghosts, platforms, effects, and UI shall share a coherent ethereal tower-climbing art direction and unified palette.
- Player and ghost characters shall use authored sprite or illustrated art. Tower walls, fixed platforms, solidified platforms, backgrounds, and tier transitions shall use authored sprite/tile/illustrated assets.
- At least three specified height milestones shall each unlock a distinct cosmetic reward. Rewards may include distinct trail effects, character skins, or comparable visual flair, but each shall be visibly different during gameplay.
- Once unlocked, cosmetics shall remain unlocked between sessions. The player shall either automatically display the newest unlocked reward or be given a clear themed interface for choosing among unlocked rewards.
- Unlocking a milestone reward shall provide clear visible notification and celebratory feedback during or immediately after play.

## 8. Persistence and Statistics

- The game shall automatically save and restore all progression needed to reproduce the accumulated tower state across application sessions.
- Persistent data shall include all non-solidified ghost recordings, all solidified platform data, best-ever height, completed-attempt count, total recorded ghost count, unlocked cosmetic rewards and current selection if applicable, cumulative play time, and any pending solidification opportunity.
- Loading shall reconstruct replay timings and collision behavior sufficiently for saved ghosts to remain usable as the same scaffolding they provided before closing the game.
- The statistics screen shall display total attempts, total ghosts, number of solidified platforms, best-ever height, and cumulative time played.
- Statistics and save data shall update at attempt end and whenever a solidification or cosmetic selection changes persistent state.
- A new installation or missing save shall initialize valid zero/default statistics and an empty ghost collection without an error. Persisted records shall remain internally consistent: a solidified ghost shall not also be counted or loaded as an active replay ghost.

## 9. UI, Feedback, and Presentation

- All primary interfaces—the title, HUD, height meter, ghost counter, attempt-end screen, solidify interface, and statistics screen—shall use themed, styled widgets and authored visual assets. Raw default Godot widget styling shall not be visible in the shipped presentation.
- Text and controls shall remain legible and within the visible frame at 1280x720.
- Interactive controls shall have visible default, focused/hovered, pressed, and disabled states as applicable.
- State-changing actions shall provide immediate visual and/or audio feedback, including attempt start/end, new best height, milestone unlock, and solidification.
- Visual effects shall not obscure the player's position, landing surfaces, ghost collision silhouettes, or HUD values during active play.

## 10. Technical and Boundary Behavior

- The project shall be implemented for Godot 4 and be runnable from `/workspace/game/` using `godot --headless --path /workspace/game --quit-after 5` with exit code 0 and no fatal errors.
- Replay and persistence logic shall handle an empty ghost list, multiple simultaneous ghosts, short recordings, and restored solidified platforms without crashing or blocking progression.
- Starting a new attempt shall reset only transient current-attempt state. It shall not erase prior ghosts, solidified platforms, best height, unlocks, or lifetime statistics.
- UI navigation shall prevent duplicate attempt starts, duplicate attempt-end processing, and multiple solidifications from a single opportunity.

# Acceptance Criteria

- **AC-M1 — Movement and recording:** In gameplay, the player can run, jump, and wall-slide. Ending an attempt by falling and ending one by the quit action each creates a complete replay that is visible on the next attempt. The player and replay use authored character visuals. (Rubric: M1)
- **AC-M2 — Solid concurrent ghosts:** With at least two saved attempts, both ghosts replay simultaneously. The current player can stand on, jump from, and ride each moving ghost without passing through it, while the recordings themselves remain unaffected by collision. (Rubric: M2)
- **AC-M3 — Ghost-gated ascent:** A fresh save can access the opening platforms but cannot complete the tower through fixed geometry alone. Adding successive recorded ghosts creates required stepping stones that enable higher progression. (Rubric: M3)
- **AC-M4 — Height tracking:** During an attempt, current height, best-ever height, and the previous-best marker are visible. Exceeding the record produces feedback, and the new record is unchanged after closing and reopening the game. (Rubric: M4)
- **AC-M5 — Strategic solidification:** After attempt 5, but not before it, the player can select and permanently convert only one eligible ghost. On confirmation it stops replaying, becomes a static collidable ledge, persists after restart, and cannot be undone through normal UI. The next entitlement occurs only after five additional completed attempts. (Rubric: M5)
- **AC-D1 — Tower depth:** Completing the authored tower from a fresh state requires at least 5 layered ghost attempts, with substantial vertical distance and varied platform challenges; it is not completable in one or two attempts. (Rubric: D1)
- **AC-D2 — Visual tiers:** Climbing from base to top passes through at least three readily distinguishable tiers with genuinely different authored environmental art and/or atmospheric treatments, not labels or simple color swaps alone. (Rubric: D2)
- **AC-D3 — Rewards:** At least three height milestones unlock three distinct cosmetics. Each unlocked effect or appearance is visibly active on the player during gameplay and remains unlocked after restart. (Rubric: D3)
- **AC-D4 — Persistent tower:** After recording multiple ghosts and solidifying at least one, closing and reopening the game restores all replay ghosts, their simultaneous timing and collision, and the solidified ledge in the accumulated tower. (Rubric: D4)
- **AC-D5 — Statistics:** The stats screen reports total attempts, total ghosts, solidified platforms, best height, and time played. Each attempt-end screen reports that attempt's height and current active-ghost count. Values update after relevant actions and restore correctly. (Rubric: D5)
- **AC-V1 — Title:** Launch presents a styled title screen containing the game name, illustrated tower, ghost silhouettes, start/continue control, and statistics access; gameplay does not begin until requested. (Rubric: V1)
- **AC-V2 — Continuous flow:** A player can proceed from title to attempt, end the attempt, make a solidification choice when eligible, and begin the next attempt without restarting or reaching a broken state. (Rubric: V2)
- **AC-V3 — Gameplay readability:** The gameplay HUD visibly provides current height, best height/marker, and ghost count. Semi-transparent, effect-treated ghosts remain clearly distinguishable from the current player. (Rubric: V3)
- **AC-V4 — 1280x720 clarity:** At 1280x720, the player, ghosts, normal fixed platforms, solidified platforms, tower background, and HUD are simultaneously legible and visually distinct. (Rubric: V4)
- **AC-A1 — Coherent direction:** Title, environments, character, ghosts, effects, and interface consistently express one polished ethereal tower-climbing aesthetic without mismatched placeholders or default UI dominating the image. (Rubric: A1)
- **AC-A2 — Authored game art:** Platforms, walls, backgrounds, tier transitions, player, and ghosts use real authored sprite, tile, or illustrated assets rather than plain ColorRects, solid fills, or untextured geometry as their final appearance. (Rubric: A2)
- **AC-A3 — Styled interface:** Height meter, ghost counter, solidify interface, attempt-end and stats screens, and title use coherent themed chrome and styled controls, with no obviously raw Godot defaults. (Rubric: A3)
- **AC-A4 — Animated feedback:** Ghosts visibly shimmer or trail, solidification visibly crystallizes, a new best/milestone produces a celebration, and falling produces a dramatic camera and/or particle response. These transitions do not occur as silent visual snaps. (Rubric: A4)
- **AC-BUILD — Launchability:** From the delivered game directory, `godot --headless --path /workspace/game --quit-after 5` exits successfully with code 0 and no fatal errors. (Rubric: BUILD)
