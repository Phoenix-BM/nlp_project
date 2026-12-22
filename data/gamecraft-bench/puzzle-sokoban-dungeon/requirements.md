# Overview

Sokoban Dungeon shall be a complete 2D, turn-based, grid-based puzzle-roguelike built in Godot 4. Each floor presents a procedurally selected or generated dungeon room in which the player pushes crates, activates pressure plates, unlocks doors, avoids enemies, collects one-use items, and reaches an exit staircase. The defining rule is that each committed player movement or push advances the enemy turn once, so spatial puzzle decisions also determine enemy positions.

The game shall be presented as a polished vertical slice rather than a prototype. It shall use a coherent dark-dungeon visual style, authored sprites or illustrated assets, readable animation and feedback, complete navigation screens, multiple floors, and increasing mechanical complexity.

## Game Purpose

The player's goal is to descend as deeply as possible by solving each room and reaching its exit staircase without being killed by an enemy. Success requires planning crate pushes, door and key usage, consumable abilities, and enemy movement together. Early floors shall teach standard crate pushing and pressure plates; subsequent floors shall introduce enemies, additional crate types, keys, chests, and combined challenges with progressively tighter layouts and larger or more varied enemy groups.

# Functional Requirements

## Application and Navigation

- The deliverable shall be a Godot 4 project that launches successfully from `/workspace/game/` using `godot --headless --path /workspace/game --quit-after 5` without a fatal error. [BUILD]
- Launching the game shall display a title screen before gameplay. It shall establish the dungeon theme, display the game title, provide a clearly styled control to begin a run, and show the deepest floor reached. [V3, A1]
- Starting a run shall initialize the player on floor 1 with the configured starting health or lives, an empty consumable inventory, a turn counter of zero, and a generated playable room.
- The game shall include a styled floor-transition screen between completed floors. It shall identify the newly reached floor and then continue into its room. [V3]
- When the player dies, the game shall show a styled death screen containing run statistics, including at least the floor reached and turns taken. The screen shall offer a retry action that begins a playable attempt rather than leaving the player at a dead board. [M4, V3]

## Grid, Turns, and Player Movement

- All gameplay entities shall occupy discrete grid cells. The four arrow keys shall attempt to move the player exactly one orthogonal cell; diagonal player movement is not allowed. [M1]
- The world shall remain stationary while awaiting input. Enemies and other turn-driven systems shall not advance according to elapsed real time. [M1, M2]
- A legal movement into an empty traversable cell shall move the player and commit one turn. Attempting to enter an impassable wall, closed door, or otherwise blocked cell without successfully moving or pushing shall leave the board unchanged and shall not advance the turn.
- If the player moves toward a standard movable crate and the cell beyond it is traversable and unoccupied, the crate shall move in that direction according to its crate-type rule and the player shall enter the crate's former cell. This push commits one turn. [M1]
- A crate shall not enter a wall, closed door, enemy, or another crate. Crates shall not chain-push other crates. [M1]
- Each committed player move or push shall increment the visible turn counter once and trigger one simultaneous enemy movement phase. Enemy moves shall be resolved from the same pre-enemy-phase board state so their behavior does not depend on enemy iteration order. [M2, V2]
- Input shall be locked while movement or turn animations are resolving to prevent multiple commands from being applied to one turn.

## Enemy Rules

- The game shall contain at least three mechanically and visually distinct enemy types: a basic chaser, a patrol guard, and one special type selected from a teleporter, diagonal mover, or mimic. Different types shall use distinct authored sprites and recognizable silhouettes, not merely labels or color swaps. [D1, V1, A2]
- On every enemy phase, the basic chaser shall attempt one orthogonal step that reduces its traversable-path distance to the player's current cell. [M2, D1]
- A patrol guard shall follow a fixed, visible or inferable sequence of grid cells, advancing by one patrol step per enemy phase and reversing or looping at the end of its route. [M2, D1]
- The selected special enemy shall have a documented, consistent movement rule: a diagonal mover may move one diagonal cell toward the player; a mimic repeats the player's movement direction when its destination is legal; or a teleporter relocates according to a visibly telegraphed destination/rule. [D1]
- Enemies shall treat walls, closed doors, crates, and other enemies as blocked cells. If an enemy's intended destination is blocked, that enemy remains in place for the phase.
- Enemy contact shall be harmful: if an enemy enters the player's cell, or the player legally enters an enemy's cell where allowed, the player shall lose health or die. If health is used, reaching zero health shall cause death. [M2]
- Before the player commits a turn, the game shall show enemy movement intent or an equivalent threat indicator that identifies cells threatened on the next enemy phase. Intent feedback shall update whenever the board state changes. [V2, A3]
- Enemy movement shall be telegraphed and animated as a slide or equivalent authored motion between cells, while still resolving as a single discrete turn. [A3]

## Crates, Pressure Plates, and Doors

- Each room using a plate puzzle shall contain at least one crate, a corresponding pressure plate, and a door that gates access to required progression. [M3]
- A pressure plate shall visibly change state while occupied by a crate. A corresponding pressure-controlled door shall open when all plates assigned to it are occupied and close when that condition ceases, except that it shall not close onto an occupying entity. [M3]
- The game shall support standard, heavy, ice, and explosive crates across the campaign, with at least two types appearing in reachable gameplay. Every type shall have a distinct authored sprite with structural details that communicate its behavior rather than relying only on a color change. [D2, A2]
- A standard crate shall move one cell per successful push.
- A heavy crate shall require two consecutive successful push attempts in the same direction: the first primes it and gives clear visual feedback without changing its cell; the second moves it one cell. Moving away, pushing from another direction, undoing, or changing floors shall clear the primed state. Each successful attempt consumes a turn. [D2]
- An ice crate shall slide in the pushed direction until the next cell would be blocked by a wall, closed door, enemy, or crate. The complete slide is one player turn, and every crossed plate shall update visually while the crate passes; only its final cell counts as occupied after resolution. [D2]
- An explosive crate shall follow standard one-cell push rules. When an enemy contacts it, it shall be consumed and destroy destructible walls in the eight adjacent cells; indestructible boundary walls, doors, and the exit shall remain intact. The blast shall have visible impact feedback. [D2, A3]
- Pushing any crate shall animate its movement and show or play a push-impact effect distinct from ordinary walking. [A3]
- Rooms containing keys shall use clearly color-coded key-and-door pairs. Moving onto a key shall collect it; attempting to pass through its matching locked door shall consume that key, permanently unlock/open the door for the current room, and allow progression. A key shall not unlock a differently colored door. [M3]

## Chests, Inventory, and One-Use Abilities

- Rooms shall contain treasure chests in reachable locations. Opening or collecting a chest shall award one of three consumable item types: Freeze, Pull, or Teleport, with clear pickup feedback. [D4, A1]
- Collected items shall be shown in the HUD as a themed inventory with distinct illustrated icons and remaining quantities. Using an item shall reduce its quantity by one; an item at quantity zero cannot be used. [D4, V2]
- Freeze shall prevent all enemies from moving during the next enemy phase that would otherwise occur, then expire. The associated player action still counts as a turn. [D4]
- Pull shall target a crate aligned orthogonally with the player with no blocking cell between them and an empty cell immediately adjacent to the player on that line. It shall move the targeted crate toward the player into that adjacent cell without moving the player. An invalid target shall not consume the item or a turn. A successful pull consumes the item and a turn. [D4]
- Teleport shall let the player select a visible empty traversable floor cell. A legal destination shall not contain a wall, closed door, crate, enemy, or other blocking object. Confirming a legal destination shall move the player there, consume the item, and consume one turn; cancellation or an invalid destination shall consume neither. [D4]
- The controls or on-screen prompts for selecting each ability, choosing targets where necessary, confirming, and canceling shall be visible and unambiguous during gameplay.

## Undo, Death, and Floor Progression

- The player shall be able to undo individual committed turns through a clearly indicated keyboard or on-screen control. Each activation shall restore the complete state immediately before the latest turn, including player, enemy and crate positions; heavy-crate priming; plates and doors; keys, chests, inventory and item effects; health; turn counter; and death state when invoked from a death prompt. [M4]
- Multiple consecutive undos shall be supported until the beginning of the current floor. Undo shall not cross a completed-floor boundary or regenerate a different layout. When no earlier state exists, invoking undo shall leave the game unchanged.
- Undo shall visibly animate or otherwise clearly show the board rewinding; it shall not appear as an unexplained instantaneous reset. [V3]
- Reaching the exit staircase shall complete the current floor only when the player can legally occupy its cell. Completion shall update the deepest-floor record, show the transition screen, increment the floor number, and generate the next room. [M4]
- Enemy-caused death shall halt normal gameplay input and offer both undo, when history is available, and retry. Retry shall reset the current floor to its initial generated state or start a new run, with the chosen behavior stated on the button. [M4]

## Procedural Campaign and Difficulty

- The room-generation system shall make at least ten distinct layouts reachable across successive floors. A distinct layout shall differ materially in room dimensions, wall topology, enemy composition, crate placement/type, or puzzle configuration; cosmetic recoloring alone does not count. [D3]
- Generated rooms shall vary room size, wall layout, enemy types and placements, crate types and placements, pressure-plate/door configurations, key/locked-door pairs, chest placement, and exit position. [D3]
- Every generated floor shall be bounded by walls, place the player and exit on valid traversable cells, and provide a valid route or puzzle solution from the initial state to the exit. Required keys, crates, plates, and items shall be reachable without relying on an impossible push or inaccessible cell.
- Progression shall become more complex over successive floors by increasing enemy count or variety, introducing additional crate types and items, and/or using tighter spatial constraints. Early floors shall introduce mechanics in isolation before later floors combine them.

## HUD, Readability, and Feedback

- During gameplay, a persistent themed HUD shall show the current floor number, current health or remaining lives, item inventory, and turn counter. It shall remain legible at a 1280x720 viewport without obscuring required board cells. [V2]
- At 1280x720, walls, floors, all crate types, pressure plates in active and inactive states, doors in locked/open/closed states, keys, each enemy type, chests/items, the player, and the exit staircase shall be distinguishable at a glance. [V1]
- Important state changes—including key collection, door unlocking, plate activation, item pickup/use, invalid actions, damage/death, and floor completion—shall provide immediate visual feedback; movement, pushing, item use, death, and floor transitions shall include polished animation. [A3]

## Art and Presentation

- The game shall use a consistent dark-dungeon art direction across gameplay and menus, including textured stone walls, patterned floor tiles, torch-lit corridors or equivalent atmospheric lighting, dungeon creatures, treasure chests, and an earthy color palette. [A1]
- The player, enemies, crates, walls, floors, doors, plates, keys, items, chests, and staircase shall use real authored pixel-art or illustrated assets with recognizable silhouettes and surface detail. Core gameplay and UI shall not be represented solely by programmatic rectangles, solid fills, raw geometric shapes, default Godot controls, plain labels, or text standing in for art. [M1-M4, D1-D4, V1-V3, A1, A2]
- Menus, HUD panels, buttons, counters, prompts, and overlays shall share the dungeon visual language and use styled frames, icons, typography, and interaction states. [V2, V3, A1]
- Player walking, crate pushing/sliding/exploding, enemy intent and movement, item use, undo, death, and floor changes shall use authored animation, effects, fades, or wipes; board entities shall not simply snap between every state. [A3]

# Acceptance Criteria

The implementation is accepted when all of the following can be observed in a playable build:

1. The Godot 4 project passes the specified headless launch command with exit code 0 and no fatal errors. [BUILD]
2. The game opens on a styled dungeon title screen, starts a run through an explicit control, and provides styled floor-transition and death/statistics screens; the deepest floor reached remains visible. [V3]
3. Arrow-key input moves the player one orthogonal grid tile per legal action. The game waits indefinitely without advancing enemies, and a legal move or push advances exactly one enemy phase. [M1, M2]
4. A standard crate can be pushed one tile onto a plate to visibly open a progression-gating door; crates stop at blockers and cannot push another crate. A matching colored key opens its locked door while a nonmatching key does not. [M1, M3]
5. At least three visually distinct enemy types are encountered: a chaser, a route-based patrol, and a special enemy. Each moves only on committed player turns according to its defined behavior, displays useful intent/threat feedback, and can damage or kill the player by contact. [M2, D1, V2]
6. Standard, heavy, ice, and explosive crates are supported and at least two are encountered. The heavy crate requires two consecutive same-direction pushes, the ice crate slides to its next blocker, and an explosive crate destroys adjacent destructible walls upon enemy contact. Their sprites are structurally distinct. [D2]
7. Chests award Freeze, Pull, and Teleport consumables over reachable rooms. The HUD reports their quantities; successful use consumes one item and performs the specified ability, while an invalid selection consumes nothing. [D4, V2]
8. The HUD continuously displays floor, health/lives, inventory, and turn count. Every gameplay object and enemy silhouette remains visually distinguishable at 1280x720. [V1, V2]
9. Undo restores all state for one complete turn and can be repeated to the start of the floor, with visible rewind feedback. Enemy death offers undo when available and retry. [M4, V3]
10. Entering the staircase completes the floor and produces a different generated room. Across continued play, at least ten materially distinct layouts are reachable, and later floors introduce denser or more combined challenges while remaining solvable. [M4, D3]
11. The presentation consistently uses authored dungeon sprites, textured tiles, atmospheric lighting, styled UI, distinct silhouettes, and animated movement/feedback. It does not rely on default controls, plain colored squares, or raw shapes as the finished visual treatment. [M1-M4, D1-D4, V1-V3, A1-A3]
