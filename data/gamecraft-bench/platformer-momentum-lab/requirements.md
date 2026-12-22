# Overview

Momentum Lab is a complete Godot 4 momentum-platforming micro-game presented as a polished vertical slice. The player controls a sleek capsule-shaped runner through compact minimalist laboratory chambers, building and preserving speed to traverse slopes, chain jumps and wall-jumps, collect gold, obtain an exit key, and reach the exit before a level-specific countdown expires.

The intended content scope is 200 levels arranged as 10 themed labs of 20 levels. Difficulty must progress from introductory slopes and forgiving routes to demanding momentum puzzles. For evaluation, the playable build must expose at least 20 genuinely distinct levels across at least four sequentially unlocked labs, with at least four environmental mechanics that materially change momentum; these are minimum acceptance thresholds and do not replace the intended 200-level, 10-lab scope.

## Game Purpose

The game must make momentum management the central player skill. Success depends on accelerating while grounded, carrying speed into airborne movement and wall-jumps, avoiding speed-killing impacts, and choosing between safe routes and optional, higher-risk routes containing gold. The countdown, collectible key, locked exit, performance rating, persistent best results, and sequential lab progression provide short-term urgency and long-term replay goals.

# Functional Requirements

## 1. Platform and Runtime

- The game must be implemented as a Godot 4 project located at `/workspace/game/` in its target execution environment.
- The project must launch successfully with `godot --headless --path /workspace/game --quit-after 5`, exit with status code 0, and produce no fatal errors.
- The game must be fully playable at a 1280x720 viewport, with no required gameplay or navigation control outside the visible area.

## 2. Game States and Navigation

- The game must provide these connected states: title screen, level select, gameplay, level-complete results, and overall statistics.
- The game must provide keyboard or controller actions for moving left, moving right, jumping, confirming a menu choice, and returning from a secondary menu. The currently supported controls must be communicated on the title screen or an accessible controls panel.
- Launching the game must display a styled title screen bearing the name **Momentum Lab**, rather than placing the player directly into a level.
- The player must be able to move from the title screen to the level-select screen, select an unlocked level, play it, view its completion results, and return to level select without restarting the application.
- The level-select screen must organize levels by lab and display every level in the intended content set. Each level entry must clearly show whether it is locked, available but incomplete, or complete.
- A completed level entry must display its earned rating, collected-gold result, and best completion time. Uncompleted entries must not present fabricated performance results.
- The statistics screen must show total collected gold and overall level-completion percentage, calculated from saved level results.
- A leaderboard view must rank recorded best completion times by level. At minimum, it must expose the player's saved best time for each completed level; if multiple player or online records are supported, entries must be ordered from fastest to slowest and clearly associated with their level.
- Progress and best results must persist between play sessions. Replaying a level must retain the best time and best performance result rather than replacing either with a worse result; newly collected progress must be reflected in aggregate statistics.

## 3. Player Movement and Momentum

- The player character must respond to left and right movement input using acceleration while grounded. Horizontal speed must build continuously over time up to an intentional gameplay limit; pressing a direction must not set full movement speed instantly.
- Releasing or reversing movement input must produce observable deceleration or braking rather than an immediate stop or direction reversal.
- The runner must slide along sloped surfaces, with its carried speed affecting how far and how quickly it travels.
- A normal jump must retain the horizontal velocity held at takeoff. Airborne steering may redirect the runner, but must not erase the importance of takeoff momentum.
- When the player is in contact with a wall and activates jump, the runner must launch away from that wall with an upward boost.
- Wall-jump horizontal launch strength must incorporate incoming horizontal speed: a fast approach must produce a farther or faster launch than a standing or low-speed wall-jump. Wall-jumps must therefore preserve and reward momentum rather than resetting every jump to one fixed velocity.
- The player must be able to chain wall-jumps, grounded acceleration, slopes, slides, and mid-air redirects where level geometry requires them.
- Hard landings and direct collisions must reduce horizontal speed by a noticeable, consistent amount. Gentle landings must not impose the same penalty as hard impacts.
- Movement tuning must convey weight through acceleration, inertia, airborne velocity retention, and impact penalties; the resulting challenges must be controllable and repeatable rather than random.

## 4. Collectibles, Key, and Exit

- Every level must contain collectible gold pieces and exactly one required key item.
- Touching a gold piece must collect it once, remove or visibly deactivate it for the current attempt, update the HUD immediately, and trigger visible collection feedback such as sparkles.
- Gold placement must include both obvious-route pieces and optional pieces off the safest route.
- Some optional gold must only be reachable by retaining high speed through a slope, wall-jump chain, slide, environmental mechanic, or comparable multi-step traversal sequence.
- Optional gold routes must create an observable risk/reward choice: attempting them consumes time or increases failure risk, while bypassing them permits a safer route to the key and exit.
- Touching the key must set the player's key status to held, remove or deactivate the key, update the HUD, and visibly change the exit from locked to unlocked.
- The exit door must remain closed and must not complete the level until the key has been collected. Contact with a locked exit must give clear locked feedback.
- Entering or touching the unlocked exit must complete the level, stop the countdown immediately, and prevent subsequent hazards or timer expiry from changing that completed attempt.

## 5. Timer, Failure, Restart, and Completion

- Each level must define a countdown duration appropriate to its layout. The timer must begin when gameplay control starts and visibly tick down throughout the active attempt.
- When the timer reaches zero, the current attempt must fail and restart immediately with the original time, player position, gold, key, exit, hazards, and environmental objects reset to their initial state.
- Falling below the playable chamber into the void must cause the same immediate, full-attempt restart.
- A restart must not require navigating through a menu and must not award completion, rating, best time, or permanent collectible progress for the failed attempt.
- Successful exit must display a level-complete screen containing at least the completion time or time remaining, gold collected versus gold available, and an earned performance rating.
- The rating must be derived from both time performance and gold collected. It may be represented by stars, a grade, or a numeric score, but neither input may be ignored.
- The results screen must provide a direct route back to level select. The updated completion state, rating, gold result, and best time must be visible there immediately.

## 6. Levels, Labs, and Progression

- The intended campaign must contain 10 labs with 20 compact levels per lab, for 200 levels total.
- At minimum, the evaluable build must contain 20 playable levels distributed across at least four labs. These levels must use materially different platform layouts and traversal sequences rather than repeated geometry with cosmetic changes.
- Levels must escalate from gentle slopes and basic momentum instruction to precise chains of slides, wall-jumps, mid-air redirects, environmental interactions, and optional detours.
- Labs must unlock sequentially. The first lab must be available initially; later labs must remain locked until the preceding lab's defined completion condition is met. The unlock condition must be communicated on the level-select screen.
- Each lab must introduce a distinct environmental element and provide level layouts that teach and then test its effect on momentum.
- The intended sequence of lab mechanics is: ice surfaces, conveyor belts, gravity zones, bounce pads, moving walls, laser gates, wind tunnels, rotating platforms, teleporters, and a final gauntlet combining prior mechanics.
- The playable build must implement at least four distinct environmental elements. Each implemented element must change traversal or momentum behavior, not merely decorate or recolor a platform.
- Environmental behavior must be consistent and visually readable. Examples include reduced friction on ice, directional acceleration on conveyors, altered pull in gravity zones, velocity boosts from bounce pads, collision-space changes from moving walls, timed passage constraints from laser gates, directional force in wind tunnels, changing support angles on rotating platforms, and paired relocation that preserves a defined portion of velocity through teleporters.
- The final lab must combine previously introduced mechanics into multi-mechanic traversal challenges rather than introducing an unrelated rule set.

## 7. Gameplay HUD and Feedback

- The gameplay HUD must simultaneously show the remaining time, current gold count relative to the level total, key status, and a speed indicator.
- The speed indicator must update continuously from the player's current movement speed so the player can judge momentum before jumps and detours.
- HUD elements must remain legible at 1280x720 and must not cover the player, critical platforms, collectibles, hazards, key, or exit during normal play.
- The timer must visibly pulse or otherwise intensify when time is low, using a consistent threshold before expiry.
- Player animation must communicate speed, using a speed-dependent run/slide animation, trail, or both.
- Wall-jumps must produce directional impact particles or an equivalent authored visual effect at the contacted wall.
- Gold collection must create visible sparkle feedback, and successful level completion must trigger a celebratory effect before or during the results presentation.
- Locked-exit contact, key collection, hard impact speed loss, failure, and lab unlock must each provide immediate visual and/or audio feedback sufficient to identify the state change.

## 8. Visual and Presentation Requirements

- The title, level-select screen, statistics, gameplay HUD, results screen, player, platforms, collectibles, exit, hazards, and environmental elements must share a coherent minimalist laboratory art direction with clean lines and a unified palette.
- The runner must have a recognizable capsule silhouette and authored sprite or illustrated art.
- Platforms, walls, the player, collectibles, environmental mechanics, and thematic backgrounds must use authored sprite, tile, or illustrated assets. Plain `ColorRect` elements, untextured geometry, and solid programmatic shapes must not constitute the primary game art.
- Each lab must have visually distinct authored assets or environmental motifs tied to its mechanic. Lab distinction must extend beyond a palette swap or text label.
- Gold, the key, the locked/unlocked exit, player, ordinary terrain, momentum-altering surfaces, and lethal hazards must be distinguishable at a glance through silhouette, texture, iconography, animation, or a combination of these.
- Menus and HUD must use styled laboratory-themed panels, buttons, icons, counters, selection states, and rating graphics rather than raw default Godot controls or plain text alone.
- Active, hovered, selected, locked, completed, and newly unlocked UI states must have visibly distinct styling.

# Acceptance Criteria

## Build and Flow

- **AC-BUILD:** Given the completed project at `/workspace/game/`, running `godot --headless --path /workspace/game --quit-after 5` exits with code 0 and no fatal error.
- **AC-V1/V2:** On launch, the styled Momentum Lab title is visible; the player can navigate title → lab-organized level select → gameplay → level-complete results → level select in one uninterrupted run.
- **AC-D5:** The level-select screen shows lab grouping, lock/completion state, and, for completed levels, rating, gold result, and best time. The statistics screen shows total gold and completion percentage.
- **AC-LEADERBOARD:** After completing a level, its recorded best time appears in the leaderboard view; completing it faster updates that record, while a slower replay leaves the faster record intact.

## Core Mechanics

- **AC-M1:** Holding a horizontal direction from rest while grounded produces increasing measured speed over time. Jumping retains that speed, while a hard landing or collision visibly and measurably reduces it.
- **AC-M2:** A wall-jump is available while touching a wall. Approaching the wall quickly results in greater horizontal wall-jump travel or launch speed than initiating the same jump at low speed.
- **AC-M3:** Gold disappears and increments the counter when touched; the exit refuses completion before key collection; collecting the key updates the HUD and unlocks the exit; entering the unlocked exit completes the level.
- **AC-M4:** A visible countdown decreases during play. Reaching zero or falling into the void immediately resets the complete attempt state without returning to a menu.
- **AC-M5:** Completion displays a rating influenced by both the time result and collected-gold result, and that rating is subsequently visible on the corresponding level entry.

## Content and Progression

- **AC-D1:** At least 20 selectable, playable levels exist across multiple labs, and inspection demonstrates distinct geometry and momentum challenges rather than trivial copies.
- **AC-D2/D3:** At least four sequentially unlocked labs are playable, each introducing a visually distinct environmental element; at least four such elements measurably alter movement, velocity, friction, gravity, timing, or traversal.
- **AC-D4:** At least one level presents optional gold on a route that cannot be reached through ordinary low-speed movement and instead requires a successful momentum-preserving sequence; the level also retains a safer route that can omit that gold.
- **AC-PROGRESSION:** Completing the defined prerequisite unlocks the next lab, persists after restarting the application, and does not relock previously available content.

## Readability, Art, and Feedback

- **AC-V3/V4:** At 1280x720, the HUD concurrently displays timer, gold count, key status, and speed without obstructing play; player, terrain, environmental elements, gold, key, exit, and hazards remain visually distinct.
- **AC-A1/A2/A3:** Screens and levels use one coherent minimalist-laboratory style, lab-specific authored visual variants, sprite/tile/illustrated environment art, and custom themed UI chrome. Default widgets and raw programmatic shapes do not dominate the presentation.
- **AC-A4:** Observable play demonstrates speed-responsive player animation or trail, gold sparkles, wall-jump impact feedback, a low-time timer pulse, and a completion celebration.
- **AC-RESULTS:** After a successful run, returning to level select immediately shows the updated result. A later slower or lower-rated replay does not erase a previously stored better time or rating.
