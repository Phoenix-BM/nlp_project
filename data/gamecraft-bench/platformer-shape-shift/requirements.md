# Overview

Shape Shift is a complete, polished puzzle-platformer vertical slice built in Godot 4. The player controls one polymorphic creature and solves traversal puzzles by instantly changing among a heavy cube, a bouncy sphere, and a gliding triangle. The defining play pattern is to use each form's visibly and physically distinct properties, including changing form while airborne, to reach a goal crystal.

The game contains 40 unique levels arranged as four sequentially unlocked worlds of ten levels each. The worlds progressively teach the cube, sphere, and triangle before combining all three. Optional stars, per-level completion statistics, and persistent world-select progress support replay.

The game must launch successfully as a Godot project from `/workspace/game/`, including in headless mode, without fatal errors.

## Game Purpose

The game must provide short, readable platforming chambers in which the player learns form-specific physical rules and then combines them. A successful experience makes a transformation's physical effect immediate, makes the required environmental interactions legible, and rewards both reaching the goal and taking skillful routes to optional stars.

# Functional Requirements

## Player Control and Transformation

- The player can traverse platforming environments with movement appropriate to a side-view puzzle-platformer.
- The player can select the cube, sphere, or triangle directly with the `1`, `2`, and `3` keys respectively.
- A cycle-form input must also be available and must advance through all three forms in a consistent order.
- A valid form input transforms the creature immediately, including while the creature is airborne. Transformation must not reset the level or interrupt the current traversal sequence.
- Momentum must behave consistently with the newly selected form so that changing form during an arc has an immediate, useful physical consequence.
- The gameplay HUD must continuously identify the current form and show all currently available transformation choices and their controls. Forms not yet introduced by progression must not be presented as usable.

## Form Physics and Exclusive Abilities

- **Cube:** The cube is dense, falls faster than the other forms, and has high traction on surfaces. Only the cube can activate weight-sensitive pressure plates and break fragile floors.
- **Sphere:** The sphere is elastic and has low surface traction. It ricochets from walls and suitable surfaces while preserving momentum, and successive useful bounces must allow it to gain enough height to reach elevated areas inaccessible through the other forms' normal movement.
- **Triangle:** The triangle is light and drifty. While airborne it glides horizontally with gradual descent rather than remaining aloft indefinitely. This limited glide must cross designated wide gaps that the cube and sphere cannot cross directly. Updrafts must lift or sustain the triangle and enable form-specific routes.
- The three forms must differ observably in silhouette, animation, falling behavior, traction, and collision response; they must not be cosmetic variants sharing effectively identical physics.

## Environmental Puzzle Rules

- Levels must use at least these five distinct, visually identifiable puzzle element types: pressure plates, fragile floors, bounce surfaces, updrafts, and wide gaps or spike-lined hazards.
- Pressure plates visibly depress when activated by the cube and visibly change any connected mechanism or route state. The sphere and triangle cannot activate weight-sensitive plates.
- Fragile floors visibly break under a qualifying cube impact and remain non-solid for the remainder of that attempt. The other forms cannot break them.
- Bounce surfaces provide the sphere with a meaningful rebound or height advantage and do not give an equivalent traversal advantage to the cube or triangle.
- Updrafts provide a meaningful lift or glide extension to the triangle and do not provide an equivalent route to the other forms.
- Wide gaps and hazards must be laid out so their intended form requirement cannot be bypassed by ordinary movement in an unintended form.
- Contact with a lethal hazard or falling outside the chamber must restart the current level attempt in a defined playable state.
- At least one level, and the combined-form challenges in World 4 generally, must require a true airborne chain: launch or bounce as one form, change to a second form during the arc, and land or interact as a third form. Such a required sequence must not be solvable using only one form.

## Levels, Worlds, and Progression

- The game must contain exactly four worlds with exactly ten playable levels per world, for 40 levels total.
- Every level must have a unique, complete puzzle layout rather than being a cosmetic duplicate or trivial rearrangement.
- World 1 teaches the cube's weight, grip, pressure-plate activation, and fragile-floor breaking. The cube is the progression focus.
- World 2 introduces the sphere and teaches bouncing, wall ricochets, momentum preservation, and access to elevated routes while retaining previously learned mechanics where useful.
- World 3 introduces the triangle and teaches gliding, gradual descent, updraft use, and precision floating while retaining previously learned mechanics where useful.
- World 4 makes all three forms available and combines their mechanics in puzzles that demand rapid, fluid, mid-air transformation sequences.
- Levels within each world must introduce that world's concepts in a learnable progression before testing combinations of them.
- Worlds unlock sequentially. Initially World 1 is accessible; completing the required preceding content unlocks the next world. Locked worlds and levels must be clearly distinguished and cannot be entered.
- Each level contains one clearly visible goal crystal. Touching the goal crystal completes the level and records the result.

## Optional Stars and Progress Tracking

- Every level contains at least one optional collectible star. Stars must be placed on routes that demand creative form use, accurate movement, or a difficult sequence rather than unavoidable placement on the main path.
- Collecting a star records it for the current attempt and gives immediate visual feedback. Stars are not required to complete a level or unlock normal progression.
- The game must retain completed levels, unlocked worlds, best or recorded completion results, and collected-star status when navigating between the level and menu screens.
- The world-select screen must display overall completion progress and the number of stars collected relative to the total available. It must also make completed, available, and locked content visually distinguishable.

## Screens and Game Flow

- The game opens on a styled title screen that displays the name **Shape Shift** and shows the cube, sphere, and triangle orbiting or visibly moving around the title.
- The title screen provides an obvious action that enters the world-select screen.
- The world-select screen presents four visually distinct worlds, each with ten level entries and its lock, completion, and star status.
- Selecting an unlocked level starts that level without requiring an application restart.
- Completing a level opens a styled level-complete screen showing, at minimum, that attempt's elapsed time, stars collected versus stars available, and number of form switches.
- The completion screen provides a route back to world select. The complete flow—title, world select, level, completion, and return to world select—must work in one running session.

## Visual Presentation and Feedback

- The game must be composed for clear play and readable UI at 1280×720. Important HUD text and icons must remain on screen and must not overlap gameplay-critical information.
- The three forms must use distinct, polished illustrated or sprite artwork with visible personality. Plain programmatic primitives or uniform solid-color shapes are not acceptable as the final form art.
- Each world must use authored environment and tile artwork with a distinct visual theme, while all four remain part of one coherent, colorful puzzle-platformer art direction. World differences must extend beyond labels or simple color swaps.
- Pressure plates, fragile floors, bounce surfaces, updrafts, hazards, stars, and goal crystals must each have distinct authored art and be identifiable by appearance before interaction. The goal crystal and stars must stand out from background scenery.
- Title, world select, gameplay HUD, star displays, and completion screen must use consistently themed UI art and styled controls rather than raw default Godot widgets.
- Every form change must play a brief, clearly visible morph effect without delaying the physics change.
- Sphere impacts must show squash-and-stretch feedback synchronized to the bounce.
- Triangle gliding must produce visible wind or air particles.
- A cube-activated pressure plate must visibly move into its depressed state, and a fragile floor must visibly react as it breaks.
- Reaching the goal must trigger an unmistakable celebratory animation or effect before or as the completion results appear.

# Acceptance Criteria

- **AC-01 — Build and startup:** Running `godot --headless --path /workspace/game --quit-after 5` exits successfully with code 0 and no fatal errors. The normal build opens on the styled Shape Shift title screen. *(BUILD, V1)*
- **AC-02 — Complete three-form control:** In a playable level where all forms are unlocked, `1`, `2`, `3`, and the cycle input allow selection of all three forms on the ground and in mid-air. Each form has its specified, visibly distinct physics and authored sprite treatment. *(M1, V3, V4, A2)*
- **AC-03 — Heavy interactions:** A cube can depress a pressure plate and break a fragile floor under the level's qualifying impact, with visible reactions; attempting the same interactions as sphere or triangle does not trigger them. *(M2, D4, A4)*
- **AC-04 — Bounce traversal:** A sphere can ricochet from walls and bounce surfaces, shows squash-and-stretch, and can use the rebounds to reach a required elevated route that cube and triangle cannot reach by ordinary movement. *(M3, D4, A4)*
- **AC-05 — Glide traversal:** A triangle can cross a required wide gap by gliding with gradual descent and can use updrafts, with wind-particle feedback; cube and sphere cannot directly cross the same gap through ordinary movement. *(M4, D4, A4)*
- **AC-06 — Required transformation chain:** At least one completable puzzle requires the player to launch as one form, switch to another while airborne, and land or interact as the third; attempts to finish that puzzle with one form cannot succeed. *(M5)*
- **AC-07 — Content count and variety:** World select exposes four worlds of ten unique playable level layouts each. Every world contains authored environment variants and form-specific puzzle elements rather than repeated layouts, text-only differences, or simple recolors. *(D1, A1, A2)*
- **AC-08 — Teaching progression:** A fresh save begins with World 1 and its cube-focused teaching content available. Normal progression subsequently introduces sphere-focused World 2, triangle-focused World 3, and all-form World 4 in that order; unavailable forms/content cannot be used early. *(D2)*
- **AC-09 — Collectibles:** Every one of the 40 levels has at least one visible optional star on a skillful or creative route. A level remains completable without its stars, collected stars provide feedback, and totals are recorded toward overall completion. *(D3, V3)*
- **AC-10 — Completion tracking:** Touching a level's visible goal crystal completes the level. The resulting screen accurately reports elapsed time, collected/available stars, and form-switch count, and world select accurately reports overall progress and star totals. *(D5, V3)*
- **AC-11 — Continuous navigation:** In one running session, the player can navigate title → world select → unlocked level → completion results → world select without a broken transition or restart. *(V2)*
- **AC-12 — 1280×720 readability:** At 1280×720, each form, environmental element type, hazard, star, goal, current-form indicator, and available-form control is distinguishable at a glance and is not obscured or clipped. *(V3, V4)*
- **AC-13 — Authored presentation:** Title, worlds, forms, environmental elements, HUD, selection screens, and results screen use cohesive illustrated or pixel-art assets and themed UI; default widgets, untextured geometry, and solid programmatic shapes do not dominate the finished presentation. *(M1–M5, D1–D5, V1–V4, A1–A3)*
- **AC-14 — State feedback:** Visual inspection confirms a morph effect on transformations, squash-and-stretch on bounces, wind particles during gliding, depression on activated plates, a break reaction on fragile floors, and a celebration upon level completion. *(A4)*
