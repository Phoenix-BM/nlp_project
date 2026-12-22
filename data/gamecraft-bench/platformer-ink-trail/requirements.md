# Overview

Ink Trail is a polished 2D platform-puzzle micro-game for Godot 4. The player controls an ink spirit that can move and jump through open space while drawing a finite wet-ink trail. Each trail segment becomes a collision-enabled platform after 1 second, allowing the player to build a route through otherwise empty gaps. The complete game contains 36 levels arranged as six worlds of six levels, with progressively layered trail modifiers and a three-star efficiency challenge for every level.

The required player flow is title screen → world select → level → level-complete screen → world select. The experience must be suitable for a polished vertical slice rather than a mechanic prototype: gameplay, menus, progress feedback, environments, effects, and UI must share an authored ink-and-watercolor presentation and remain readable at 1280×720.

## Game Purpose

The game challenges the player to plan where and when to spend ink. A successful route may require drawing into empty space, waiting for the trail to harden, doubling back onto it, or drawing during a jump so that the platform becomes solid in time to catch the player. Sparse ink wells divide a level into resource-planning stages. Later worlds alter trail behavior through wind, erasers, color matching, and trails that expire, while retaining the same movement and ink-management foundation.

# Functional Requirements

## 1. Application and Screen Flow

- The project shall run in Godot 4 and launch without fatal errors using the configured project entry scene.
- The initial screen shall be a styled title screen displaying the name **Ink Trail** and an animated effect in which ink visibly drips into or forms the game name.
- Activating the title screen's primary start action shall open a world-select screen; gameplay shall not begin directly from launch.
- The world-select screen shall present a grid of six visually distinct worlds, with six selectable level entries per world, for 36 levels total.
- Each level entry shall communicate its completion state and earned star count. The world-select screen shall also show the player's accumulated stars across completed levels.
- Selecting an available level shall start that level. Reaching its exit shall open the level-complete screen. Continuing from that screen shall return to world select without restarting the application.
- Any progression locks used by the implementation shall always leave at least the first playable level available and shall make unlock state visually clear.

## 2. Player Movement and Level Outcomes

- The player shall be able to move horizontally and jump using clearly documented input actions. Movement and jumping shall remain responsive both on authored level geometry and on hardened player-created trails.
- Each level shall have a defined spawn point, static level geometry, traversable gaps or voids, and a clearly marked exit goal.
- Contact with the exit shall complete the level only when the player reaches it during active play.
- Falling outside the playable area shall not leave the game stuck. It shall restore the player to a valid attempt state, either by restarting the current level or by returning the player to a defined checkpoint, with ink and transient trails reset consistently for that attempt state.
- Hazards and interactive objects shall be visually distinguishable from the player, background, static geometry, wet ink, and solid ink.

## 3. Ink Trail Creation and Solidification

- While the player moves and has ink remaining, the spirit shall leave a continuous-looking, fluid, organic wet-ink trail along its path. Trail creation shall consume ink in proportion to the distance drawn, not merely elapsed level time.
- Wet trail and hardened trail shall have unmistakably different visual states through texture, opacity, animation, and/or color treatment.
- A newly created trail segment shall remain non-collidable for 1 second. The player shall fall through or otherwise receive no support from that segment during this wet state.
- At the end of the 1-second delay, an eligible wet segment shall visibly harden with a clear pop or solidification effect and become a collision-enabled platform capable of supporting the player's weight.
- Hardened trails shall support normal standing, walking, jumping, and landing behavior. Trail collision shall be stable enough for the player to double back and traverse the platform they created.
- Level layouts shall make solidification timing functionally relevant. The set shall include puzzles that require doubling back onto a hardened trail and puzzles that require drawing in mid-jump and landing only after the trail has hardened; attempting the landing too early shall result in falling through wet ink.
- Trail generation shall stop immediately when the ink supply reaches zero. Existing wet and hardened segments shall retain the behavior defined by the current level, but movement shall create no new segments until a refill is collected.

## 4. Ink Resource and Wells

- A prominent gameplay HUD meter shall continuously display current ink relative to the level's maximum capacity and visibly decrease as trail distance is created.
- The meter shall visibly indicate an empty reservoir. The display and actual ability to draw shall use the same resource value.
- Ink wells shall be placed as authored level objects. Contact with a well shall refill the player's reservoir to that level's maximum and provide immediate visual feedback; wells shall also bubble or animate as the player approaches.
- Wells shall be sparse enough that route efficiency matters, but every intended solution route shall provide sufficient initial ink and refill access to avoid an unavoidable resource soft-lock.
- Across the level set, some layouts shall support more than one successful route with measurably different total ink consumption.

## 5. Advanced Trail Mechanics

- Advanced mechanics shall be introduced after the basic trail behavior has been taught. Later levels shall combine previously introduced mechanics rather than exposing every modifier in the first world.
- **Wind:** Marked wind regions shall visibly communicate direction and shall displace wet trail segments sideways before they harden. Hardened segments shall stop being displaced by wind. The displacement must affect where the resulting platform can be used, not be cosmetic only.
- **Erasers:** Clearly marked eraser hazards shall dissolve trail sections they contact. The removal shall disable the affected platform collision and use a visible dissolve effect. Levels containing erasers shall require the player to route or time trails around their removal behavior.
- **Color-coded ink:** Colored trail segments shall harden only when they are within the influence or contact region of a matching, clearly identified colored surface. A nonmatching segment shall remain unusable rather than becoming a normal platform; color identity shall be conveyed by more than text alone.
- **Timed ink:** Timed hardened segments shall visibly warn that they are temporary, remain usable for a finite level-defined duration measured from hardening, and then fade and lose collision. The duration shall be consistent and learnable within a level, and the level shall require timely traversal.
- Wind, erasers, color-coded ink, and timed ink shall all be functional and shall each appear in meaningful puzzle layouts.

## 6. Level and World Content

- The game shall include 36 individually selectable, completable levels: six levels in each of six worlds.
- Levels within a world shall share an authored visual theme and mechanical focus while using materially different geometry, object placement, traversal routes, timing demands, or ink budgets. The collection shall not consist of trivial repetitions or palette-only variants.
- World 1 shall teach movement, trail creation, the 1-second solidification delay, walking on hardened trails, ink depletion, and refilling before advanced modifiers are required.
- Worlds 2–6 shall progressively introduce and combine wind, erasers, color matching, timed ink, tighter ink routing, and more demanding solidification timing. A newly introduced mechanic shall first appear in a readable teaching context before being combined with others.
- Each world shall have distinct authored background, level-geometry, environmental, and interactive-object artwork consistent with its focus. Differences shall include real sprite, tile, or illustrated asset changes rather than relying only on color swaps or labels.
- Every level shall require an ink-trail strategy to reach the exit; authored static geometry alone shall not provide a trivial route that bypasses the core mechanic.

## 7. Scoring, Completion, and Progress

- Each attempt shall track elapsed completion time and the total quantity of ink consumed to create trails. Refilling shall not reduce the recorded amount consumed.
- Each level shall define two ordered ink-efficiency thresholds. On completion, ink use at or below the lower threshold earns three stars; use above the lower threshold but at or below the higher threshold earns two; all other successful completions earn one star. Lower ink use shall never result in fewer stars.
- The level-complete screen shall display the completed level, ink used, elapsed time, and an animated one-, two-, or three-star result.
- Returning to world select shall update the completed level's displayed result and the total-star display. If a level is replayed, the world-select result shall retain the higher star rating achieved.

## 8. Visual, Animation, and UI Requirements

- The game shall use a coherent ink-and-watercolor art direction across the title, player, six worlds, level geometry, trails, wells, hazards, exit, HUD, world select, and completion screen.
- Primary visual elements shall use authored sprites, tiles, illustrations, textures, and themed controls. Plain solid-color geometry, raw `ColorRect` panels, default Godot widgets, or unstyled labels shall not dominate the visible game or serve as final artwork.
- The ink spirit shall have an authored visual identity and motion feedback. Ink shall appear to flow from the moving character rather than as disconnected debug geometry.
- Static platforms, backgrounds, ink wells, exits, and advanced-mechanic objects shall use real authored visual assets. Wet trails shall look fluid and hardened trails shall look materially solid.
- The HUD's ink meter, star displays, world/level buttons, and completion statistics shall use consistent themed chrome and legible typography.
- At 1280×720, the player, wet trail, hardened trail, ink wells, exit, hazards, static geometry, and HUD shall remain simultaneously legible and shall not blend into the background.
- State changes shall include visible feedback: trail emission while moving, a hardening pop at solidification, bubbling/response from nearby wells, visible wet-ink movement in wind, trail dissolution at erasers, fading of timed ink, and a celebratory completion animation.

# Acceptance Criteria

- **AC-01 — Build and launch (BUILD):** Running `godot --headless --path /workspace/game --quit-after 5` exits with code 0 and produces no fatal error.
- **AC-02 — Core trail (M1, M3):** In a playable level, moving consumes ink and leaves a visible wet trail; after 1 second it visibly changes state, gains collision, supports the player, and permits walking and jumping on it.
- **AC-03 — Timing puzzle (M4):** At least one level cannot be completed without accounting for the wet-state delay, including a sequence where an early landing passes through wet ink and a correctly timed landing is supported after hardening.
- **AC-04 — Ink economy (M2, D4):** The HUD meter falls in proportion to drawn distance, reaches zero, prevents new trail creation while empty, and is restored by a sparse level ink well. No intended route is left without enough ink or reachable refill capacity.
- **AC-05 — Goal and rating (M5):** Every level has a clear exit. Reaching it produces a one-to-three-star rating derived monotonically from ink consumed.
- **AC-06 — Content volume and variety (D1):** World select exposes six worlds with six levels each. All 36 levels can be selected when available and completed, and levels demonstrate distinct puzzle layouts rather than trivial duplication.
- **AC-07 — Advanced mechanics (D2, D3):** Later worlds progressively demonstrate wind displacement before hardening, trail-dissolving erasers, matching-color solidification, and expiring timed ink in puzzles where each behavior affects the solution.
- **AC-08 — Strategic routing (D4):** Representative levels require budgeting between sparse wells, and at least one level supports two successful routes with different recorded ink costs.
- **AC-09 — Completion tracking (D5):** Completion displays ink used, time, and animated stars; world select then shows that completion, the best stars for the level, and updated total stars.
- **AC-10 — Complete navigation (V1, V2):** A fresh launch shows the animated Ink Trail title, start opens world select, selecting a level starts play, completing it opens results, and continuing returns to the updated world select without application restart.
- **AC-11 — Gameplay readability (V3, V4):** At 1280×720, a tester can distinguish the player, wet and hardened ink states, meter, wells, exit, hazards, and level geometry without relying on hidden state or debug information.
- **AC-12 — Authored art direction (A1, A2, A3):** Screens, environments, objects, trail effects, and UI exhibit a consistent ink/watercolor style using authored sprite, tile, texture, illustration, and themed-widget assets; default controls and plain programmatic shapes do not dominate the presentation.
- **AC-13 — Motion and feedback (A4):** A test pass visibly observes flowing trail emission, solidification feedback, an animated nearby well, wind moving wet ink, eraser dissolution, timed-ink fading, and a celebratory level-complete animation.
