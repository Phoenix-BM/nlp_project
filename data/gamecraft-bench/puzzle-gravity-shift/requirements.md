# Overview

Gravity Shift is a complete, shippable 2D physics-puzzle micro-game for Godot 4. The game presents a campaign of obstacle-filled chambers in which the player guides a ball to an exit portal solely by rotating gravity in 90-degree increments. Gravity affects the ball and other loose physics objects, allowing the player to create collisions, destroy terrain, operate mechanisms, and set off readable chain reactions that reshape each chamber.

The game shall use a coherent abstract-geometric visual style with authored illustrated or pixel-art assets rather than relying on default Godot controls, plain solid-color rectangles, or untextured programmatic geometry. It shall be designed for clear presentation at 1280×720 and include the navigation, feedback, animation, failure recovery, progression, and content depth expected of a polished vertical slice.

## Game Purpose

The player's goal is to determine and execute a sequence of gravity rotations that carries the ball from its starting position to the chamber's exit portal. The player cannot directly move, push, or steer the ball. Instead, the player must anticipate how each rotation will move every affected object and use those interactions to open routes, avoid hazards, activate mechanisms, and orchestrate multi-event chain reactions.

The campaign shall teach basic gravity navigation first, introduce destructible terrain and mechanisms in later chambers, and culminate in puzzles combining multiple mechanics. Failure must permit immediate recovery, while undo must support experimentation without requiring a complete restart after every unsuitable gravity shift.

# Functional Requirements

## Application Flow and Navigation

- The game shall open on a styled title screen rather than beginning directly in a chamber.
- The title screen shall establish the abstract-geometric theme with floating geometry, directional-arrow imagery, and styled navigation controls.
- The game shall provide a world/chamber selection interface that identifies themed worlds and their chambers and allows the player to enter available content.
- The campaign shall contain at least 15 playable chambers distributed across multiple visually distinct themed worlds.
- Campaign progression shall escalate through four broad stages: basic gravity navigation, destructible-terrain puzzles, planned chain-reaction setups, and chambers that combine multiple mechanics.
- Completing a chamber shall display a styled celebration or completion screen and provide a clear route to continue to the next chamber or return to chamber selection.
- A chamber failure shall present an immediate retry option. When a valid undo state exists, undo shall also be available as a recovery option.

## Player Control and Gravity

- Player input shall rotate gravity to one of exactly four cardinal directions: down, left, up, or right.
- Keyboard arrow keys shall set or rotate gravity toward their corresponding cardinal directions. On-screen directional buttons shall provide the same four actions.
- Every accepted gravity change shall count as one move and shall update the persistent gravity indicator.
- The player shall have no direct movement controls for the ball; the ball's translation shall result from gravity, momentum, collisions, conveyors, magnetic attraction, and other chamber mechanics.
- When gravity changes, all gravity-affected physics objects—including the ball, weighted boulders, and loose blocks—shall accelerate in the new direction until stopped or redirected by a surface or another interaction.
- The ball shall visibly roll while traveling along a surface and shall exhibit controlled bounce or impact response rather than snapping between positions.
- Input handling shall prevent a rapid series of inputs from skipping required collision, destruction, or mechanism resolution. Each resulting event sequence must remain observable before another shift can invalidate it.

## Chamber Composition and Completion

- Every chamber shall visibly contain the ball, an exit portal, enclosing or supporting solid terrain, and the obstacles or mechanisms required by its puzzle.
- Guiding the live ball into the exit portal shall complete the current chamber.
- Objects other than the ball shall not complete a chamber when they enter or overlap the exit.
- Solid terrain shall stop affected objects and shall remain intact unless it is explicitly designated as destructible or is adjacent terrain eligible for explosion damage.
- Chamber geometry shall prevent the ball and required puzzle objects from silently escaping the playable area. Any intentional open boundary shall be treated and communicated as a void hazard.
- Each chamber shall have a solvable intended sequence from its initial state, and restarting the chamber shall restore that exact initial state.

## Destructible Terrain

- The game shall include at least these three visually and behaviorally distinct destructible terrain types:
  - Crumbling blocks shall record qualifying landings or impacts, display a cracked damage state after the first qualifying impact, and break after the configured landing threshold. The threshold shall be one or two landings and shall be consistent or visibly communicated for each block variant.
  - Explosive crates shall display a recognizable explosive identity and shall detonate after a sufficiently hard physics impact. Their explosion shall destroy eligible adjacent destructible terrain and affect nearby loose objects.
  - Fragile glass platforms or blocks shall shatter immediately when struck or landed on by a qualifying heavy object.
- Fragile platforms shall shatter under weighted boulders or other explicitly heavy objects; light contact that is not defined as qualifying shall not destroy them.
- Destruction shall permanently remove or replace collision geometry for the remainder of the current chamber attempt, thereby changing the traversable layout.
- Destructible objects shall visibly communicate their current condition through authored damage art, such as cracks, missing fragments, or an anticipatory glow before an explosion.
- Destruction shall include distinct audiovisual and animated feedback. Crumbling blocks shall fragment, glass shall shatter, and explosions shall use a blast animation and particles.

## Interactive Objects and Mechanisms

- At least three distinct interactive-object types shall appear across the campaign, with authored visual identities that communicate their functions.
- The available interactive set shall include:
  - Pressure switches that become active while sufficient weight rests on them and drive a visible linked mechanism, such as a door or barrier.
  - Conveyor surfaces that apply lateral motion along the conveyor direction to contacting objects, including while gravity is producing a fall or slide.
  - Magnetic walls that visibly attract the ball within their effective range and alter its gravity-driven path without giving the player direct steering control.
  - Weighted boulders that fall under rotated gravity, collide with other objects, satisfy weight-based switches, and can break terrain designated as fragile under heavy impact.
- A mechanism's active and inactive states shall be visibly distinguishable, and a switch-controlled route shall update its collision behavior consistently with the shown state.
- Physics objects shall interact with one another so that impacts and settled weight can propagate consequences rather than passing through or ignoring related objects.

## Chain Reactions

- The campaign shall include puzzles in which a single gravity shift can initiate at least two causally linked events, such as a boulder striking an explosive crate, the blast destroying a wall, and debris or a boulder activating a switch.
- Later puzzles shall require the player to use prior gravity shifts to position objects before triggering a subsequent multi-step reaction.
- Chain-reaction events shall resolve in a visibly ordered sequence with short timing separation, animation, particles, object motion, and mechanism feedback so the player can identify cause and effect.
- Resulting terrain destruction and mechanism changes shall affect subsequent gravity shifts within the same attempt.

## Hazards and Failure

- At least three visually and behaviorally distinct hazard types shall appear across the campaign.
- The hazard set shall draw from and support the intended challenges of:
  - Spikes mounted on specific surfaces, which destroy the ball on contact with their damaging side.
  - Lava pools, which destroy the ball on contact.
  - Void gaps or open boundaries, which destroy the ball when it crosses the defined failure boundary.
  - Laser beams whose active state depends on specified gravity orientations and which destroy the ball while active on contact.
  - Timed hazards that visibly telegraph safe and dangerous phases and destroy the ball during their dangerous phase.
- Hazards shall use distinctive warning artwork and active-state effects so they cannot be confused with safe terrain or decorative elements.
- Hazard contact shall stop normal play, show clear destruction/failure feedback for the ball, and offer instant retry; undo shall remain available when the recorded state permits it.
- Retry shall reset the ball, objects, destroyed terrain, mechanisms, hazard phases where applicable, move count, gravity direction, and undo history to the chamber's initial state.

## Undo System

- Before each accepted gravity shift, the game shall record a restorable snapshot of the chamber state.
- Undo shall restore the state immediately before the most recent gravity shift, including gravity direction, ball and loose-object transforms and motion, terrain damage/destruction, explosive state, switch and mechanism state, hazard state as needed for determinism, and move count.
- Multiple successive undo operations shall be supported while earlier snapshots remain in the current attempt's history.
- Undo shall be unavailable when no prior gravity shift exists, and the HUD shall clearly show that unavailable state.
- Performing a new gravity shift after undo shall discard any abandoned forward history.
- Undo shall not carry between chambers or survive a full retry.

## HUD and Player Feedback

- During gameplay, a persistent themed HUD shall display the current gravity direction, current chamber number, move count, and whether undo is available.
- The gravity indicator shall use a prominent directional arrow or equivalent illustrated symbol and shall update immediately when gravity changes.
- The chamber number shall identify the player's location in campaign progression, including world context where space permits.
- The move counter shall start at zero on a fresh chamber attempt, increment once per accepted gravity shift, decrement or restore appropriately on undo, and reset on retry.
- Solid terrain, each destructible type, every hazard type, interactive objects, loose physics objects, the ball, and the exit portal shall remain visually distinguishable at 1280×720.
- The exit portal shall use persistent animation or effects that mark it as the objective.
- Gravity rotations, impacts, damage, destruction, switch activation, exit entry, failure, and transitions shall each provide immediate visible feedback.

## Presentation, Art, and Animation

- Chambers, objects, effects, menus, and HUD shall share a clean abstract-geometric visual language using bold colors, textured surfaces, and spatial-depth cues.
- The game shall use authored sprites, illustrated elements, textured tiles, or pixel-art assets for gameplay and interface presentation. Default Godot widgets and raw untextured primitives shall not be the final presentation.
- The ball shall have material shading or illustrated surface detail that distinguishes it from generic geometry.
- Terrain tiles shall have textured surfaces, destructible variants shall have unique silhouettes or artwork rather than color-only variants, and hazards shall have dedicated warning motifs.
- Themed worlds shall have visibly distinct authored backgrounds, terrain treatments, or object art while retaining a consistent overall visual language.
- Gravity changes shall have a polished transition cue, such as a rotating arrow, chamber accent motion, or camera/effect response, without obscuring the puzzle state.
- Falling and collision motion shall be smoothly animated by physics. Explosions shall emit particles, crumbling blocks and glass shall produce fragments, and completion/failure transitions shall avoid instant screen snaps.
- Title, selection, gameplay, completion, and retry transitions shall be smooth and shall preserve legibility throughout.

## Technical and Runtime Requirements

- The game shall be implemented as a Godot 4 project rooted at `/workspace/game/` in its target execution environment.
- The project shall launch successfully with `godot --headless --path /workspace/game --quit-after 5`, exit with code 0, and produce no fatal errors.
- All required screens and core game state shall initialize without depending on editor-only state.
- The game shall remain fully readable and playable at a 1280×720 viewport.

# Acceptance Criteria

- **AC-01 — Launch:** Running `godot --headless --path /workspace/game --quit-after 5` exits successfully with code 0 and no fatal errors.
- **AC-02 — Navigation:** A fresh launch shows a styled title screen. From it, the player can reach a styled world/chamber selector, start a chamber, complete it, and use the completion screen to continue or return to selection.
- **AC-03 — Gravity-only control:** In a chamber, each of the four arrow-key or on-screen direction inputs changes gravity to down, left, up, or right. The ball has no direct movement input, and the ball, boulders, and loose blocks all fall according to the selected gravity until collision or another mechanic changes their motion.
- **AC-04 — HUD accounting:** The HUD persistently and correctly shows gravity direction, chamber number, move count, and undo availability. One accepted gravity shift increments the count once; undo restores the preceding count; retry resets it to zero.
- **AC-05 — Completion and failure:** Only the ball entering the exit completes a chamber. Contact with each implemented hazard destroys the ball and exposes immediate retry, and retry exactly restores the chamber's starting layout and state.
- **AC-06 — Undo fidelity:** After shifts that move objects, damage or destroy terrain, trigger an explosion, or activate a mechanism, undo restores the complete state from before the latest shift. Repeated undo works through available history, and a new move after undo replaces abandoned forward history.
- **AC-07 — Destruction variety:** Playable campaign content demonstrates crumbling blocks with visible staged damage and threshold-based breakage, explosive crates that detonate on hard impact and destroy eligible adjacent terrain, and fragile glass that shatters immediately under a qualifying heavy impact. Each type uses distinct authored art and behavior.
- **AC-08 — Permanent layout change:** Once destructible terrain breaks, its collision no longer blocks the route for the remainder of that attempt; retry restores it and undo restores its prior state when applicable.
- **AC-09 — Interactive variety:** Across the campaign, at least three distinct interactive-object types are operational. Pressure switches respond to weight and control linked mechanisms, conveyors add motion, magnetic walls attract the ball, and weighted boulders participate wherever those types are included.
- **AC-10 — Chain reaction:** At least one chamber requires setup across multiple gravity shifts and contains a shift that triggers a visibly sequential cascade of two or more linked events. The cascade changes the usable chamber state and remains readable from its timing and effects.
- **AC-11 — Hazard variety:** At least three distinct hazard types appear in playable chambers, use distinct warning art, and impose their specified contact, orientation, or timing rule rather than functioning as cosmetic variants of one hazard.
- **AC-12 — Campaign depth:** The selector exposes at least 15 playable, solvable chambers across themed worlds. Early chambers teach navigation, middle chambers introduce destruction and mechanisms, and later chambers combine mechanics and planned chain reactions.
- **AC-13 — Visual readability:** At 1280×720, a reviewer can distinguish the ball, exit, solid terrain, all destructible types, hazards, mechanisms, and loose objects without relying solely on text labels or color swaps; the gravity direction remains continuously visible.
- **AC-14 — Authored presentation:** Gameplay and menus use coherent authored illustrated, textured, or pixel-art assets. Terrain has surface detail, the ball has shading/detail, damage states are visible, hazards have warning aesthetics, and controls are styled rather than default Godot widgets.
- **AC-15 — Animation polish:** The ball visibly rolls and responds to impacts, gravity shifts have a transition cue, explosions use particles, destructible objects fragment or shatter, chain events are temporally staged, and screen transitions are smooth rather than instantaneous snaps.
