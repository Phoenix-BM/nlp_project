# Overview

Rule Rewrite is a polished 2D, grid-based word puzzle for Godot 4. The game world contains both physical objects and pushable word-blocks. Players solve each level by arranging word-blocks into sentences that immediately redefine the behavior of corresponding objects. The shipped game shall run at a 1280×720 presentation size, include a navigable campaign of at least 20 distinct levels, and present its mechanics with cohesive authored art, readable UI, animation, and completion feedback.

The game shall be implemented as a launchable Godot project at `/workspace/game/`. It shall start without fatal errors when run with `godot --headless --path /workspace/game --quit-after 5`.

## Game Purpose

The player's goal in each level is to create and exploit rules until an object with the `YOU` property contacts an object with the `WIN` property. Solving requires spatial planning because the words that define the rules occupy the same tile grid as the objects affected by those rules. A move can create or break a rule, change which objects the player controls, make terrain solid or passable, make objects pushable or lethal, or transform one object type into another.

The campaign shall teach these interactions progressively. Early levels introduce one sentence and direct rule formation; middle levels require breaking and rebuilding multiple simultaneous rules and reassigning properties; late levels require multi-step interactions involving conditional chains, `NOUN IS NOUN` transformations, or resolution of competing/cascading rule changes.

# Functional Requirements

## 1. Application Flow and Navigation

- **FR-1.1 Title screen:** On launch, the game shall show a styled title screen rather than entering a puzzle immediately. It shall display the title “Rule Rewrite,” stylized word-block imagery, and a clearly labeled way to begin.
- **FR-1.2 Level select:** Beginning the game shall lead to a styled level-select screen that groups levels by world or chapter. Each level entry shall show its progression state, including whether it has been completed.
- **FR-1.3 Level access:** The player shall be able to select an available level and revisit previously completed levels. Completing a level shall persist its completed status for the current installation and unlock or otherwise make the next campaign puzzle accessible.
- **FR-1.4 Gameplay navigation:** During gameplay, the player shall be able to undo, reset the current level, and return to level selection without restarting the application. These actions and their controls shall be visible in the gameplay interface.
- **FR-1.5 Completion flow:** Meeting the win condition shall stop normal puzzle input, show a styled completion screen or overlay with a celebration effect, and provide clear controls to advance to the next puzzle, replay the completed puzzle, or return to level selection.
- **FR-1.6 Screen transitions:** Transitions among title, level select, gameplay, and completion states shall be animated and shall not leave stale gameplay input active during the transition.

## 2. Grid, Entities, and Movement

- **FR-2.1 Tile occupancy:** Every physical object and word-block shall occupy exactly one grid tile. Movement shall occur only in the four cardinal directions and by exactly one tile per accepted move; diagonal and free-form movement shall not occur.
- **FR-2.2 Player input:** Pressing an arrow key shall attempt one move in that direction for every object whose noun currently has the `YOU` property.
- **FR-2.3 Word-block pushing:** All word-blocks shall be pushable. When a controlled object attempts to enter a tile containing a word-block, it shall push that block one tile in the same direction if the destination can accept it.
- **FR-2.4 Object pushing:** A physical object shall be pushable only while its noun has the active `PUSH` property. Pushable objects and word-blocks may form a contiguous chain; the move succeeds only if every member of the chain can move one tile in the requested direction.
- **FR-2.5 Blocked movement:** A push shall fail without moving any member of the chain if its destination is outside the playable grid, contains a non-pushable object with `STOP`, or otherwise cannot accept the pushed entity. Distinct word-blocks shall never finish a move on the same tile.
- **FR-2.6 Simultaneous control:** If multiple objects have `YOU`, all shall attempt the same directional move during one input turn. The engine shall resolve that turn deterministically, prevent invalid overlaps, and record the resulting world state as one move for undo purposes.
- **FR-2.7 Movement feedback:** Accepted movement and pushes shall use a short, smooth tile-to-tile slide animation. Rejected movement shall give a brief visible response while leaving the logical state unchanged.

## 3. Word-Blocks and Dynamic Rule Evaluation

- **FR-3.1 Word categories:** Word-blocks shall support nouns, verbs, and properties. At minimum the vocabulary shall include noun blocks corresponding to six physical object types; the verbs `IS` and `HAS`; and the properties `STOP`, `WIN`, `PUSH`, `DEFEAT`, and `YOU`.
- **FR-3.2 Sentence recognition:** After each completed move and when a level first loads, the game shall scan the grid horizontally left-to-right and vertically top-to-bottom for valid contiguous word sequences. At minimum, `NOUN IS PROPERTY` and `NOUN IS NOUN` shall be recognized. Valid `HAS` constructions used by campaign levels shall also be recognized and evaluated consistently.
- **FR-3.3 Live activation:** A valid aligned sentence shall activate immediately after the move that forms it. Moving any required word out of alignment shall deactivate it immediately. Rules shall not depend on a predetermined sentence location.
- **FR-3.4 Multiple rules:** All valid sentences on the grid shall be active simultaneously. A noun may receive multiple compatible properties from separate sentences, and each applicable property shall take effect.
- **FR-3.5 Rule recomputation:** Rule evaluation and all resulting transformations or property changes shall reach a stable result before the next player input is accepted. Cascading changes shall be deterministic and shall not hang, recurse forever, or apply inconsistently when rules compete or form paradoxical cycles.
- **FR-3.6 Active-rule feedback:** Every word-block participating in an active sentence shall be visibly distinguished from inactive blocks by a themed glow, highlight, animated treatment, or visual connection. This indication shall update whenever rules activate or deactivate.
- **FR-3.7 Rule activation feedback:** Forming or breaking a rule shall trigger brief visual feedback distinct from ordinary movement, without obscuring the grid or word text.

## 4. Rule Effects

- **FR-4.1 `STOP`:** While `NOUN IS STOP` is active, physical objects of that noun shall block entry by controlled and pushed objects unless another active rule transforms those objects before collision resolution.
- **FR-4.2 `PUSH`:** While `NOUN IS PUSH` is active, physical objects of that noun shall be movable through the same one-tile chain-pushing rules used for word-blocks. Removing the rule shall make those objects non-pushable unless another active rule still grants `PUSH`.
- **FR-4.3 `YOU`:** While `NOUN IS YOU` is active, every physical object of that noun shall respond to directional input. If a newly formed rule assigns `YOU` to a different noun and no active rule continues to assign it to the former noun, the former objects shall immediately become inert. Multiple active `NOUN IS YOU` rules shall control all matching objects simultaneously.
- **FR-4.4 `WIN`:** If, after movement and rule recomputation, any object with `YOU` occupies the same tile as or makes contact with an object whose noun has `WIN`, the level shall enter its completed state. `WIN` shall cease to apply as soon as the supporting rule is broken.
- **FR-4.5 `DEFEAT`:** If an object with `YOU` occupies the same tile as or makes contact with an object whose noun has `DEFEAT`, that controlled object shall be removed. Other surviving `YOU` objects shall remain controllable. If none remain, the level shall remain recoverable through undo or reset and shall clearly communicate the failed state.
- **FR-4.6 Transformation:** An active `NOUN_A IS NOUN_B` rule shall transform every physical `NOUN_A` object into `NOUN_B`, including its visual identity and its eligibility for rules that target `NOUN_B`. Transformation and any consequent rules shall be reflected within the same stable rule-resolution cycle.
- **FR-4.7 `HAS`:** Campaign levels that use `NOUN_A HAS NOUN_B` shall cause a removed or transformed `NOUN_A` object to leave a `NOUN_B` object on its former tile when that event permits an object to occupy the tile. The result shall participate in the same rule-resolution cycle and use the normal visual identity and behavior of `NOUN_B`.
- **FR-4.8 No active `YOU`:** A level with no active `NOUN IS YOU` rule shall accept undo, reset, and navigation controls but shall not move physical objects in response to directional input.

## 5. Undo, Reset, and State Integrity

- **FR-5.1 Unlimited move history:** The game shall store every accepted gameplay turn for the current level without imposing an application-defined undo limit. Undo shall restore the complete state immediately before the most recent accepted turn, including positions, object types, removed objects, active rules, controlled objects, and completion/failure status.
- **FR-5.2 Undo behavior:** Repeated use of undo shall step backward one accepted turn at a time until the initial level state is reached. Attempting undo at the initial state shall leave the state unchanged.
- **FR-5.3 Reset behavior:** Reset shall restore the exact authored initial state of the current level, including entity positions and types, rules, and completion/failure state, and shall clear that run's undo history.
- **FR-5.4 Availability:** Undo and reset shall be accessible directly during gameplay, including after all `YOU` objects have been removed, without relaunching the game.

## 6. Campaign Content

- **FR-6.1 Level count and grouping:** The campaign shall contain at least 20 playable, completable levels grouped into named or visually identifiable worlds/chapters.
- **FR-6.2 Distinct puzzles:** Each level shall have a distinct authored grid layout, word-block placement, and intended rule-based solution. Levels shall not qualify as distinct solely through cosmetic recoloring or renaming.
- **FR-6.3 Progression:** Early levels shall teach movement, `YOU`, `WIN`, and forming or breaking a single rule. Middle levels shall require multiple simultaneous rules, reassignment of `YOU`, and combinations of `STOP`, `PUSH`, and `DEFEAT`. Late levels shall require planning across cascading rule changes and use at least one of `HAS`, `NOUN IS NOUN` transformation, conditional chains, or paradox/cycle resolution.
- **FR-6.4 Noun set:** At least six noun types shall exist both as noun word-blocks and as physical objects. The set shall include or be functionally comparable to `WALL`, `FLAG`, `ROCK`, `SKULL`, `KEY`, and `WATER`. Each noun's physical object shall have a unique, recognizable authored sprite or illustration rather than relying only on a label or color change.
- **FR-6.5 Solvability:** Every campaign level shall have at least one reachable solution using the rules and word-blocks present in that level, and no required solution shall depend on timing-sensitive input or undefined rule ordering.

## 7. Visual and Audio-Visual Presentation

- **FR-7.1 Readable board:** At 1280×720, the entire active puzzle grid and gameplay controls shall fit on screen. Floor, walls, physical objects, and word-blocks shall remain visually distinct, and word text shall be legible during play.
- **FR-7.2 Word styling:** Noun, verb, and property blocks shall each use a distinct, consistent color and/or illustrated frame treatment. Every block shall retain readable high-contrast text, including while highlighted as part of an active rule.
- **FR-7.3 Authored assets:** Grid tiles shall use textured artwork; each physical noun object shall use recognizable authored sprite or illustrated artwork; and word-blocks shall use styled backgrounds and deliberate typography. Core gameplay and navigation shall not be presented solely with solid-color programmatic shapes, raw text labels, or default Godot controls.
- **FR-7.4 Art direction:** Backgrounds, grid tiles, objects, word-blocks, effects, and UI shall share a coherent minimalist-whimsical visual language, a deliberate palette, and clean composition.
- **FR-7.5 World identity:** Campaign worlds/chapters shall have meaningful visual distinctions through authored backgrounds, tile art, decorations, or object variants rather than color swaps or text labels alone, while preserving the established visual language and gameplay readability.
- **FR-7.6 Animation:** Blocks shall slide between tiles; active-rule formation shall animate or pulse; completion shall include a visible celebration; and screen changes shall animate. Logical state may resolve immediately, but input shall be gated as necessary so animation never causes ambiguous positions or duplicate turns.

# Acceptance Criteria

- **AC-1 — Build and launch:** Running `godot --headless --path /workspace/game --quit-after 5` exits successfully with code 0 and no fatal errors.
- **AC-2 — Navigation:** Launching the game displays a styled title screen. A tester can enter a grouped level-select screen, start an available level, see completion status, return from gameplay, and revisit a completed level.
- **AC-3 — Grid movement and pushing:** In a playable level, each arrow-key input moves all eligible `YOU` objects by at most one cardinal tile. An adjacent word-block moves exactly one tile when space is available, cannot overlap another word-block, and does not move when its push chain is blocked by the grid boundary or a blocking object.
- **AC-4 — Dynamic sentences:** Aligning noun, `IS`, and property word-blocks contiguously in either horizontal or vertical order activates the corresponding rule on the next resolved state. Moving any constituent out of alignment removes the effect. Multiple valid sentences operate at the same time.
- **AC-5 — Mandatory properties:** Playable campaign situations demonstrate that `STOP` blocks movement, `PUSH` permits object pushing, `WIN` completes a level on contact, `DEFEAT` removes contacted `YOU` objects, and `YOU` assigns control. All five properties produce directly observable behavior rather than cosmetic feedback alone.
- **AC-6 — Reassignable control:** Forming a new `NOUN IS YOU` sentence makes every object of that noun respond to input. Objects of the former noun stop responding if their `YOU` rule is no longer active. Two simultaneous `IS YOU` rules cause both matching groups to respond in the same turn.
- **AC-7 — Advanced rules:** At least one campaign level visibly demonstrates a `NOUN IS NOUN` transformation, and late-game content demonstrably uses cascading, conditional, `HAS`, or competing-rule behavior with stable deterministic results.
- **AC-8 — Undo and reset:** After several moves that push words, change rules, transform/remove objects, or alter control, repeated undo restores each preceding full state through the level's initial state. Reset restores the authored initial state and remains usable when no controllable object exists.
- **AC-9 — Campaign breadth:** Level select exposes at least 20 completable levels grouped into worlds/chapters. Inspection and play confirm different layouts, word placements, and solution logic, with an observable progression from single-rule tutorials to multi-rule and cascading-rule puzzles.
- **AC-10 — Noun breadth:** At least six noun words have corresponding physical object types, and each type is recognizable from unique authored imagery without depending only on its text label.
- **AC-11 — Rule readability:** Active sentence blocks are visibly highlighted or linked and immediately lose that treatment when the sentence breaks. At 1280×720, all word text, object identities, terrain, and controls are distinguishable without overlap or clipping.
- **AC-12 — Presentation quality:** Title, level select, gameplay, and completion views use a consistent minimalist-whimsical theme and authored assets. Movement slides smoothly, rule changes produce visual feedback, completion produces a celebration effect, and screen transitions are animated; none of the principal views rely on unstyled default controls or plain geometric placeholders.
- **AC-13 — Completion and recovery:** Contact between eligible `YOU` and `WIN` objects displays the completion state and offers next-level, replay, and level-select actions. Loss of the final `YOU` object provides visible feedback and leaves undo and reset functional.
