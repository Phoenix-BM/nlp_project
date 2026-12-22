# Overview

FTL Voyage is a complete, playable spaceship-management roguelike built in Godot 4. A run follows a small starship fleeing across procedurally generated sectors toward a final flagship confrontation. The player must balance route selection, fuel, scrap, crew survival, ship-system power, repairs, upgrades, and encounter risks. The game must operate as a polished vertical slice rather than a disconnected prototype: the complete run must be playable from the title screen through either victory or defeat without relaunching.

The visual presentation must use a coherent science-fiction spacefaring style at a target resolution of 1280x720. Illustrated or pixel-art assets, styled UI chrome, a unified palette, and consistent typography must be used across the title, map, combat, shop, event, and result screens. Core gameplay objects must not be represented solely by default Godot controls, plain solid-color rectangles, raw geometric shapes, or text labels.

## Game Purpose

The game challenges the player to guide a vulnerable ship and its crew through increasingly dangerous sectors. The intended experience combines strategic route planning and resource conservation with real-time-with-pause ship combat. Decisions made during navigation, encounters, shopping, upgrades, crew assignment, targeting, and power allocation must materially affect the ship's ability to reach and defeat the flagship.

# Functional Requirements

## Run Flow and Game States

- The title screen shall show a recognizable ship silhouette against a star field and provide an action that starts a new run.
- Starting a run shall initialize a player ship with a visible room layout, three living crew members, and starting quantities of fuel, scrap, and hull integrity.
- A run shall transition through the following connected states without requiring an application restart: title screen, sector map, selected node encounter, encounter resolution, return to the sector map, sector exit, subsequent sector, flagship battle, and victory or defeat result screen.
- The game shall preserve the current ship, crew, resources, upgrades, damage, and run progress across node and sector transitions.
- The game shall provide at least three sectors. Each sector shall use a procedurally generated connected node map, become more difficult than the preceding sector, and use a different distribution of encounter types. The final sector shall contain the flagship confrontation.
- Reaching a non-final sector exit shall advance the existing run to the next sector. Reaching the final confrontation and defeating every flagship phase shall end the run in victory.
- The run shall end in defeat when the player's hull is destroyed, all crew members are dead, or the ship is stranded without fuel. Defeat shall not require relaunching the application.
- The victory screen shall summarize the completed run. The defeat screen shall report how far the player reached. Each result screen shall provide a clear way to leave the finished run or begin again.

## Sector Navigation and Resources

- The sector map shall display the current node, reachable connected nodes, the network of connections, and the sector exit.
- Nodes shall expose only partial encounter information before travel. Distinguishable icons shall hint that a node may contain combat, a shop, an event, or another encounter without revealing all outcomes.
- The player shall choose a reachable connected node as the jump destination. Unconnected nodes shall not be selectable for the current jump.
- Each completed jump shall consume fuel. The HUD shall show the current fuel quantity before the player commits to a jump.
- Fuel shall constrain route choice and the number of nodes the player can visit. If no legal jump can be made because fuel is exhausted, the ship shall become stranded and the run shall end in defeat.
- Scrap shall persist throughout a run. It shall be awarded for combat victories and may also change through shops and event outcomes.
- Scrap shall be spendable on hull repairs, ship upgrades, and shop purchases. A transaction shall be unavailable when the player lacks the required scrap, and a successful transaction shall immediately update both the purchased item or service and the displayed scrap total.
- A jump shall visibly transition from the map to the destination encounter using a warp animation or equivalent authored jump effect.

## Encounters

- Sector generation shall support all five of these encounter types: hostile ship, shop, distress signal, asteroid field, and empty beacon. At least four distinct encounter types shall be present and reachable during ordinary play, and each type shall resolve through behavior distinct from the others.
- A hostile-ship encounter shall enter ship combat and, when won, award scrap before returning the player to navigation.
- A shop shall provide a styled purchase interface and support buying and selling where applicable. Its inventory shall include weapons, augments, crew, fuel, repairs, or upgrades drawn from the game's available content.
- A distress signal shall present narrative text and meaningful player choices whose outcomes carry risk or reward.
- The game shall contain at least five distinct narrative event scenarios. Choices shall produce observable consequences such as resource gain or loss, hull or crew harm, recruiting a crew member, gaining an upgrade, or entering a trap/combat encounter. At least one distress outcome shall be capable of rewarding crew, and at least one shall be capable of revealing a trap.
- An asteroid field shall impose a navigation hazard and resolve differently from standard hostile-ship combat and narrative-choice events. Its outcome shall be capable of affecting the ship, crew, or resources.
- An empty beacon shall resolve without a shop or mandatory hostile-ship battle and allow the run to continue.
- Shop, distress, asteroid, empty-beacon, and hostile-ship presentations shall use visually distinct authored assets or illustrations rather than differing only by text or color.

## Combat, Ships, and Control

- Combat shall run in real time and provide a pause/resume control. While paused, combat simulation shall stop while the player remains able to inspect the battle and issue crew, targeting, power, or weapon commands for execution when play resumes.
- Combat shall simultaneously show the player ship and enemy ship in cross-section. Each ship shall have clearly bounded rooms; system rooms and their functions shall be visually distinguishable.
- The player ship shall include weapons, shields, engines, and medbay systems. The interface shall show whether each system is powered, unpowered, damaged, or offline and shall show its current power allocation.
- Available reactor power shall be limited. The player shall be able to power systems on or off or otherwise redistribute available power, and allocation shall affect system operation or effectiveness so that powering every system is not always possible.
- The player shall be able to direct crew between accessible rooms. Crew shall visibly move to the assigned destination rather than teleporting with no feedback.
- Crew assignment shall affect ship operation: crew assigned to system rooms shall operate or support those systems, and crew assigned to a damaged system shall be able to repair it over time.
- The player shall be able to select a weapon and target a specific room on the enemy ship. The chosen room shall display a clear targeting indicator before or during the attack.
- Weapons shall use visible projectile or firing animations. Shield interception shall produce a visible shield-impact flash. Successful hull or room hits shall produce visual damage feedback.
- Enemy attacks shall be able to damage player hull, injure crew, and damage systems. Player attacks shall be able to damage enemy hull and targeted systems.
- System damage shall reduce the affected system's effectiveness or make it inoperable. Repair progress by assigned crew shall restore damaged-system functionality.
- Damage shall be able to start fires and create hull breaches in rooms. Fires shall visibly flicker and shall threaten room occupants or ship condition until resolved. Breaches shall be visibly indicated and shall create an additional hazard until repaired.
- Combat shall end when one ship is defeated or an encounter-specific resolution occurs. Destroying a regular hostile ship shall grant a visible scrap reward and allow the surviving run state to continue.

## Crew

- Each crew member shall have an individual, continuously readable health state and a distinguishable on-ship sprite or portrait.
- Crew shall take injury from applicable combat and hazard effects. When a crew member's health reaches zero, that crew member shall die permanently and shall no longer be controllable or contribute to systems.
- Crew losses shall persist for the remainder of the run. Replacement crew shall only be obtainable through limited shop inventory or event outcomes, rather than being restored automatically after combat.
- A living crew member assigned to a functioning, powered medbay shall recover health over time.
- If the final living crew member dies, the run shall immediately resolve as a defeat.
- Different crew members and crew types shall be visually distinguishable through authored sprite or portrait differences.

## Upgrades and Progression

- Shops and event rewards shall offer permanent run upgrades covering new weapons, improved shields, engine boosts, and added or improved ship systems.
- The game shall provide at least five functionally distinct upgrades in total. Each shall state its cost or acquisition condition and its gameplay effect before selection.
- Purchased or earned upgrades shall take effect during the current run and remain active across later nodes and sectors.
- Upgrade choices shall have observable mechanical effects, such as adding a weapon option, increasing shield capability, improving engine performance, or adding/enhancing system functionality.
- Upgrade and inventory variants shall use distinct authored icons or illustrations rather than being differentiated only by labels or color swaps.

## Flagship Battle

- The final sector shall culminate in a visually distinct flagship enemy that is more powerful than regular hostile ships.
- The flagship battle shall contain multiple consecutive phases. Completing one phase shall transition to the next without resetting the player's run state.
- Later phases shall introduce one or more mechanics not used by regular enemies, such as special weapons, reinforcement waves, or attacks that disable ship systems. These mechanics shall be communicated through visible indicators and combat feedback.
- The flagship's phases shall have visibly distinct authored presentation, not merely a changed text label or color.
- Victory shall occur only after the player defeats all flagship phases.

## Interface, Visuals, and Feedback

- A persistent, non-overlapping HUD shall show fuel, scrap, player hull integrity, every crew member's health, and system power allocation throughout gameplay screens where those values are relevant. During combat, these values shall remain visible without obscuring either ship.
- Hull integrity and crew health shall use readable numeric values, bars, icons, or a combination that makes current condition and loss apparent.
- The sector map shall make node types, connections, current position, reachable destinations, and the exit legible at 1280x720.
- The combat view shall make rooms, crew positions, system identity and status, weapons, both hull states, and current enemy-room targeting legible at 1280x720 and parseable at a glance.
- Ship interiors, crew, weapons, projectiles, enemy ship types, encounter scenes, and map icons shall use authored illustrated or pixel-art assets. Different ship types shall have visibly different silhouettes or interior art.
- Resource frames and bars, system panels, buttons, shop interfaces, event dialogs, and result screens shall use a consistent custom theme rather than raw default Godot widgets.
- Title, map, ship, combat, shop, event, and result states shall share a unified science-fiction palette, typography, icon language, and UI treatment.
- State changes shall provide immediate visual feedback. Required feedback includes projectile motion for weapon fire, shield flashes on impact, flickering room fires, visible crew movement, damage indication, and a warp transition for jumps.

## Technical and Boundary Requirements

- The project shall be implemented for Godot 4 and located at `/workspace/game/` in its evaluation environment.
- The project shall launch successfully with `godot --headless --path /workspace/game --quit-after 5`, exit with status code 0, and produce no fatal errors.
- Controls that cannot currently succeed shall communicate that state and shall not silently spend resources. This includes selecting unreachable nodes, jumping without fuel, buying without enough scrap, allocating unavailable power, and controlling dead crew.
- Gameplay screens and overlays shall fit within 1280x720 without clipped critical controls, overlapping resource displays, or unreadable primary gameplay elements.

# Acceptance Criteria

- **AC-01 — Build (BUILD):** Running `godot --headless --path /workspace/game --quit-after 5` exits successfully with code 0 and no fatal errors.
- **AC-02 — Navigation (M1, V1):** From a new run, the player can view a styled connected-node map, identify the current position and distinguishable hinted node types, select only a reachable destination, observe the stated per-jump fuel cost being consumed, and arrive at the selected encounter.
- **AC-03 — Fuel constraint (M4):** Repeated jumps reduce persistent fuel; route selection is constrained by the remaining amount; reaching a state with no fuel and no legal progress produces a stranded defeat. Scrap persists and can be gained and spent on repairs, upgrades, and purchases.
- **AC-04 — Standard combat (M2, V2):** A hostile encounter displays both authored ship cross-sections and their rooms. The player can pause, move crew among rooms, change meaningful system power allocation, choose a weapon, target a specific enemy room, resume, and observe the issued actions occur.
- **AC-05 — Damage and repair (M3):** Combat can damage a system and visibly reduce or stop its function; assigning a living crew member repairs it over time. Combat can also produce a visible fire and a visible hull breach with hazardous effects.
- **AC-06 — Crew consequences (M5):** Crew display individual health, take damage, die permanently at zero health, and cannot be controlled after death. A living crew member heals over time in a functioning powered medbay. Death of all crew produces the defeat screen, and lost crew do not automatically return after combat.
- **AC-07 — Complete loop (M6):** In one uninterrupted session, a player can start at the title, navigate and resolve encounters, use exits to advance through all sectors, enter every flagship phase, and reach a victory screen. Hull destruction, total crew loss, or stranding reaches a defeat screen that states run progress.
- **AC-08 — Sector depth (D1):** A run contains at least three procedurally generated connected-node sectors with increasing difficulty and measurably different encounter distributions; the last contains the flagship. Sector/content variants include distinct authored visual assets.
- **AC-09 — Encounter breadth (D2):** The game contains hostile ships, shops, distress signals, asteroid fields, and empty beacons, with at least four available during ordinary play. Combat, transactions, narrative choices, navigation hazards, and empty resolution behave differently and have visually distinct authored presentation.
- **AC-10 — Upgrade depth (D3):** At least five functionally distinct upgrades are obtainable from shops or events, collectively including weapons, shield improvements, engine boosts, and system additions or improvements. Acquired upgrades visibly affect play and persist through the run.
- **AC-11 — Event depth (D5):** At least five distinct narrative scenarios present meaningful choices with different risk/reward consequences. Testing includes an outcome that can recruit crew and an outcome that can trigger a trap.
- **AC-12 — Flagship (D4):** The final enemy is visually distinct, spans multiple phases without resetting the run, and introduces a clearly communicated special weapon, reinforcement wave, system-disabling attack, or another mechanic absent from normal combat. Victory occurs only after every phase is defeated.
- **AC-13 — HUD and readability (V2, V3, V4):** At 1280x720, fuel, scrap, hull, crew health, and system power are visible and non-overlapping; rooms, crew, system states, weapons, map nodes, connections, and targeting indicators are distinguishable at a glance; damage produces visible feedback.
- **AC-14 — Art direction (A1, A2, A3):** Title, map, ship, combat, shops, events, and results use a consistent sci-fi palette and typography. Ships, interiors, crew, encounter variants, and effects use real illustrated or pixel-art assets, while HUD panels and dialogs use styled themed widgets rather than default controls or plain geometric placeholders.
- **AC-15 — Animation (A4):** Weapon attacks animate projectiles or firing effects, shields flash on impact, room fires flicker, crew visibly travel between rooms, damage is visibly acknowledged, and jumps play a warp transition rather than changing state silently.
