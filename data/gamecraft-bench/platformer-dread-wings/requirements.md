# Overview

**Dread Wings** shall be a complete one-button endless flyer built in Godot 4 and presented at 1280×720. The game shall deliver a fast, replayable score-chasing loop in which the player controls a fragile metallic bird through an endlessly generated industrial corridor. Gravity continually pulls the bird downward during active play; each input supplies a consistent upward impulse. The player earns one point for each fully passed hazard pair and loses immediately upon touching a hazard, the floor, or the ceiling.

The game shall use a coherent, authored dark-cyberpunk presentation: a crimson sky, distant ruined skyline, smog or haze, neon-lit industrial structures, and custom-styled interface elements. It shall feel suitable for release as a polished micro-game rather than as a prototype or debug demonstration.

## Game Purpose

The purpose is to create a precise “one more try” challenge based on learning the bird's flight arc, reading approaching gaps, and preserving an increasingly valuable score as difficulty rises. A complete session shall flow from title to ready, active flight, defeat, result, and retry without restarting the executable. The all-time best score shall persist after the game is closed and reopened.

# Functional Requirements

## 1. Runtime and Presentation Baseline

- **FR-1.1:** The deliverable shall be a valid Godot 4 project located at `/workspace/game/` in its evaluation environment and shall launch without fatal errors using `godot --headless --path /workspace/game --quit-after 5`. [BUILD]
- **FR-1.2:** The primary play view and UI shall be laid out for a 1280×720 viewport. Gameplay-critical content shall remain visible and non-overlapping at that resolution. [V1, V3]
- **FR-1.3:** The game shall use authored sprites or illustrated/pixel-art assets for the bird, hazards, environment, and primary UI treatment. Raw geometric primitives, solid-color placeholders, debug labels, and default Godot widgets shall not serve as the final visible representation of primary gameplay or interface elements. [M1–M4, D1–D4, V1–V4, A1–A4]

## 2. Game States and Flow

- **FR-2.1 — Title:** On launch, the game shall show a themed title screen containing the game title, the loaded all-time best score, and a clear start control or one-button start prompt. [D3, V3, V4]
- **FR-2.2 — Ready:** Starting from the title shall enter a ready state. The bird shall hover or bob at its starting position, the corridor shall not scroll, hazards shall not advance, gravity shall not lower the bird, the run score shall be zero, and a visible prompt shall identify the flight input. [M1, M4, V3, V4]
- **FR-2.3 — Flight start:** The first accepted flight input in the ready state shall apply the normal upward impulse and atomically start gravity, obstacle movement, spawning, scoring, and difficulty progression. [M1, V2, V4]
- **FR-2.4 — Active flight:** While alive, flight input shall control the bird, the world shall scroll, hazards shall spawn continuously, and the current score shall remain visible. [M1, M2, V3]
- **FR-2.5 — Defeat:** Contact with a hazard, floor, or ceiling shall immediately end the active run. On defeat, bird flight physics, obstacle spawning, obstacle movement, scoring, and difficulty progression shall stop so no gameplay state continues changing behind the result presentation. [M3, V2]
- **FR-2.6 — Result:** Defeat shall reveal a themed result panel showing the final score, the all-time best score, new-record feedback when applicable, the secondary run feedback required by FR-7.1, and one clear retry control. [M3, D3, D4, V3, A4]
- **FR-2.7 — Retry:** Activating retry shall clear the previous run's hazards and transient effects, reset score and difficulty to their initial values, restore the bird to its initial position and ready-hover condition, and return directly to the ready state without relaunching the executable. [M4, V2, V4]

## 3. One-Button Flight

- **FR-3.1:** A single primary action shall support mouse click, touchscreen tap, and a keyboard key such as Space. All supported inputs shall invoke the same flight action. No directional input shall be required. [M1]
- **FR-3.2:** During active flight, gravity shall continuously accelerate the bird downward, producing a falling arc rather than a fixed downward speed or rail-based motion. [M1]
- **FR-3.3:** Every accepted flight action shall set the bird's vertical velocity to the same upward impulse value, replacing accumulated downward velocity. Repeated actions shall therefore produce predictable, controllable rising and falling arcs without teleporting the bird. [M1]
- **FR-3.4:** Each impulse shall produce visible flap feedback through wing animation, pose change, particles, or a comparable authored effect. The bird shall also visibly communicate vertical motion through velocity-based tilt, animation, or both. [V2, A2]
- **FR-3.5:** The bird shall have recognizable metallic-bird character art, a distinct non-primitive silhouette, visible mechanical detail, and at least one animated state such as wing flapping, ready bobbing, or velocity tilt. [A1, A2]

## 4. Endless Corridor and Hazards

- **FR-4.1:** Hazards shall be generated as matched top-and-bottom pairs beyond the right edge of the viewport and move left through the playfield. [M2]
- **FR-4.2:** New pairs shall be generated at regular, predictable spacing for the current difficulty tier. Spawning shall continue for as long as the run remains active, and expired pairs shall be removed only after leaving the left side. [M2]
- **FR-4.3:** Every pair shall expose one clearly readable vertical passage. The passage height shall be uniform within a difficulty tier; it shall not vary randomly from pair to pair. If progression changes gap height, the change shall occur only at a defined tier boundary and shall preserve a fair traversable opening. [M2, D1, V1]
- **FR-4.4:** Each pair's gap center shall be randomized within bounds that keep the entire safe opening clear of the lethal ceiling and floor. Consecutive placements shall remain reachable under the configured flight physics and obstacle spacing. [M2, D1]
- **FR-4.5:** Obstacles shall move at a constant horizontal speed within the current difficulty tier. A speed change shall occur as a discrete progression event rather than as jitter within a tier. [M2, D1]
- **FR-4.6:** At least three authored and visually distinct hazard presentations shall occur during play, such as detailed pipe stacks, plasma gates, or mechanical shutters. Each variant shall use materially different sprite/illustration structure rather than only a recolor or text label, while preserving a visually obvious safe passage and accurate collision boundaries. [D2]
- **FR-4.7:** Hazards shall display industrial surface detail such as seams, braces, vents, wear, illuminated edges, warning markings, energy effects, or moving components. Their lethal extents shall be visually legible without debug overlays. [V1, A3]

## 5. Collision, Defeat, and Feedback

- **FR-5.1:** Collision tests shall cover the bird against both members of every hazard pair and against the visible floor and ceiling boundaries. The collision geometry shall correspond closely to the visible silhouettes. [M3, V1]
- **FR-5.2:** The bird shall not pass through lethal surfaces. A collision shall trigger defeat on the first detected contact and only once per run. [M3]
- **FR-5.3:** Defeat shall have an immediate visible response, such as a hit flash, sparks, bird damage pose, brief screen shake, or equivalent themed impact effect, followed by the frozen world and result panel. [V2]
- **FR-5.4:** The transition into the frozen defeat/result state shall not award points for obstacles that have not already been validly passed. [M3, M4]

## 6. Scoring and Records

- **FR-6.1:** Each run shall begin with a current score of exactly zero. [M4]
- **FR-6.2:** A hazard pair shall award exactly one point when the bird has moved completely beyond that pair's scoring boundary while alive. Each pair shall be scoreable only once, regardless of its visual variant. [M4]
- **FR-6.3:** A score gain shall update the visible score immediately and produce observable feedback such as a pulse, glow, particle cue, or brief animation. [V2]
- **FR-6.4:** The game shall maintain one all-time best score in persistent local storage. It shall load this value before displaying the title screen and shall display it on both title and result screens. [D3, V3]
- **FR-6.5:** At the end of a run, if the final score is strictly greater than the stored best, the game shall update and save the best score and show a conspicuous “new best” or equivalent record indicator on the result panel. Equal or lower scores shall not be labeled as a new record. [D3]
- **FR-6.6:** Missing, empty, or invalid save data shall be handled by using a best score of zero without preventing the game from launching or completing the loop. [D3, BUILD]

## 7. Difficulty and Replay Feedback

- **FR-7.1:** The game shall include at least one dynamic secondary feedback system beyond current/best score. It shall be driven by the current run and visible to the player; acceptable implementations include a medal earned from score thresholds, a consecutive-pass streak, a current speed-tier label, run-distance statistics, or milestone cues. Static decorative text does not satisfy this requirement. [D4]
- **FR-7.2:** Difficulty shall advance through at least three total pacing tiers during a sufficiently long run, thereby producing at least two observable tier changes after the initial tier. [D1]
- **FR-7.3:** Each tier change shall alter at least one survival-relevant parameter: scroll speed, safe gap height or placement margin, obstacle cadence, or a readable hazard behavior. At least two changes shall be perceptible during play and shall affect timing decisions rather than only appearance. [D1]
- **FR-7.4:** Tier changes shall preserve fair gaps and reachable consecutive placements. They shall be communicated through visible feedback such as a tier banner, warning cue, environment response, or speed indicator so the player can recognize the escalation. [D1, D4, V2]
- **FR-7.5:** Difficulty and secondary run feedback shall reset to their initial-run state on retry. Persistent best score shall not reset. [D3, D4, V2]

## 8. Environment, Readability, and UI Art

- **FR-8.1:** The playfield shall depict a dark industrial wasteland beneath a crimson sky, including a distant ruined skyline and atmospheric smog, haze, or particles. [A1, A3]
- **FR-8.2:** The background shall contain multiple depth layers or equivalent depth cues, with at least one layer scrolling at a different rate from the foreground hazards. Background motion and contrast shall not obscure the bird, safe gaps, or collision surfaces. [V1, A3]
- **FR-8.3:** The bird shall remain visually distinct from hazards and the background throughout motion. Safe openings, the lethal floor and ceiling, incoming hazards, and the bird's trajectory shall be judgeable at gameplay speed without explanatory debug text. [V1]
- **FR-8.4:** The title, ready prompt, in-run score, result panel, best-score display, and retry control shall use a consistent cyberpunk palette, styled typography, spacing, borders/panels, and glow or comparable effects. No primary UI element shall appear as an unstyled default Godot Label or Button. [V3, A1, A4]
- **FR-8.5:** All required text shall have sufficient contrast against its immediate background and shall not clip, overlap other required information, or extend outside the 1280×720 viewport in any game state. [V3]
- **FR-8.6:** The title, gameplay HUD, and result panel shall share the same visual language as the metallic bird and industrial hazards, avoiding mismatched generic or placeholder assets. [A1, A4]

# Acceptance Criteria

## AC-1 — Build and Launch [BUILD]

Given the completed project, when `godot --headless --path /workspace/game --quit-after 5` is run, then Godot exits with code 0 and reports no fatal project, script, resource, or startup errors.

## AC-2 — Complete Session Flow [V4, V3]

Given a fresh launch, when the player starts, supplies the first flight input, collides, and chooses retry, then the game proceeds through title → ready → active flight → defeat/result → ready in one executable session. Each state exposes its required title/best score, input prompt, current score, or final/best/retry information.

## AC-3 — Ready State and Flight Physics [M1, V2, A2]

Given the ready state, when no input is supplied, then the bird visibly hovers without falling and the corridor remains stationary. When the first input is supplied, the bird receives an upward impulse, gravity begins, and subsequent inputs consistently reset its vertical velocity upward so that repeated input controls a sequence of visible arcs. Flap and motion animation visibly respond.

## AC-4 — Endless Paired Obstacles [M2]

Given an active run long enough to observe multiple hazards, then complete top/bottom pairs repeatedly enter from off-screen right, maintain regular spacing and a uniform gap for the current tier, scroll left at the tier's constant speed, and continue spawning. Their gap centers vary within safe, reachable vertical bounds.

## AC-5 — Collision and Freeze [M3, V2]

Given active flight, when the bird first touches any pipe/gate/shutter collision surface, the floor, or the ceiling, then defeat occurs immediately, an authored impact response is visible, gameplay physics and world progression freeze, no further points accrue, and the result panel appears.

## AC-6 — Score and Retry Reset [M4]

Given a new run, then score is zero. When the bird completely passes one hazard pair alive, score increases by exactly one once and gives visible score feedback. When retry is chosen after defeat, old obstacles are removed, score returns to zero, initial difficulty is restored, and the bird returns to ready hover without an executable restart.

## AC-7 — Difficulty Progression [D1]

Given a sufficiently long uninterrupted run, then the player encounters an initial pacing tier followed by at least two observable tier transitions. The transitions alter survival-relevant timing through speed, cadence, gap/margins, or hazard behavior, are visibly announced, and retain readable, physically reachable openings.

## AC-8 — Authored Hazard Variety [D2]

Given continued play across the available progression, then at least three structurally and visually distinct authored hazard presentations occur. Each variant is more than a recolor, retains a clear safe gap, and uses detailed art whose visible lethal boundary matches collision behavior.

## AC-9 — Persistent Best Score [D3]

Given a run that exceeds the previous best, when defeat occurs, then the result panel displays the new final/best score and a new-record indicator, and the value is saved. After closing and reopening the game, the title shows that saved best. A non-record run does not show the new-record indicator, and absent or corrupt save data safely yields a best of zero.

## AC-10 — Secondary Replay Feedback [D4]

Given active play and score/progression changes, then at least one visible secondary system—medal, streak, speed tier, run statistic, or milestone feedback—changes in response to actual run performance and is represented in the gameplay or result presentation. It resets appropriately on retry unless it is explicitly a persistent achievement.

## AC-11 — Readability and State Feedback [V1, V2, V3]

At 1280×720 and during full-speed play, the bird, safe opening, approaching hazards, floor, ceiling, and score are simultaneously distinguishable without debug labels. Flight impulses, points, collision/defeat, frozen state, and retry reset each have an observable visual response. Required UI text remains legible, separated, and unclipped in every state.

## AC-12 — Shippable Cyberpunk Art Direction [A1, A2, A3, A4]

Across title, gameplay, and result views, the game consistently presents authored metallic-bird character art and animation; detailed neon-industrial hazards; a layered crimson-sky, ruined-skyline environment with atmospheric effects; and custom cyberpunk UI chrome. Primary visuals do not rely on primitive placeholders, untextured bars, plain solid backgrounds, or default Godot controls.
