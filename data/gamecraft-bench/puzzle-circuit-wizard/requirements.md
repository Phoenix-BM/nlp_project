# Overview

Circuit Wizard is a polished 2D logic-circuit puzzle game built in Godot 4. The player solves a campaign of increasingly complex puzzles by placing electronic components on a constrained grid, wiring them between fixed input and output terminals, and testing the resulting circuit against a required truth table or signal sequence. The game uses a coherent electronics-workshop presentation built around illustrated or pixel-art circuit boards, component housings, pins, connectors, copper traces, and cables rather than default Godot controls or plain geometric placeholders.

## Game Purpose

The game shall let players learn and apply digital-logic concepts through physical circuit construction. Early puzzles introduce individual Boolean gates; subsequent chapters require compound expressions, parallel multi-bit circuits, arithmetic circuits, multiplexers, timing elements, and feedback-based memory circuits. Spatial restrictions and component limits shall make layout and wiring part of each solution. Testing a circuit shall provide a readable, animated cascade from inputs to outputs, and completing a puzzle shall reward both correctness and gate-count efficiency.

# Functional Requirements

## Application and Navigation

- The project shall be a Godot 4 game located at `/workspace/game/` when deployed and shall start without fatal errors using `godot --headless --path /workspace/game --quit-after 5`.
- The game shall open on a title screen rather than directly on a puzzle. The title screen shall establish the electronics-workshop theme with circuit imagery and provide a clearly labeled way to begin.
- The game shall provide styled title, chapter-select, puzzle-select, gameplay, and completion screens, with working navigation between them.
- Chapter and puzzle selection shall communicate which content is available and the player's campaign progress. Completing a puzzle shall unlock or otherwise permit progression to the next intended puzzle.
- Screen changes shall use smooth visible transitions rather than instantaneous unstyled swaps.

## Campaign and Puzzle Content

- The campaign shall contain at least 15 playable puzzles. It shall contain visually distinct content across themed sections covering basic gates, compound logic, arithmetic circuits, multiplexers, memory circuits, and challenge rounds.
- The arithmetic content shall include half-adder and full-adder puzzles. Later content shall include a multiplexer and a latch or other feedback-based memory puzzle.
- Puzzle complexity shall escalate from single-gate exercises, such as inverting one input with NOT or combining two inputs with AND, to multi-gate and multi-layer circuits.
- Later puzzles shall include multi-bit signals. Buses shall visibly group or carry multiple individual signal bits, and their solutions shall require parallel circuit construction rather than treating the bus as a single Boolean value.
- Later chapters shall introduce one or more additional component classes beyond the four core gates, including a signal splitter, delay element, NAND gate, or NOR gate. Every included component shall have defined connection behavior, a distinct visual identity, and correct logical or timing behavior.
- Timing-focused puzzles shall define the required ordered signal sequence and evaluate delay elements or other temporal behavior against that sequence.
- Every puzzle shall define: fixed input terminal locations; fixed output terminal locations; a finite grid workspace; available component types and quantities; required output values for every tested input combination or time step; and any puzzle-specific placement, crossing, bus, timing, or fixed-component rules.

## Puzzle Board and Readability

- The gameplay screen shall present input terminals on the left, output terminals on the right, an aligned grid workspace between them, a toolbox, a truth-table or sequence display, a Test/Run control, and a Clear control.
- At a 1280×720 viewport, empty grid cells, input terminals, output terminals, gates, input pins, output pins, wires, buses, and high/low signal states shall remain visually distinguishable without overlap that prevents interaction or reading.
- Each gate type shall be recognizable by both its conventional logic symbol and its illustrated component shape. A text label may supplement but shall not be the only distinction.
- Gates shall use detailed authored component imagery showing a housing, symbol, and clearly marked pins. Terminals shall look like connectors, wires shall look like cables or copper traces, and the board shall use a PCB texture or workshop surface.
- The shared visual language shall use PCB green, copper traces, and electronic-component styling consistently across gameplay objects and menus. Functional visuals shall use authored sprites, textures, or illustrations; raw default controls, plain rectangles with labels, and thin unstyled lines shall not be the finished presentation.

## Component Placement and Editing

- The toolbox shall expose the components available in the current puzzle and show the remaining quantity of each limited component.
- The player shall be able to drag AND, OR, NOT, and XOR gates from the toolbox and drop them onto valid grid positions when those gates are available in the puzzle.
- A placed component shall snap to a grid position and provide visible placement feedback. Placement shall be rejected if it is outside the workspace, overlaps an occupied or blocked position, or exceeds the component's available quantity.
- AND, OR, and XOR shall each expose two input pins and one output pin. NOT shall expose one input pin and one output pin. Additional components shall expose pins appropriate to their defined behavior.
- The player shall be able to reposition a player-placed component to another valid grid position and remove it, returning its quantity to the toolbox.
- A puzzle may contain pre-placed gates or components. Such components shall be visually distinguishable as fixed and shall not be movable or removable.
- The workspace shall be finite. Puzzle-specific blocked cells, fixed components, gate quantities, and wire-crossing restrictions shall enforce spatial planning rather than allowing unlimited placement.

## Wiring

- The player shall create a wire by starting at an output-capable pin or terminal and completing the connection at a compatible input-capable pin or output terminal.
- Each completed wire shall visibly terminate at both selected pins and form a signal path. Invalid connections, including input-to-input, output-to-output, or connections to an already occupied single-input pin, shall not be created and shall receive visible rejection feedback.
- A gate output may feed multiple destinations only where direct fan-out is explicitly supported; otherwise the player shall use a signal splitter. The chosen rule shall be communicated by the puzzle and applied consistently.
- The player shall be able to remove an existing wire and redraw it without clearing the whole board.
- Wire routes shall respect each puzzle's crossing rule. Where crossings are forbidden, a new route that intersects an unrelated wire shall be rejected or shall not become an electrical connection. Where crossings are permitted, an unjoined crossing shall be visibly distinct from a connected junction.
- Wire-drawing interaction shall provide a visible preview and completion animation. Finished routes shall have the styled appearance of copper traces or colored cables rather than thin default lines.

## Logic and Signal Evaluation

- Fixed input terminals shall supply the value specified by the active truth-table row or sequence step.
- Gates shall calculate output values as follows: AND is high only when both inputs are high; OR is high when either or both inputs are high; NOT outputs the inverse of its input; and XOR is high only when exactly one of its two inputs is high.
- Signals shall propagate only through valid connected paths. An unconnected required gate input or output terminal shall be treated as an incomplete/incorrect circuit and shall not falsely satisfy a puzzle.
- Evaluation shall support multi-layer gate chains and split signal paths. It shall also safely handle feedback circuits without hanging or recursing indefinitely; feedback puzzles shall use explicitly defined stable-state or stepped timing rules.
- Delay elements, when present, shall output their received signal after the puzzle-defined number of test steps. Signal sequences shall advance in a deterministic order so that repeated tests of an unchanged circuit produce the same result.
- Multi-bit buses shall preserve bit ordering from their labeled input bits to their labeled output bits. Each bit shall be evaluated individually against the required result.

## Testing, Truth Tables, and Feedback

- Activating Test/Run shall evaluate the current circuit for every required input combination in the puzzle's truth table, or every required step in a timing-sequence puzzle. The player shall not need to manually toggle through combinations for a solve to be recognized.
- During testing, signal activity shall visibly propagate in direction from input terminals, along wires, through gates, and toward output terminals. Propagation shall be animated in stages rather than changing every object instantaneously.
- High and low signals shall use clearly different colors and/or animated treatments. Active signals shall pulse or travel along their wire routes so direction and progress are observable.
- The truth-table display shall clearly list all required input combinations and expected outputs. For multi-bit puzzles, it shall show each relevant input and output bit; for timing puzzles, it shall show the ordered expected sequence.
- As testing proceeds, the display shall identify which truth-table rows or sequence steps pass and which fail.
- An output that matches its expected value shall light green. An output that does not match shall flash or light red and display the expected value alongside the actual value.
- Gate and wire signal visuals shall reset to a non-running state when the test animation finishes or when the circuit is edited, while retaining the latest result feedback where needed for diagnosis.
- Test/Run shall be repeatable after any edit and shall evaluate the current circuit rather than a cached prior layout.

## Solving, Resetting, and Progression

- A puzzle shall be solved only when every required output matches for every truth-table combination, or every step of the defined timing sequence. Matching only the currently displayed input state shall not complete the puzzle.
- A failed test shall leave the current construction editable and shall not advance campaign progress.
- A successful test shall trigger a visible celebration cascade through the completed circuit and then show the completion screen.
- The completion screen shall identify the solved puzzle, show the number of player-used gates, show an efficiency comparison or rating against a puzzle-defined target gate count, and provide a control to continue to the next puzzle.
- Efficiency shall be a bonus metric and shall not invalidate a logically correct solution unless a puzzle explicitly defines a hard component quantity limit that the player already had to obey while building.
- The Clear control shall remove all player-placed gates and wires, restore toolbox quantities, retain fixed terminals and pre-placed components, clear test results, and return the current puzzle to its initial state for another attempt.

## Animation and Interaction Polish

- Valid gate placement shall include a snap-to-grid animation or equivalent authored feedback; invalid placement shall provide a visibly different response.
- Wire creation shall animate or otherwise visibly acknowledge a completed connection.
- Test execution shall animate directional signal propagation and gate activation in circuit order.
- Success and failure shall have distinct audiovisual or animated treatments, including the success cascade and red incorrect-output feedback.
- Level completion and navigation transitions shall be smooth and consistent with the workshop theme.

# Acceptance Criteria

- **AC-M1 — Placement:** In a puzzle offering the four core gates, the player can drag AND, OR, NOT, and XOR from the toolbox to valid grid cells. Each placed gate has visible, usable pins, snaps with feedback, can be repositioned, and can be removed. Invalid or out-of-stock placement is rejected.
- **AC-M2 — Wiring and Boolean behavior:** The player can draw and remove wires between compatible pins. A connected test circuit produces the standard AND, OR, NOT, and XOR results for every input combination, including multi-gate chains; incompatible connections are rejected.
- **AC-M3 — Test feedback:** Pressing Test/Run visibly animates signals from inputs through wires and gates to outputs. High and low states are distinct. Matching outputs turn green; mismatches turn red and show expected and actual values.
- **AC-M4 — Full validation:** A puzzle completes only after all truth-table rows or required sequence steps pass. A failed row prevents completion. Successful completion advances toward the next puzzle, while Clear restores the current board to its defined initial state.
- **AC-D1 — Campaign depth:** At least 15 selectable and playable puzzles exist across basic gates, compound logic, arithmetic, multiplexer, memory, and challenge content. The set includes half-adder, full-adder, multiplexer, and feedback/latch challenges, with an observable rise from single-gate to multi-layer solutions.
- **AC-D2 — Component depth:** AND, OR, NOT, and XOR are functionally and visually distinct. At least one later-game splitter, delay, NAND, or NOR component is also present with defined behavior and distinct authored art.
- **AC-D3 — Spatial constraints:** Puzzles use finite workspaces and limited component inventories. The campaign demonstrates wire-crossing restrictions and at least one immovable pre-placed component. Completion records gate-count efficiency.
- **AC-D4 — Multi-bit content:** At least one later puzzle uses a multi-bit bus, requires parallel bit-level circuitry, and displays every required bit combination and result clearly in its validation display.
- **AC-V1 — Readability:** At 1280×720, terminals, grid cells, gates, pins, wires, buses, and signal states are readily distinguishable. Gate identity is conveyed by symbol and component silhouette, not text alone.
- **AC-V2 — Animated state:** A test visibly progresses in circuit direction, high and low use distinct treatments, and the truth-table or sequence display marks each tested case as pass or fail.
- **AC-V3 — Complete flow:** A player can navigate title screen → chapter select → puzzle select → gameplay → completion without dead ends. Completion presents efficiency and a working next-puzzle action.
- **AC-A1 — Art direction:** Menus, boards, and components consistently present an electronics-workshop/PCB theme using authored imagery; the shipped view is not composed primarily of default Godot widgets, flat color blocks, or untextured geometry.
- **AC-A2 — Asset detail:** Gates visibly include component housings, conventional symbols, and pins; wires resemble traces or cables; terminals resemble connectors; and the play surface includes a PCB or workbench texture. Content variants have genuine asset differences rather than only labels or color swaps.
- **AC-A3 — Polish:** Gate placement, wire completion, test propagation, success, failure, and screen transitions each include visible authored animation. State changes are not all instantaneous snaps.
- **AC-BUILD — Launch:** From the deployed `/workspace/game/` directory, `godot --headless --path /workspace/game --quit-after 5` exits with status 0 and reports no fatal error.
