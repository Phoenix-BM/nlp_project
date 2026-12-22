# Overview

Puzzle Magnet Lab is a complete, shippable 2D, turn-based, grid-based magnetic puzzle game built in Godot 4. The game takes place in laboratory chambers containing walls, floor tiles, magnetic objects, switches or pressure plates, gates, hazards, and an exit. The player solves each closed-system puzzle by moving one tile per turn, changing polarity, and using attraction and repulsion to guide the energy core to the exit.

The central rule is consistent throughout the game: equal polarities repel and opposite polarities attract. Puzzles must make the consequences of each turn spatially legible and must progress from basic single-object interactions to multi-step rooms combining polarity changes, gates, hazards, and setup moves.

## Game Purpose

The player's goal is to deliver the energy core to the marked exit in each chamber. Success depends on anticipating how magnetic objects will move, arranging objects to activate gates or clear routes, and avoiding irreversible hazardous outcomes. Undo and reset make experimentation recoverable, while visible movement, effects, counters, and result screens communicate the consequence of every action.

# Functional Requirements

## Application Flow and Screens

- On normal startup, the game shall display a styled title screen rather than entering a puzzle immediately. The screen shall show the name **Puzzle Magnet Lab**, a clearly identifiable Start control, and authored laboratory or magnetic imagery. Activating Start shall enter the first available level. [V1]
- During gameplay, a persistent themed HUD shall show the current level identity, the number of counted moves made in the current attempt, and a concise objective telling the player to guide the energy core to the exit. [V2]
- The gameplay screen shall expose both Undo and Reset controls without requiring the executable to be restarted. Their input bindings, if any, shall also be communicated on screen. [V3]
- Solving a level shall stop normal puzzle input and display a styled completion screen that identifies the solve and offers the next level when one remains, plus title navigation. On the final level, the completion screen shall celebrate completion of the full set and offer replay or title navigation. [V3]
- Entering a defined failure state shall stop normal puzzle input and display a styled failure screen with Retry and title navigation. Retry shall reload the current level's initial state without restarting the executable. [V3]
- Menus, HUD, controls, and result screens shall use a deliberate laboratory-themed visual style rather than default Godot control styling. [V1, V2, V3, A1]

## Grid, Turns, and Collision

- Every puzzle chamber shall present a visible, regular 2D tile grid whose walls, traversable floor, blocked cells, hazards, gates, interactive tiles, movable objects, energy core, player-controlled magnetic source, and exit can be distinguished at a glance. [M1]
- Player or energy-core traversal shall occur only in whole-tile increments. No controllable game piece may move freely between arbitrary world positions. [M1]
- A movement command shall attempt to move the player-controlled piece by exactly one orthogonally adjacent tile; diagonal traversal is not permitted. A move into a wall, closed gate, blocked cell, or otherwise occupied non-enterable tile shall not pass through that obstacle. [M1]
- Puzzle state shall advance in discrete turns. Magnetic reactions caused by a committed action shall resolve in a deterministic order before another player action is accepted, so identical states and inputs produce identical results.
- The move counter shall increment for each committed action that changes puzzle state, including successful grid movement and player-controlled polarity changes. Rejected inputs that leave the state unchanged shall not increment it.
- Movable objects shall remain aligned to grid cells and shall not overlap walls, closed gates, or other solid objects. Magnetic motion shall stop at the last legal cell when the next cell is blocked; objects shall never pass through blockers.

## Polarity and Magnetic Interaction

- The player-controlled magnetic source shall always have one of two polarity states, positive or negative. Each magnetic movable object that participates in attraction or repulsion shall likewise have an explicit positive or negative polarity. [M2, D3]
- When the source interacts magnetically with an aligned object of the same polarity, the object shall move away from the source along the applicable grid axis, subject to collision and hazard rules. When it interacts with an aligned object of the opposite polarity, the object shall move toward the source along that axis, subject to the same rules. These two alignments shall produce visibly different object motion rather than cosmetic-only changes. [M2]
- Magnetic interaction shall be capable of moving an object without conventional contact pushing. Direct physical pushing alone shall not substitute for attraction and repulsion. [M2]
- The player shall have a deliberate polarity-flip action that toggles the source between positive and negative. After a flip, the changed polarity shall govern the next magnetic interaction; an object that was repelled before the flip shall be attracted afterward when all other conditions are unchanged, and vice versa. [M3]
- If a level contains a polarity-swap switch, activating it shall invert the player's polarity and shall use the same state and feedback rules as the deliberate polarity flip. [M3]
- The current polarity of the player/source and every magnetic object shall be continuously visible through combined non-text indicators, such as distinct pole colors together with plus/minus marks, directional field graphics, or equivalent illustrated cues. Text may supplement but shall not be the only polarity indicator. [D3]
- A magnetic reaction shall visibly animate the affected object traveling from its old cell to its new cell. Attraction and repulsion shall be distinguishable with themed feedback such as field lines, trails, directional pulses, sparks, or polarity flashes. A polarity flip shall produce an immediate visible state-change effect. [A2]
- Where a move triggers multiple magnetic or environmental consequences, the complete cascade shall resolve and be shown before input resumes. The final board state shall reflect every legal consequence in the chain. [D2, A2]

## Interactive Tiles, Gates, Exit, and Hazards

- At least one puzzle shall contain a pressure plate or equivalent placement switch whose state is controlled by a designated magnetic object occupying it. Placing the correct object on the control shall visibly activate it and open or otherwise unblock its linked gate. Removing the object, where the puzzle permits removal, shall visibly deactivate the control and return the linked gate to its closed state unless that level explicitly presents the control as latched. [M4]
- Open and closed gates shall have clearly different appearances and collision states. A closed gate shall block traversal and magnetic objects; an open gate shall expose a traversable path. Gate changes shall use a readable laboratory-themed animation such as sliding panels, illumination, or powered mechanisms. [M4, A2]
- Each exit shall be visually distinct from ordinary floor. A level shall be solved only when the energy core occupies the exit cell after all consequences of the current turn have resolved.
- Hazard cells shall be visually distinct before they are entered. If the energy core or another level-critical object is moved into a hazard, the attempt shall enter a clear failure state. Failure shall never leave the player trapped without Retry, Reset, or title navigation.
- Objects and controls shall provide immediate visual feedback when activated, deactivated, blocked, damaged, or destroyed, so the cause of success, failure, or a changed route is observable. [A2]

## Undo, Reset, and State Restoration

- Before every committed state-changing action, the game shall retain enough state to restore the entire preceding puzzle state, including all piece positions and polarities, switch and gate states, hazard-relevant state, completion/failure state, and move count.
- Undo shall restore exactly the state before the most recent committed action and shall support repeated use back to the level's initial state. Undo shall not reload the executable or advance the level. [V3]
- Reset shall restore the current level's authored initial state, clear its undo history, reset its move count, and dismiss any transient puzzle feedback. [V3]
- Retry from a failure screen shall produce the same board, polarity, gate, switch, object, and counter state as Reset.

## Level Set and Progression

- The shipped game shall contain at least three distinct, selectable or sequentially accessible puzzle levels with materially different chamber layouts and authored visual details. They shall not be copies distinguished only by labels, primitive geometry, or palette swaps. [D1]
- The introductory level shall teach a basic magnetic relationship through a solvable arrangement in which the player uses same-polarity repulsion to clear or reposition an object, or opposite-polarity attraction to place an object on a control.
- A later level shall require the player to change polarity so that an interaction changes from attraction to repulsion or from repulsion to attraction, and shall combine that change with a gate, pressure plate, hazard, or constrained route. [M3, D1]
- At least one advanced level shall combine multiple objects or gates with hazards and require a genuine multi-step setup: an earlier positioning or polarity choice shall enable a later gate opening, safe route, pull, push, or chain reaction. The puzzle shall not be solvable by one action or by merely repeating a single obvious action along a corridor. [D2]
- Across the level set, the playable content shall demonstrate push/repel, pull/attract, polarity swap, reactive gates or controls, hazard avoidance, and sequencing. Multiple mechanics shall be combined in later rooms rather than isolated in identical one-mechanic layouts. [D1]

## Visual and Audio Presentation

- The title, chambers, floor grid, walls, magnetic pieces, energy core, gates, controls, hazards, exit, HUD, and result screens shall share a coherent clean-laboratory art direction, consistent scale, palette, iconography, and rendering style. [A1]
- Primary game visuals shall use real authored sprites, textures, pixel art, or illustrations. Default Godot widgets, untextured geometry, solid-color rectangles, and programmatic primitive shapes shall not be the dominant representation of gameplay, content variants, or UI. [M1, M2, M3, M4, D1, D2, D3, V1, V2, V3, A1]
- Different object categories and level variants shall use recognizable authored asset differences, not only text labels or color swaps. Polarity colors shall remain consistent throughout all screens and levels. [D1, D3, A1]
- Movement, magnetic forces, polarity changes, control activation, gate motion, success, and failure shall have readable visual transitions rather than silently snapping between states. Effects shall remain aligned with the laboratory and magnet theme and shall not obscure the grid or final piece positions. [A2]
- Sound effects and music, if included, shall not be required to understand polarity, object motion, gate state, success, or failure; all essential information shall remain visually available.

## Technical and Boundary Requirements

- The implementation shall be a Godot 4 project located at `/workspace/game/` in its evaluation environment.
- The project shall launch via `godot --headless --path /workspace/game --quit-after 5`, exit successfully, and produce no fatal errors. [BUILD]
- Input shall be ignored while a movement, cascade, gate transition, success transition, or failure transition is resolving, preventing two actions from corrupting or overlapping the turn state.
- A level configuration that leaves a required destination occupied or a movable object blocked shall resolve predictably under the collision rules and shall never place two solid entities in one cell.

# Acceptance Criteria

The game is accepted when all of the following observable conditions are met:

- **Launch and presentation:** The Godot 4 project passes the specified headless launch check. Normal visual startup presents a styled Puzzle Magnet Lab title screen with a Start control and authored magnetic/laboratory imagery. [BUILD, V1]
- **Grid behavior:** In gameplay, the grid and obstacles are plainly visible; controlled motion occurs one orthogonal tile at a time; and walls, closed gates, and occupied cells prevent illegal traversal. [M1]
- **Magnetic rule:** From equivalent arrangements, matching poles visibly move a magnetic object away while opposite poles visibly move it toward the source, without requiring contact pushing. [M2]
- **Polarity control:** The player can visibly toggle polarity, and the next applicable interaction demonstrates the corresponding reversal between attraction and repulsion. Both player and object poles remain visually identifiable without relying on text alone. [M3, D3]
- **Reactive puzzle elements:** Placing the intended magnetic object on a pressure plate or switch visibly changes its linked gate from blocking to open, with corresponding collision and animation changes. [M4]
- **Content depth:** At least three visually and spatially distinct levels are playable. Collectively they exercise push, pull, polarity change, gates or controls, hazards, and sequencing; at least one requires an early setup move to enable a later result. [D1, D2]
- **HUD and recovery:** Gameplay always shows level identity, current move count, and objective. Undo visibly restores the complete prior state, Reset restores the initial state, and neither requires an executable restart. [V2, V3]
- **Outcomes:** Moving the energy core onto the exit produces a styled completion screen with valid onward navigation. Triggering a defined hazard failure produces a styled failure screen with Retry and title navigation, and Retry restores a playable initial state. [V3]
- **Art direction:** Gameplay assets, level variants, UI, title, and result screens form one authored laboratory visual language and are not predominantly default controls, flat fills, labels, or programmatic primitives. [A1]
- **Interaction feedback:** At least magnetic movement, polarity flipping, gate transitions, success, and failure visibly animate or display themed effects that clearly communicate what changed. [A2]
