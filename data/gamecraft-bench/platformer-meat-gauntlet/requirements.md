# Overview

Meat Gauntlet is a complete, shippable Godot 4 micro-game built around a rapid attempt–death–learn–retry loop. The player controls a small square meat character through compact, single-screen obstacle courses. Instant-kill hazards, immediate retries, best-run ghosts, progressively unlocked levels, and persistent performance statistics make mastery and speed visible.

The game shall contain 50 distinct levels divided into five worlds of 10 levels each. Each world shall have a coherent visual theme, introduce or emphasize new obstacle combinations, and escalate from instructional challenges to a demanding final gauntlet. The intended presentation is a polished vertical slice suitable for release, not a prototype or placeholder-only implementation.

## Game Purpose

The player’s goal is to reach each level’s goal as quickly as possible, learning its hazard timing and movement sequence through repeated attempts. The game shall reward improvement by recording the best completion time and replaying the corresponding successful run as a translucent ghost on later attempts. Completing all 10 levels in a world unlocks the next world; completing a world presents a performance summary, and completing the fifth world presents the game-completion results.

# Functional Requirements

## 1. Application, Screens, and Navigation

- The project shall run in Godot 4 and launch successfully into a styled title and level-selection experience at a target viewport of 1280×720. It shall not begin directly in gameplay. [V1, BUILD]
- The opening interface shall visibly present the game name **Meat Gauntlet**, a level-select grid, and the persistent global death counter. [V1, M5]
- The level-select grid shall group all 50 levels by their five worlds and identify each level’s locked, unlocked-but-uncleared, or cleared state. Cleared levels shall also display their best completion time. [M4, M5, D1, D3]
- World 1 shall be unlocked on a new save. Worlds 2–5 shall initially be locked. Completing every level in the preceding world shall unlock the next world. Locked levels and worlds shall be visibly identified and shall not start when selected. [D3]
- Selecting an unlocked level shall enter that level directly, without an intervening loading menu. [V2]
- The complete navigable loop shall be title/level select → gameplay → level-complete presentation → level select. No part of this loop shall require relaunching the application. [V2]
- In-game controls shall provide a clearly discoverable way to return from gameplay to level select without quitting the application. Returning before reaching the goal shall not record a completion time or successful ghost. [V2]
- Interface transitions shall preserve unlocked progress, best times, ghosts, and the global death total. [M3, M5, V2]

## 2. Player Movement

- The meat character shall support left and right running and jumping using mapped player inputs. Input shall affect movement on the next physics update, with no deliberate input delay. [M1]
- Horizontal control shall remain available while airborne, including reversing direction during a jump. [M1]
- Movement tuning shall support precise landing and split-second hazard avoidance rather than pronounced drifting or delayed deceleration. [M1, D4]
- The character shall support wall-sliding on suitable vertical surfaces. Wall-slide behavior shall slow descent sufficiently to enable intentionally authored wall-slide sequences. [M1, D4]
- Collision shall prevent the player from passing through safe platforms, walls, or level boundaries. Falling outside the playable single-screen area shall count as a death. [M2, M4]
- Each attempt shall begin from a fixed, visually clear start point with the same initial player state. [M4]

## 3. Level Structure and Completion

- Every level shall fit within one 1280×720 gameplay screen; normal play shall not require camera scrolling. The start point, traversable route, hazards, safe surfaces, and goal shall be readable together. [M4, V4]
- Every level shall have a distinct layout and a clearly visible goal indicator. Touching the goal shall complete the level exactly once for that attempt. [M4, D1, V3]
- A level timer shall start when the attempt begins, remain visible during play without obscuring the route, and stop when the goal is reached. [M4, V3]
- On completion, the game shall display the run’s completion time and indicate whether it is a new best time. The saved best time shall be the lowest successful time recorded for that level. [M4, M5]
- A celebratory visual animation shall accompany completion before the player can return to level select. The completion presentation shall not discard the recorded result. [A4, V2]
- The 50 layouts shall test different combinations of basic jumping, mid-air direction changes, wall-slides, moving-hazard timing, retracting-spike timing, and crumbling-platform routing. Levels within a world shall share a theme but shall not be duplicate layouts. [D1, D4]
- Difficulty shall rise within each world and across successive worlds. Early levels shall introduce individual mechanics with forgiving timing and space; later levels shall combine mechanics with narrower timing windows; level 10 of each world shall be noticeably more complex or timing-sensitive than that world’s opening levels. [D4]

## 4. Hazards and Interactive Terrain

- Contact with any active hazard shall kill the player immediately. Hazard collision includes spinning saw blades, extended spikes, and any other visibly lethal moving or retracting obstacle. [M2]
- Saw blades shall be visibly spinning and shall occur both as fixed hazards and as hazards patrolling an authored path. Patrolling saws shall repeat a deterministic motion pattern so their timing can be learned. [M2, D2, A4]
- Retracting spikes shall alternate on deterministic timers between a visibly extended lethal state and a visibly retracted safe state. Their appearance and collision state shall agree throughout the cycle. [M2, D2]
- Crumbling platforms shall initially support the player, begin a visible crumble response after player contact, then disappear and cease providing collision. Their behavior shall reset when the attempt restarts. [D2]
- Later worlds may combine fixed saws, patrolling saws, timed spikes, crumbling platforms, and other moving or retracting obstacles, but each obstacle type shall have a visually and mechanically distinguishable avoidance pattern. [D2, D3]
- All timed and destructible level elements shall reset to their defined initial state on every respawn so repeated attempts are consistent. [M2, D4]

## 5. Death and Retry Loop

- Hazard contact or leaving the playable area shall terminate the current attempt, increment the global death counter exactly once, and prevent that attempt from producing a time or ghost. [M2, M5]
- Death shall produce an immediately visible flash plus a burst or screen-shake response. Feedback shall be brief and shall not require acknowledgment. [V3, A4]
- The same level shall automatically restart from its start point in less than one second after death, with no loading screen, level-select detour, or retry input. [M2]
- On respawn, the player timer shall restart and the player, hazards, crumbling platforms, and ghost playback shall return to their attempt-start states. [M2, M3]

## 6. Replay Ghost

- Each successful attempt shall record the player’s position and timing from attempt start through goal contact. [M3]
- If the successful attempt is the level’s first clear or improves its best completion time, its recording shall become that level’s saved best-run ghost. A slower clear shall not replace the best-run recording. [M3, M5]
- Re-entering or retrying a level with a saved best run shall automatically replay that ghost from the beginning in synchronization with the new attempt. [M3]
- The ghost shall reproduce the saved run’s path and timing accurately enough to reach corresponding recorded positions at corresponding elapsed times. It shall be non-interactive: it shall not collide with, block, kill, or complete the level for the current player. [M3]
- The ghost shall use the authored meat-character artwork as a translucent afterimage and shall include a visible fading trail, making it clearly distinguishable from the live player. [M3, A4]

## 7. Progress, Statistics, and Results

- The game shall persist, across scene changes and application restarts, the global death counter, world and level unlocks, per-level clear status, per-level best time, and per-level best-run ghost data. [M3, M5]
- The global death counter shall be the cumulative count of gameplay deaths across all levels and worlds and shall be visible on level select. [M5]
- Completing the final uncleared level of a world shall show that world’s results screen. It shall display actual total deaths accumulated while playing that world, actual aggregate best time for its cleared levels, and the best time for each of its 10 levels. [D5]
- After World 5 is completed, the results presentation shall additionally identify game completion and show the actual game-wide total deaths, aggregate best time across all 50 levels, and per-level best times. [D5]
- Results screens shall provide an in-game action that returns to level select; after Worlds 1–4, the newly unlocked world shall be visibly available there. [D3, V2]

## 8. Visual and Audio Presentation

- The player, ghost, safe platforms, saw blades, spikes, crumbling platforms, goal, background layers, and UI shall use deliberately authored sprite, tile, illustrated, or equivalent textured assets. Primary presentation shall not consist solely of solid-color geometric shapes, ColorRects, text labels, or default Godot widgets. [M1–M5, D1–D5, V1–V4, A1–A3]
- The five worlds shall use visibly distinct environment art and themes, not merely different text labels or simple palette swaps. Platform, background, decorative, and newly introduced hazard artwork shall support each world’s identity. [D1, D3, A2]
- Across all worlds, the art direction shall retain a coherent high-contrast speed-platformer style and unified treatment of the meat character, ghost, hazards, UI, and effects. [A1]
- At 1280×720, the live player shall remain clearly distinguishable from the ghost and background; safe platforms shall remain distinct from hazards; saw blades shall look different from spikes; and the goal shall be immediately recognizable. [V4]
- The title, level grid, counters, gameplay timer, completion presentation, and results screens shall use themed UI chrome and styled interactive states rather than raw default controls. Text and controls shall remain legible at 1280×720. [V1, A3]
- The gameplay HUD shall show the current level identifier and current attempt time in a reserved screen-edge area that does not cover critical platforms, hazards, the player start, or the goal. [V3]
- State changes shall have visible feedback: saw rotation and patrol motion, spike extension/retraction, platform crumbling, death flash plus burst or shake, translucent ghost trail, and level-completion celebration. [A4]
- Gameplay-critical visual feedback shall not depend on audio; muted play shall remain fully understandable. Any included sound shall correspond to player actions, death, hazards, or completion and shall not delay the retry loop.

# Acceptance Criteria

1. **Build and launch [BUILD, V1]:** Running `godot --headless --path /workspace/game --quit-after 5` exits with status 0 and no fatal errors. A normal launch presents a styled Meat Gauntlet title/level-select screen rather than entering gameplay directly.
2. **Responsive movement [M1]:** In a playable level, left/right and jump inputs respond on the next physics update; the player can reverse horizontal direction in mid-air and perform an authored wall-slide sequence. Character and environment visuals use authored assets.
3. **Instant death loop [M2, V3, A4]:** Touching each active hazard type causes one death increment, a visible flash and burst or shake, and an automatic restart of the same level in under one second without menu interaction. Level state and timer reset.
4. **Accurate best ghost [M3]:** Clearing a level saves a replay; re-entering it shows a translucent, trailing ghost following the successful run’s recorded path and elapsed timing. A faster clear replaces both best time and ghost, while a slower clear replaces neither.
5. **Level completion [M4]:** Each inspected level is a non-scrolling single screen with a clear start and goal. Goal contact stops the timer, records the result, marks the level cleared, and updates level select.
6. **Persistent metrics [M5]:** After deaths, clears, scene changes, and an application restart, the global death total and per-level best times remain correct and visible in their specified interfaces.
7. **Content quantity and variety [D1]:** Level select exposes exactly 50 distinct selectable level entries arranged as five worlds of 10. Layout inspection confirms meaningful structural variation within every world.
8. **Hazard variety [D2]:** Playable content includes visually and behaviorally distinct fixed/patrolling saws, timed retracting spikes, and contact-triggered crumbling platforms. At least these three hazard or interactive-obstacle patterns require different avoidance timing.
9. **World progression [D3]:** A new save exposes World 1 and locks Worlds 2–5. Clearing all 10 levels in a world unlocks only the next world. All five worlds have distinct authored environment themes and introduce or newly combine hazards.
10. **Difficulty curve [D4]:** Early levels isolate and teach movement or hazard patterns; later levels combine them with tighter timing. The tenth level in each world is demonstrably more demanding than that world’s first level.
11. **Results accuracy [D5]:** Completing a world opens a results screen whose death count, aggregate time, and 10 per-level best times match stored gameplay data. Completing World 5 also produces a game-wide summary for all 50 levels.
12. **Complete flow [V2]:** Using only in-game controls, a player can navigate level select, enter an unlocked level, die and retry, clear it, view completion/results, and return to level select without relaunching.
13. **HUD and readability [V3, V4]:** At 1280×720, the timer, level identifier, death feedback, and goal are readable without hiding the route. Player, ghost, safe terrain, each hazard class, goal, and background are visually distinguishable.
14. **Authored presentation [A1, A2, A3]:** Title, gameplay, all world environments, characters, hazards, and UI use coherent authored sprite/tile/illustrated or textured visuals. Default Godot controls and untextured primitive shapes do not dominate any primary screen.
15. **Animation and feedback [A4]:** Visual inspection confirms spinning saws, animated spike cycles, crumbling feedback, death flash plus burst or shake, a translucent ghost trail, and a celebratory level-completion animation.
