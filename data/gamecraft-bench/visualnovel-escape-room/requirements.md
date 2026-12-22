# Overview

Escape Room is a complete, shippable narrative escape-room visual novel made in Godot 4. The player wakes without memories and explores first-person illustrated rooms, finds and uses objects, solves increasingly difficult puzzle chains, and makes deductions that alter the route through the rooms and the ending. The experience must combine the satisfaction of ordered puzzle solving with atmospheric suspense and the gradual discovery of why the player is confined.

The game must run as a self-contained project at `/workspace/game/`. Normal startup begins at a styled title screen, and the playable loop proceeds without requiring an application restart: title screen → room exploration → puzzle and narrative segments → subsequent room or branch → escape/result screen. [Trace: BUILD, M5, V1, V2]

## Game Purpose

The player's immediate goal is to escape each locked room by examining its environment and solving its puzzle chain. The larger goal is to reconstruct the truth behind the confinement. Completing every room and selecting the intended deduction choices produces the true ending; other valid choice combinations produce one or more incomplete endings that make clear that evidence or an interpretation was missed. [Trace: M4, M5, D4, D5]

The intended tone is atmospheric suspense rather than action: dim lighting, locked-door imagery, cryptic written clues, confinement, and implied time pressure. A visible escape timer records elapsed play time for the result screen; it does not need to impose a failure deadline unless the game explicitly communicates one. [Trace: V1, A1, D5]

# Functional Requirements

## 1. Startup and Game Flow

- The project shall launch successfully in Godot 4, including with `godot --headless --path /workspace/game --quit-after 5`, without fatal errors. [Trace: BUILD]
- Normal startup shall display a styled title screen containing the game title, a clear control to begin, and authored locked-room or locked-door imagery with dim, suspenseful lighting. It shall not open directly into gameplay or present default Godot controls as the finished interface. [Trace: V1, A1]
- Starting a game shall reset elapsed time, inventory, solved-puzzle state, examined-hotspot state, and narrative-choice state, then enter the first room. [Trace: M5, V2]
- The complete playthrough shall connect title, room entry, exploration, puzzle interfaces, narrative choices, room transitions, and a result screen without restarting the application. [Trace: M5, V2]
- A room exit shall remain unavailable until that room's required puzzle sequence is complete. Activating the unlocked exit shall advance to the route's next room or, after the final required room, resolve an ending. [Trace: M3, M5]
- The game shall provide an escape outcome for every supported branch. It may include an explicitly authored fail outcome, but ordinary wrong puzzle attempts shall not end or deadlock the run. [Trace: M5]

## 2. Room Exploration and Hotspots

- The game shall contain at least three playable rooms. They shall form a connected mystery, use distinct illustrated environments and object arrangements, and have distinct puzzle sets. Later required rooms shall demand more steps, more evidence, or more complex deductions than the first. [Trace: D1, A2]
- Each room shall present a first-person-style illustration with at least four clickable hotspots integrated into visible furniture, locks, paintings, drawers, notes, scattered objects, or hidden compartments. [Trace: M1, A2]
- Selecting an available hotspot shall always produce an observable response: an examination description, close-up, clue, puzzle interface, item discovery, locked/blocked explanation, or revealed compartment. Decorative areas need not respond, but required interactive elements shall be distinguishable through cursor/highlight treatment or a consistent discoverable hover/focus cue. [Trace: M1, V2, V3]
- Hotspot state shall persist during the run. A collected item shall not be collectible twice, an opened compartment shall remain open, and a solved device shall not revert to an unsolved state. [Trace: M1, M3]
- Progression shall reveal or enable later hotspots and puzzle interfaces when their prerequisites are satisfied. Before that point, interaction shall explain what is missing without exposing a later solution. [Trace: M3]
- Room navigation and close-up interfaces shall provide a clear way to return to the main room view; the player shall not become trapped in an overlay. [Trace: V2, V3]

## 3. Inventory and Item Use

- A themed inventory bar shall remain visible or be reachable with one clearly labeled action throughout room exploration and puzzle views. It shall show every currently held item using a distinct authored sprite and a readable name on selection or hover. [Trace: M1, V2, A3, A4]
- The complete game shall include at least five non-interchangeable inventory items. Every required item shall have a specific acquisition hotspot and a specific use in a puzzle, combination, or mechanism; generic items that solve unrelated locks are not permitted. [Trace: D3]
- The interaction model shall support both selecting an item and applying it to a hotspot and combining one inventory item with another. At least one required puzzle shall use an item on a room hotspot, and at least one required puzzle shall combine two inventory items or combine the information represented by two inventory objects. [Trace: M2, D2]
- A valid item use shall visibly change puzzle or room state, consume or mark the item as used when it has no further purpose, and advance the relevant puzzle sequence. An invalid use shall leave state unchanged and display a brief visual/text failure cue explaining that the objects do not work together. [Trace: M2, V4]
- Item selection shall be visually apparent. The player shall be able to cancel or replace a selection without losing the item. [Trace: V2, V3]

## 4. Puzzle Structure and Variety

- Every room shall contain a sequence of at least three required puzzles. They shall be gated in a defined order: completing puzzle 1 reveals or enables puzzle 2, completing puzzle 2 reveals or enables puzzle 3, and completing the final puzzle unlocks the room exit or its concluding narrative beat. [Trace: M3]
- Across the game, at least three mechanically different puzzle types shall be implemented. The set shall include item use/combination plus at least two of: numeric or symbolic code entry, pattern matching/sequencing, hidden-object discovery, or logic deduction. Merely changing the answer to the same input screen does not count as a different mechanic. [Trace: D2]
- Puzzle clues shall be obtainable within the current run through hotspot examination, inventory objects, or narrative evidence. Required solutions shall not rely on outside knowledge or random guessing. [Trace: M1, M3]
- Puzzle interfaces shall use room-appropriate authored artwork and physical-object styling, such as an illustrated lock face, cipher sheet, mechanical panel, or evidence board. They shall not be represented solely by default widgets, plain geometric placeholders, or text labels. [Trace: M2, M3, A3, A4]
- Correct solutions shall lock in, play a visible unlock/reveal animation or effect, and expose the next step. Incorrect entries shall produce a visible failure cue and permit another attempt without resetting unrelated progress. [Trace: V4]
- Later-room puzzles shall be observably harder through additional clue dependencies, longer patterns/codes, or multi-step logic; difficulty shall not be increased solely by making targets smaller or text less readable. [Trace: D1]

## 5. Narrative, Choices, and Branching

- Narrative moments shall occur between puzzle segments rather than only before or after all gameplay. They shall reveal evidence about the confinement, character motives, or competing versions of events. [Trace: M4]
- At least two narrative choice points shall present two or more clearly selectable responses or deductions. Once selected, each choice shall be recorded in run state and followed by a visible consequence preview or atmospheric transition. [Trace: M4, V4]
- At least one tracked choice shall alter which room is entered next or the order in which rooms are encountered, creating at least two distinct playable paths. A choice must affect game state or content; alternate wording followed by an identical linear route is insufficient. [Trace: M4, D4]
- Branch-specific content shall use meaningfully different illustrated room imagery, evidence, puzzle order, or puzzle content rather than only a color swap or route label. All routes shall remain completable. [Trace: D1, D4]
- The game shall define an explicit true-ending condition that requires completing all required rooms and selecting the specific deductions supported by the complete evidence. Any run that escapes without satisfying that condition shall resolve to an incomplete ending. [Trace: D4, M5]
- At least two endings shall exist: one true ending and at least one incomplete ending. Their narrative text and ending imagery shall differ and explain the consequence of the player's accumulated deductions. [Trace: M5, D5]

## 6. Results and Replay

- On ending resolution, the game shall display a styled result screen showing: total elapsed escape time, puzzles solved as a numeric count (and total where applicable), the named ending reached, and a hint about evidence, choices, rooms, or paths not taken. [Trace: D5]
- Result wording and authored imagery shall vary by ending. The true ending shall acknowledge complete resolution of the mystery; an incomplete ending shall communicate that the player escaped but missed part of the truth and provide a non-spoiling replay hint. [Trace: D5]
- The result screen shall provide a clear way to return to the title screen and begin a fresh run. A new run shall not inherit inventory, puzzle solutions, timer value, or narrative choices from the previous run. [Trace: M5, V2]

## 7. Visual Presentation and Feedback

- All gameplay shall be composed for a 1280×720 viewport. At that resolution, room hotspots, inventory, puzzle controls, narrative text and choices, and result statistics shall fit without overlap, clipping, or unreadably small text. [Trace: V3]
- Room backgrounds shall be real illustrated environments with visible furniture, props, surface detail, and atmospheric lighting. Each room shall have a distinct visual identity; flat-color backgrounds, untextured geometry, and room identity conveyed only by a text label are insufficient. [Trace: D1, A1, A2]
- Hotspot objects, inventory sprites, close-ups, puzzle faces, ending images, and effects shall use authored illustrated or pixel-art assets. Programmatic shapes, solid fills, generic icons, and default Godot controls may support layout but shall not be the primary finished visual representation. [Trace: M1, M2, M3, M4, M5, D1, D2, D3, D4, D5, V1, V2, V3, V4, A1, A2, A3, A4]
- The art direction shall remain coherent across rooms, items, puzzles, UI, and effects: dim moody tones, restrained highlights, tactile aged or mechanical details, and suspense-oriented typography/chrome. Distinct room themes shall still appear to belong to the same game. [Trace: A1]
- Inventory frames, puzzle overlays, dialogue panels, choice buttons, and result panels shall use custom suspense-themed borders, textures, typography, and interaction states. Default Godot visual styling shall not appear in the shipped presentation. [Trace: A4]
- Important actions shall provide immediate visible feedback: item discovery uses a pickup/discovery effect and inventory update; correct puzzle completion uses an unlock/reveal effect; wrong attempts use a failure flash, shake, sound-linked visual, or equivalent cue; narrative choices use a consequence preview or transition; and room changes use an atmospheric transition. [Trace: V4, A4]
- Text and interaction highlights shall maintain sufficient contrast against dim backgrounds. Hotspot highlighting shall identify interactive objects without permanently obscuring the room artwork. [Trace: V3]

## 8. State and Boundary Conditions

- The run state shall track at minimum: current room and route, examined/revealed hotspots, held/used items, solved puzzles, puzzle count, narrative choices, eligible ending, and elapsed time. [Trace: M3, M4, D5]
- Interactions attempted before their prerequisites, duplicate clicks during feedback animations, invalid item combinations, and incorrect puzzle answers shall not skip gates, duplicate rewards, corrupt the inventory, or deadlock progression. [Trace: M1, M2, M3]
- Only one modal puzzle, item close-up, dialogue choice, or result overlay shall accept input at a time. Background hotspots shall not activate through an open modal interface. [Trace: V3]
- Required clues and items shall remain available until obtained or used; no supported choice shall make its route unwinnable. [Trace: M3, D4]

# Acceptance Criteria

The game is accepted when all of the following observable checks pass:

1. **Build and startup:** Running `godot --headless --path /workspace/game --quit-after 5` exits successfully with no fatal error. A normal launch opens on a styled, illustrated suspense title screen at 1280×720. [Trace: BUILD, V1]
2. **Complete loop:** A tester can start from the title, enter the first room, explore, solve puzzles, make choices, traverse the selected route, reach an escape ending, view results, return to title, and start a clean run without restarting the application. [Trace: M5, V2]
3. **Room quantity and identity:** At least three playable rooms can be encountered across the game's routes. Each has a different authored illustrated background, at least four functioning hotspots, a distinct puzzle set, and a required three-puzzle ordered chain. Later rooms have demonstrably more complex clue dependencies or puzzle steps. [Trace: M1, M3, D1, A2]
4. **Hotspot behavior:** In every room, clicking each hotspot produces a clue, close-up, state explanation, puzzle, reveal, or item. Collectible hotspots update the inventory once, revealed compartments remain revealed, and required interactions are visually discoverable. [Trace: M1, V2, V3]
5. **Inventory behavior:** At least five visually distinct authored items can be collected across a complete content traversal. Each has a unique intended purpose. The tester can complete one item-on-hotspot puzzle and one two-item/information combination; correct uses advance progress and incorrect uses visibly fail without consuming the item. [Trace: M2, D3, V4, A3]
6. **Puzzle variety and gating:** Across the rooms, the tester encounters at least three distinct mechanics, including item interaction and two other mechanics such as code entry, pattern matching, hidden-object discovery, or logic deduction. In each room, later puzzles and the exit remain gated until their prerequisites are solved. [Trace: M3, D2]
7. **Branching:** At least two choice points are presented between puzzle segments and stored. Replaying with a different significant choice changes the next room, room order, or branch-specific playable content; both paths can reach an ending. [Trace: M4, D4]
8. **Ending logic:** One documented combination of completing all required rooms and making the intended deductions yields the true ending. At least one other valid choice combination yields an incomplete ending. The endings use different text and imagery. [Trace: M5, D4, D5]
9. **Results:** Every ending result screen visibly reports elapsed escape time, numeric puzzles solved, the named ending, and a path-not-taken hint. Incomplete results signal missing truth; the true result signals full resolution. [Trace: D5]
10. **Feedback and recovery:** Item pickups, correct solutions, incorrect attempts, narrative selections, and room transitions each give visible feedback. Incorrect answers and invalid item uses can be retried and never erase unrelated progress or make the run unwinnable. [Trace: V4]
11. **Readability:** At 1280×720, no hotspot prompt, inventory entry, puzzle control, dialogue choice, or result field overlaps or clips. Selection, hover/focus, correct, incorrect, locked, and solved states are visually distinguishable. [Trace: V3]
12. **Presentation quality:** Rooms, physical items, puzzle interfaces, UI chrome, effects, and ending screens use coherent authored art in a dim atmospheric-suspense style. Finished screens do not rely primarily on flat fills, raw shapes, generic icons, or default Godot widgets. [Trace: A1, A2, A3, A4]
