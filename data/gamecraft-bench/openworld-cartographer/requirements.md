# Overview

Open-World Cartographer is a polished, playable Godot 4 micro-game about exploring an unmapped wilderness and turning discoveries into increasingly valuable maps. The game must provide one connected, persistent loop: start from the title screen, depart from town, explore and permanently reveal terrain, annotate landmarks, survive hazards while managing supplies, return to town, sell the resulting map, buy equipment, and begin a better-equipped expedition without restarting the game.

The map is the primary interface and record of progress. Exploration must directly determine what the map displays and how much it is worth; map completion, annotation, supplies, health, credits, and purchased upgrades must be functional game state rather than decorative presentation.

## Game Purpose

The player takes the role of a wilderness cartographer. The intended experience combines discovery, mastery, and risk management:

- Moving through unknown territory uncovers a varied world and draws it onto the map.
- Recognizing and annotating landmarks improves the map's sale value at the cost of ink.
- Wildlife, cliffs, quicksand, difficult terrain, and dwindling food create pressure to retreat safely.
- Selling explored and annotated map sections funds equipment that enables faster travel, better route planning, cave exploration, and longer expeditions.

# Functional Requirements

## Game Flow and Persistent State

- **FR-01 — Title screen:** On launch, the game shall show a parchment-styled title screen containing the game name, hand-drawn lettering, an ink bottle and quill motif, and an interactive Play button. Activating Play shall visibly transition to the town/start-of-expedition state.
- **FR-02 — Connected loop:** The player shall be able to progress through title, town, wilderness exploration, danger encounters, live map drawing, return to town, map sale, equipment purchase, and a subsequent expedition through connected game states without restarting the application.
- **FR-03 — Persistence:** Health, carried supplies, revealed terrain, annotations, current unsold map value, credits, and purchased upgrades shall remain consistent when transitioning between the wilderness, map views, and town. Selling may clear or archive the sold expedition's map progress for the next expedition, but shall not remove earned credits or purchased upgrades.
- **FR-04 — Expedition start and return:** Town shall provide an observable way to depart into the wilderness and an observable way to sell after returning. The player must be able to choose to retreat to town before supplies or health are exhausted.

## Wilderness Exploration and Fog of War

- **FR-05 — Free movement:** During an expedition, the player shall directly control a recognizable cartographer character and move freely through traversable wilderness areas rather than selecting destinations only from a menu or separate map panel.
- **FR-06 — Varied world:** The wilderness shall use procedural variation in its terrain arrangement or terrain details and shall include recognizable forest, mountain, river, cave, and ruin areas.
- **FR-07 — Persistent reveal:** Unexplored wilderness shall be hidden by fog of war. As the character moves, a local area around the character shall reveal smoothly and remain revealed for the rest of the current map/expedition. The world must not be fully visible at expedition start, and reveal must occur in the traversed world rather than only in a detached UI simulation.
- **FR-08 — Terrain mechanics:** At least four terrain types shall have distinct visual treatment and distinct traversal behavior. Forest shall impede or alter travel relative to open ground; mountains/cliffs shall restrict routes and include rope-gated crossings; rivers shall form recognizable traversal barriers or constrained crossings; caves shall require a lantern for effective exploration; and ruins shall function as discoverable landmark terrain. These differences shall be represented by world art or geometry, not merely text labels or recolored identical tiles.

## Map Drawing and Landmarks

- **FR-09 — Live minimap:** Exploration shall update a continuously visible minimap in real time. It shall clearly distinguish unknown space from explored space and record discovered terrain using visually distinct cartographic symbols, textures, contours, or ink patterns.
- **FR-10 — Full-screen map:** The player shall be able to open and close a full-screen map during the expedition. It shall show the same accumulated exploration state and differentiated terrain details as the minimap at a larger scale; opening or closing it shall not reset or fabricate exploration.
- **FR-11 — Recognizable landmarks:** The wilderness shall contain interactable landmarks including ruins, unique trees, and cave entrances. Each shall have recognizable world art and a corresponding recognizable map mark, rather than existing only as a text label.
- **FR-12 — Annotation interaction:** When the player is within interaction range of an unannotated discovered landmark and has ink, the player shall be able to perform an annotation action. Successful annotation shall consume ink, produce visible sketching/inking feedback, persist a distinct annotation on both map views, mark that landmark as annotated, and increase the unsold map's value. Repeating the action on the same landmark shall not repeatedly consume ink or award value.
- **FR-13 — Annotation boundary:** If the landmark is out of range, undiscovered, already annotated, or the player has no ink, annotation shall not award value. The interface shall provide immediate feedback explaining the applicable condition.

## Supplies, Health, and Dangers

- **FR-14 — Visible status:** The gameplay HUD shall continuously display current health and numerical counts for food, ink, and rope. Changes shall update visibly and smoothly enough for the player to perceive what changed.
- **FR-15 — Food:** Food shall deplete over elapsed expedition time. Reaching zero food shall impose a real survival consequence, such as ongoing health loss, that makes continued exploration unsustainable and forces retreat; it shall not be a decorative zero value.
- **FR-16 — Ink:** Ink shall decrease only when an annotation is successfully made. At zero ink, further landmarks may be discovered but cannot be annotated until ink is replenished.
- **FR-17 — Rope:** Designated cliff crossings shall be impassable without rope. Crossing successfully with rope shall consume rope and visibly move the player across or open that route. At zero rope, such crossings shall remain blocked and provide feedback.
- **FR-18 — Health and healing:** Wildlife attacks, hazardous falls/cliff contact, and quicksand exposure shall visibly damage or otherwise threaten the player; at least one danger must change the health value. Health shall be limited. It may be restored only by returning to camp/town or consuming a scarce healing supply made available by the game.
- **FR-19 — Active dangers:** Hostile wildlife shall actively threaten the character rather than remain a decorative icon. Cliffs shall block, constrain, or damage traversal. Quicksand shall visibly trap, slow, damage, or otherwise restrict the character while exposed. Danger hits and restrictions shall have immediate visual feedback.
- **FR-20 — Forced retreat:** Reaching a non-viable state, including health depletion or the game-defined consequence of exhausted food, shall end forward exploration and return the player to a safe camp/town or an equivalent retreat outcome. The outcome shall preserve the persistent economy and equipment state and communicate why the expedition ended.
- **FR-21 — Replenishment:** Town/camp shall provide a clear means to restore health and prepare the required food, ink, and rope for another expedition, subject to the game's capacity rules. Resource counts shall never be allowed below zero or above the current pack capacity.

## Selling Maps and Progression

- **FR-22 — Dynamic map value:** The unsold map shall have a computed value that increases with the amount of terrain explored and receives additional value from successful landmark annotations. Two maps with different explored areas or annotation totals shall not always yield the same sale price.
- **FR-23 — Sale:** After returning to town, the player shall be able to inspect the current map value and actively sell the completed map/map sections. A successful sale shall visibly transfer the computed value into credits, provide sale feedback, and prevent the same explored area and annotations from being sold repeatedly.
- **FR-24 — Upgrade shop:** Town shall show available equipment, each item's price, purchase state, and gameplay effect. A purchase shall succeed only when the player has enough credits and does not already own the non-repeatable upgrade; it shall deduct the displayed price, visibly confirm the purchase, and persist into later expeditions. An invalid purchase shall not alter credits and shall explain why it failed.
- **FR-25 — Boots:** Purchasable better boots shall measurably increase the character's movement speed during wilderness play.
- **FR-26 — Compass:** A purchasable compass shall visibly preview or identify the terrain type ahead of the player's current position before that terrain is entered, without globally removing fog of war.
- **FR-27 — Lantern:** A purchasable lantern shall enable effective cave exploration by illuminating/revealing cave space or permitting progress that is unavailable without it.
- **FR-28 — Sturdy pack:** A purchasable sturdy pack shall increase the maximum carrying capacity for supplies, and the increased capacity shall be visible when preparing or carrying supplies.
- **FR-29 — Deeper expeditions:** The benefits of purchased upgrades shall be observable during a subsequent expedition and shall support reaching or mapping areas that were slower, hidden, gated, or unsustainable before purchase.

## Presentation and Feedback

- **FR-30 — Cohesive art direction:** Title, character, town, wilderness terrain, landmarks, hazards, minimap, and full-screen map shall use a consistent cartography/naturalist-exploration art direction. Parchment, hand-drawn ink, terrain texture, contour work, and recognizable silhouettes shall carry information; most game objects shall not be generic colored primitives or label-only panels.
- **FR-31 — Visual legibility:** Terrain, the player, unique trees, ruins, cave entrances, hostile wildlife, cliffs, quicksand, town, and map annotations shall be visually recognizable without depending on labels. Explored terrain on the maps shall have parchment-and-ink detail rather than appearing as a plain uniform grid.
- **FR-32 — Responsive feedback:** Player movement, local fog clearing, ink filling newly mapped areas, annotation, timed food depletion, danger hits, map sale, credit changes, and upgrade activation shall animate or transition smoothly. State changes shall be visible during play and not only as static before/after screens.
- **FR-33 — Action communication:** Contextual prompts or equivalent visual cues shall identify available landmark annotation, cliff crossing, town sale, shop purchase, map open/close, departure, and return actions. Success, failure, resource spending, damage, and value gains shall each produce immediate, distinguishable feedback.
- **FR-34 — Shippable navigation:** Every required screen or overlay shall provide a functional way to enter, use, and leave it. Required gameplay actions shall remain accessible, HUD text and counts shall be readable, and no normal required interaction shall leave the game stuck in an unrecoverable UI state.

## Technical Constraint

- **FR-35 — Godot project:** The implementation shall be a Godot 4 project located at `/workspace/game/`. It shall launch with `godot --headless --path /workspace/game --quit-after 5`, exit successfully, and emit no fatal errors.

# Acceptance Criteria

- **AC-01 (BUILD; FR-35):** Running `godot --headless --path /workspace/game --quit-after 5` exits with code 0 and reports no fatal error.
- **AC-02 (M1; FR-05, FR-07, FR-09):** Start an expedition and observe that most terrain is unknown. Move through multiple areas; fog clears locally and smoothly around the character, stays cleared after leaving, and the minimap updates live to distinguish explored from unknown areas.
- **AC-03 (M2; FR-09–FR-13):** Explore at least two different terrain types and discover a landmark. Both map views record distinct terrain marks. Interact with the landmark to annotate it; ink decreases, an annotation is visibly drawn and retained, and map value increases. Attempting the same annotation again gives no second value award.
- **AC-04 (M3; FR-14–FR-21):** During one expedition, observe food decrease over time, spend ink on a note, consume rope at a cliff crossing, and lose health to a danger. Verify that zero ink blocks notes, no rope blocks a designated cliff crossing, and exhausted food or health has a non-decorative consequence that forces retreat.
- **AC-05 (D1; FR-06, FR-08):** Encounter at least four of forest, mountain/cliff, river, cave, and ruin terrain. Confirm they are recognizable through art and at least four differ mechanically through movement modification, route restriction, crossing/tool requirements, or visibility/access gating.
- **AC-06 (D2; FR-18–FR-20):** Encounter active hostile wildlife, a cliff hazard/crossing, and quicksand. Each visibly attacks, damages, blocks, traps, or slows the character as specified; health changes from a damaging danger, and healing is limited to camp/town or a scarce consumable.
- **AC-07 (D3; FR-22–FR-24):** Return to town after exploring and annotating. The displayed sale value reflects both explored area and annotations. Sell once and observe credits increase by that value; a duplicate sale is impossible. Purchase an affordable upgrade and observe the correct credit deduction and persistent owned state.
- **AC-08 (D4; FR-25–FR-29):** Purchase and test at least three equipment upgrades. Verify their declared effects in gameplay. Across the complete set, boots change speed, compass previews terrain ahead, lantern enables cave exploration, and the sturdy pack increases visible supply capacity.
- **AC-09 (V1; FR-02–FR-04, FR-22–FR-29):** In one connected session, depart town, reveal terrain, annotate a landmark, spend supplies, return, sell the dynamically valued map, and buy an upgrade. Exploration and annotation demonstrably contribute to the sold value.
- **AC-10 (V2; FR-01–FR-04, FR-20, FR-29):** From the title screen, enter town and complete exploration, danger, mapping, return, sale, and upgrade states, then depart again. Credits and upgrades persist, and the purchased effect is observable without restarting.
- **AC-11 (A1; FR-01):** The initial screen visibly combines parchment, hand-drawn game lettering, ink bottle/quill imagery, and a working Play button whose activation transitions into the game.
- **AC-12 (A2; FR-30):** Inspect the title, town, terrain, player, hazards, landmarks, and map UI. They consistently use the cartography/naturalist style and are not predominantly generic colored shapes or reused labeled panels.
- **AC-13 (A3; FR-09–FR-12, FR-30–FR-31):** Without relying on text labels, identify the player, multiple terrain types, landmarks, dangers, unknown map space, explored map space, and annotations. The map uses parchment and differentiated ink detail rather than a plain uniform grid.
- **AC-14 (A4; FR-07, FR-12, FR-14, FR-19, FR-23–FR-29, FR-32–FR-33):** Observe smooth, visible feedback for movement, fog reveal, map ink fill, annotation, food depletion, danger damage, selling/credit gain, and upgrade purchase or activation. None of these required changes exists only as an unexplained instantaneous toggle or static comparison panel.
- **AC-15 (Completeness and boundaries; FR-13, FR-17, FR-21, FR-24, FR-34):** Verify failure cases for annotation without ink, cliff crossing without rope, and purchase without sufficient credits; state remains valid and feedback explains each failure. Verify resource bounds and that every required screen or overlay can be exited through normal input.
