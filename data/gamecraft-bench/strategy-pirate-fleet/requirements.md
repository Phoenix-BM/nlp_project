# Overview

Pirate Fleet is a complete, polished naval tactics micro-game built in Godot 4. The player commands a fleet across a hex-grid sea where ship heading, wind direction, terrain, and broadside arcs determine movement and combat effectiveness. Battles combine positional ship combat with control of treasure islands, and conclude through victory points or total fleet destruction.

The game shall provide a complete playable flow from title screen through scenario selection, battle, outcome presentation, and return to either another scenario or the menu. It shall include at least three distinct scenarios, three functionally and visually distinct ship classes, a tactical computer-controlled opponent, changing wind, terrain hazards, boarding and capture, persistent battle casualties, and presentation suitable for a polished vertical slice rather than a prototype.

## Game Purpose

The game shall deliver short, replayable strategy battles in which the player:

- plans movement around a wind direction that periodically changes;
- rotates and positions ships to bring flank-mounted cannons to bear;
- chooses between destroying enemy vessels, capturing them through boarding, and contesting treasure islands;
- manages a mixed fleet of fast sloops, durable galleons, and boarding-focused frigates; and
- wins by reaching the scenario's victory-point target or eliminating the opposing fleet.

The intended tone is golden-age piracy, expressed through sun-bleached sails, timber ships, warm nautical colors, textured seas, illustrated islands, cannon smoke, weathered-map interfaces, and animated maritime ambience.

# Functional Requirements

## 1. Application Flow and Scenarios

- **FR-1.1 Title screen:** On launch, the game shall show a Pirate Fleet title screen with controls to begin play and leave the application. The screen shall use a weathered nautical-map presentation rather than default Godot styling.
- **FR-1.2 Scenario selection:** Beginning play shall open a scenario or campaign-mission selection screen. Each entry shall identify the scenario and provide enough information to distinguish its map, fleet composition, point target, or objective configuration before selection.
- **FR-1.3 Scenario count:** At least three scenarios shall be selectable and playable. Their hex-map layouts, initial player/enemy fleet compositions, and objective configurations shall differ; merely renaming the same setup does not constitute a distinct scenario.
- **FR-1.4 Battle setup:** Selecting a scenario shall initialize its map, terrain, treasure islands, victory-point target, current wind, player fleet on one side, and enemy fleet on the opposing side.
- **FR-1.5 Outcome transition:** A completed battle shall transition to a styled victory or defeat result screen.
- **FR-1.6 Result summary:** The result screen shall state the outcome and summarize, at minimum, ships sunk, ships captured, and treasure claimed during the battle.
- **FR-1.7 Continued play:** From the result screen, the player shall be able to proceed to a next scenario when one is available or return to the title/menu flow. The player shall never need to restart the application to play again.

## 2. Turn Structure and Ship Control

- **FR-2.1 Alternating sides:** Battle shall proceed in clearly identified player and enemy turns. The HUD shall always identify the active side and turn number.
- **FR-2.2 Player turn:** During the player turn, the player shall be able to select each eligible friendly ship, inspect it, spend its movement points on legal hex movement, rotate/establish its heading through movement as applicable, and use an available combat action when a legal target exists.
- **FR-2.3 Per-turn resources:** Every ship shall have a class-defined movement-point allowance that refreshes at the start of its side's turn. Movement shall deduct the displayed cost immediately and shall not be allowed if the ship lacks sufficient points.
- **FR-2.4 Action limits:** A ship shall not fire or board more than once per turn. A sunk ship cannot act. A captured ship becomes controllable by its new owner beginning with that owner's next turn.
- **FR-2.5 Turn completion:** The player shall have a clear control to end the player turn. The enemy AI shall then complete its turn, after which control returns to the player unless an end condition has occurred.
- **FR-2.6 Selection feedback:** Selecting a friendly ship shall show its reachable movement hexes and the broadside attack arcs produced by its current position and heading. Illegal destinations and targets shall not execute an action.

## 3. Hex Movement, Heading, Wind, and Terrain

- **FR-3.1 Hex grid:** All ship positions and movement shall use discrete adjacent cells on a visibly rendered hexagonal grid. Ships shall not occupy the same hex.
- **FR-3.2 Ship heading:** Every ship shall maintain a visible facing aligned to one of the six hex directions. Moving shall update heading to the direction of the ship's latest movement step so facing has a direct tactical consequence.
- **FR-3.3 Wind state:** The battle shall maintain one current wind direction aligned to a hex direction. A persistent compass-rose wind indicator shall depict it visually.
- **FR-3.4 Directional cost:** The movement-point cost of entering a neighboring hex shall depend on the movement direction relative to the current wind. Downwind movement shall cost less than crosswind movement, and crosswind movement shall cost less than upwind movement. The preview shall display or otherwise clearly communicate the resulting route cost before movement is committed.
- **FR-3.5 Wind shifts:** Wind shall change direction on a predictable periodic schedule of multiple turns. Every change shall update subsequent movement costs and be announced visibly before the next affected side acts.
- **FR-3.6 Movement animation:** When movement is committed, the ship shall animate along the selected connected hex path rather than teleporting directly to the destination.
- **FR-3.7 Terrain:** Each battle map shall include open sea, solid islands, shallows, and treasure islands. Solid islands shall block ship entry. Shallows shall have a different tactical rule from open sea, implemented consistently as either impassable terrain or a clearly communicated damaging hazard.
- **FR-3.8 Terrain readability:** Deep water, shallows, solid islands, and treasure-island objective hexes shall be visually distinguishable without relying only on text labels.

## 4. Ship Classes

- **FR-4.1 Required classes:** Both scenario content and game rules shall support sloops, galleons, and frigates.
- **FR-4.2 Stat differentiation:** The three classes shall have different movement allowances, maximum HP, and cannon firepower. Their values shall reinforce these roles: sloops are the fastest and most maneuverable, galleons have the highest durability and heaviest guns, and frigates specialize in boarding.
- **FR-4.3 Sloop role:** The sloop shall provide a scouting/flanking advantage through its superior movement and an explicitly presented scouting capability, such as extended tactical information or reach. This capability shall be observable during play and shall not make the sloop functionally identical to another class.
- **FR-4.4 Galleon role:** The galleon shall absorb more damage than the other classes and deal stronger broadside damage, balanced by lower mobility.
- **FR-4.5 Frigate role:** The frigate shall be the only required class able to initiate boarding against an adjacent enemy ship.
- **FR-4.6 Visual differentiation:** Each class shall use distinct authored illustrated or pixel-art vessel artwork with recognizable hull, sails, and cannons. Silhouette and size shall distinguish classes, while team treatment shall distinguish friendly, enemy, and captured ownership.

## 5. Broadside Combat, Damage, and Sinking

- **FR-5.1 Broadside-only targeting:** A ship may fire only at an enemy inside a displayed port or starboard flank arc and within that ship class's cannon range. It shall not fire through its bow or stern as though attacks were omnidirectional.
- **FR-5.2 Facing and range damage:** Cannon damage shall be calculated using the firing ship's base firepower plus explicit modifiers for target range and facing angle. More favorable range and angle shall produce greater damage than less favorable legal shots; the result shall not be based on range alone.
- **FR-5.3 Target preview:** Before confirming fire, the interface shall identify the target, indicate that it is in a legal broadside arc, and communicate the expected damage or the range/angle modifiers that determine it.
- **FR-5.4 Damage state:** Each ship shall have current and maximum HP. Confirmed hits shall reduce current HP and visibly update both the selected-ship display and the ship's battlefield condition/health display.
- **FR-5.5 Fire feedback:** Cannon fire shall visibly animate muzzle flash or cannon smoke, a projectile or shot traveling toward the target, and a hit/damage effect on impact.
- **FR-5.6 Sinking:** When HP reaches 0, the ship shall play a visible sinking effect in which the vessel goes down, then be removed from the board and permanently lost for the remainder of that scenario. It shall not respawn.

## 6. Boarding and Capture

- **FR-6.1 Boarding eligibility:** A friendly frigate may choose boarding instead of cannon fire when an enemy ship occupies an adjacent hex. Boarding shall consume that frigate's combat action for the turn.
- **FR-6.2 Capture chance:** Boarding shall resolve as an explicitly communicated chance to capture. The interface shall show the chance before confirmation and clearly announce success or failure afterward.
- **FR-6.3 Successful capture:** On success, the target shall remain on its current hex, change to the boarding side's ownership, retain an unambiguous post-capture HP state, and use clear visual ownership treatment. It shall join the captor's fleet and be selectable and usable on subsequent turns.
- **FR-6.4 Failed boarding:** On failure, ownership shall remain unchanged and both ships shall remain in valid battlefield states; any boarding damage or other consequence shall be shown immediately.
- **FR-6.5 AI boarding:** Enemy frigates shall be able to apply the same eligibility and resolution rules. Ownership-dependent HUD, scoring, selection, and fleet-elimination checks shall update after any capture.

## 7. Treasure Islands and Victory Points

- **FR-7.1 Objective placement:** Every battle shall place one or more treasure islands between or otherwise contestable by the opposing fleets.
- **FR-7.2 Capture initiation:** A side initiates capture by ending a ship's movement adjacent to a treasure island. The ship must remain adjacent, alive, and under the same ownership through one complete subsequent turn of that side to capture it.
- **FR-7.3 Interrupted capture:** If the capturing ship moves away, sinks, or changes ownership before the hold completes, that ship's capture progress shall reset. Capture progress and the remaining hold requirement shall be visible.
- **FR-7.4 Island control:** Once captured, an island shall show its controlling side through a flag, color accent, or equivalent themed marker. The opponent may capture it using the same adjacency-and-hold rule.
- **FR-7.5 Point awards:** A controlled treasure island shall award victory points to its controller according to a consistently stated scenario rule. Both current scores and the scenario target shall remain visible in the HUD, and score changes shall produce visible feedback.
- **FR-7.6 End conditions:** The scenario shall end immediately when either side reaches the point target or when either side has no ships remaining. Reaching the target or eliminating the enemy produces victory; losing all ships or allowing the enemy to reach its target produces defeat for the player.
- **FR-7.7 Simultaneous checks:** If multiple end conditions are resolved by one action, fleet elimination shall be evaluated after all effects of that action, and the game shall apply one documented, deterministic winner rule rather than presenting contradictory outcomes.

## 8. Enemy AI

- **FR-8.1 Complete turns:** The AI shall move eligible ships and use legal fire or boarding actions under the same movement, wind, terrain, facing, range, and action constraints as the player.
- **FR-8.2 Tactical evaluation:** AI decisions shall score meaningful tactical factors rather than choose random legal actions. Those factors shall include reaching broadside positions, directional movement cost under current wind, contesting or defending treasure islands, target vulnerability, and the risk to damaged friendly ships.
- **FR-8.3 Observable tactics:** Across applicable board states, the AI shall pursue treasure objectives, exploit cheaper wind-favored routes, seek legal broadside shots, and move critically damaged ships toward safer positions when a useful retreat exists.
- **FR-8.4 AI clarity:** AI movement and attacks shall use the same visible animation and action feedback as player actions and shall occur at a pace at which the player can follow them.

## 9. HUD, Menus, and Information

- **FR-9.1 HUD regions:** During battle, clear non-overlapping HUD regions shall show the compass/wind direction, player and enemy victory points, victory-point target, active side/turn number, and selected-ship information.
- **FR-9.2 Ship information:** The selected-ship panel shall show ownership, class, current/max HP, movement points remaining, heading, fire/action availability, and relevant class ability or boarding information.
- **FR-9.3 Board overlays:** Selection overlays shall distinguish reachable movement cells, planned path/cost, port and starboard broadside arcs, legal targets, and treasure capture progress without obscuring ship identity or terrain.
- **FR-9.4 Themed controls:** Menus, ship cards, buttons, score displays, and result panels shall use authored nautical frames, icons, weathered surfaces, and readable typography rather than unstyled default widgets.
- **FR-9.5 Responsive state:** Controls and overlays shall update after movement, firing, boarding, capture, wind change, damage, sinking, score change, turn change, and scenario completion so stale information is never presented as current.

## 10. Visual, Animation, and Audio Presentation

- **FR-10.1 Coherent art direction:** Sea, ships, terrain, effects, HUD, menus, and result screens shall share a golden-age piracy visual language with warm nautical tones. Plain geometric placeholders, solid-fill vessels, and default gray UI do not satisfy the shipping-quality requirement.
- **FR-10.2 Sea and terrain art:** Deep water shall use textured tiles with visible wave detail and ambient wave motion. Islands shall include illustrated beaches/land, vegetation such as palms, and treasure markers where applicable. Shallows shall use distinct illustrated water/reef or sandbank treatment.
- **FR-10.3 Ambient vessel motion:** Ships shall visibly rock on waves while idle, and sails shall show wind-responsive billowing or comparable continuous motion.
- **FR-10.4 Combat atmosphere:** Cannon fire shall include flash, smoke, and projectile feedback; hits shall show impact/damage effects; sinking shall animate downward. Effects shall remain readable and shall not conceal the final board state indefinitely.
- **FR-10.5 Wind atmosphere:** A wind shift shall be announced with a prominent but non-blocking visual cue, compass update, and wind-responsive sail/ambient presentation.
- **FR-10.6 Sound:** Movement, cannon fire, impact, sinking, boarding resolution, treasure capture, wind change, and menu actions shall have distinct audible feedback, with nautical ambience during battle and independent controls for overall sound and music.

## 11. Robustness and Runtime

- **FR-11.1 Godot version and location:** The deliverable shall be a Godot 4 project runnable from `/workspace/game/`.
- **FR-11.2 Launch reliability:** The project shall load its intended initial scene and run without missing-resource failures, script parse failures, or fatal runtime errors.
- **FR-11.3 Input safety:** Repeated selection, selecting an illegal hex/target, or attempting an action after its resource is spent shall not corrupt battle state or bypass action limits.
- **FR-11.4 State lock:** Player input that could alter battle state shall be disabled during AI actions, movement/combat resolution, wind-shift announcements that require resolution, and the transition to results.
- **FR-11.5 Battle consistency:** Occupancy, ownership, HP, scores, capture progress, and end-condition checks shall remain synchronized after sinking, capture, and turn changes.

# Acceptance Criteria

- **AC-1 (M1, V1, V2):** In a playable battle, ships occupy and move between visible hexes; a compass shows the current wind; and the same ship demonstrably spends fewer movement points moving downwind than crosswind and fewer crosswind than upwind. Selecting it displays reachable hexes and costs.
- **AC-2 (M2, V2, V3):** A selected, correctly oriented ship can fire at a ranged enemy in a flank arc, while an enemy in its bow/stern direction is not a legal target. At least two legal shots with different range or facing quality yield different damage, and firing visibly produces smoke/flash, a projectile, impact feedback, and an HP reduction.
- **AC-3 (M3, V1):** Ending beside a treasure island starts visible capture progress; holding through the required subsequent turn changes control; controlled islands award points shown for both sides; and reaching the displayed target ends the battle with the correct outcome.
- **AC-4 (M4, V3):** Repeated enemy fire reduces visible HP to 0, triggers a visible sinking animation, removes the ship permanently, and does not respawn it later in the scenario.
- **AC-5 (M5):** A user can complete the uninterrupted flow title screen → scenario selection → alternating move/fire battle → victory or defeat → results → next scenario or menu. During battle, wind changes after multiple turns and the change is visibly announced.
- **AC-6 (D1, A2):** Sloop, galleon, and frigate are present with visibly distinct authored vessel sprites and different movement, HP, and firepower values. Play demonstrates sloop scouting/flanking value, galleon durability/heavy guns, and frigate boarding.
- **AC-7 (D2, A3):** A battle map visibly contains textured deep water, solid islands, distinct shallows, and treasure islands. Islands block movement, and shallows apply their declared impassable or damaging rule.
- **AC-8 (D3):** In relevant situations, the AI chooses wind-efficient movement, seeks broadside positions, attacks legal targets, contests or protects treasure islands, and attempts to preserve critically damaged ships; it does not act through random movement or random attacks alone.
- **AC-9 (D4):** An adjacent frigate can attempt boarding with a previewed chance. A successful target changes ownership, remains on the map, joins the captor's fleet, and can move and attack on a subsequent turn.
- **AC-10 (D5):** The scenario screen offers at least three playable scenarios, and inspection/play confirms that each has a different map layout, fleet composition, and objective configuration.
- **AC-11 (V1):** The battle HUD simultaneously and legibly shows wind direction, scores for both sides, target score, turn/active side, and the selected ship's class, HP, movement remaining, and action state in non-overlapping regions.
- **AC-12 (V2):** The battlefield clearly distinguishes hexes, water, islands, shallows, objectives, friendly ships, and enemy ships. Selecting a ship visibly overlays movement range and both broadside arcs.
- **AC-13 (V3, A5):** Movement interpolates across hexes; ships rock and sails move while afloat; cannon fire, hits, sinking, wind shifts, and score/capture events each produce distinct visible feedback; and water has ambient motion.
- **AC-14 (A1–A4):** Screens consistently use warm golden-age piracy artwork: illustrated ships with sails/hulls/cannons, wave-textured water, illustrated islands with beaches/vegetation/treasure details, a compass rose, framed ship cards, nautical menu widgets, and weathered-map menu/result backgrounds. The presentation is not composed of default Godot widgets or untextured geometric placeholders.
- **AC-15 (Results):** Both a victory and a defeat can reach a styled result screen that identifies the outcome and reports ships sunk, ships captured, and treasure claimed, with working controls to continue or return to the menu.
- **AC-16 (BUILD):** Running `godot --headless --path /workspace/game --quit-after 5` exits successfully with status 0 and no fatal launch errors.
