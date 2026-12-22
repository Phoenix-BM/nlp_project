# Overview

**Breach Tactics** is a complete, polished tactics roguelike built in Godot 4 for a 1280×720 presentation. The player commands a squad of three distinct mechs on a compact city grid, studies the visible next action of every alien, and then uses movement, attacks, support abilities, blocking, and displacement to protect occupied buildings. Battles form spatial puzzles: enemy intentions are known before commitment, but limited actions and limited full-turn timeline resets force tradeoffs between destroying enemies, redirecting attacks, protecting the squad, and preserving city integrity.

The campaign spans four visually distinct islands with branching mission paths and escalating difficulty. Each island ends in a boss battle, successful completion unlocks the next island, and between missions the player improves the squad with reactor cores, weapons, pilot abilities, and reactor power allocation. The game includes a title screen, campaign progression, normal and boss battles, upgrade flow, mission results, failure handling, and a final campaign victory summary.

## Game Purpose

The game shall deliver short, replayable tactical battles in which complete enemy intent information makes each player turn a solvable positioning problem. The primary objective is to preserve structural integrity by keeping buildings alive; defeating aliens is a means of protection rather than the sole objective. Campaign progression and upgrades shall create meaningful variation across missions, while limited timeline resets shall let the player recover from a small number of costly mistakes without removing their consequences as a strategic resource.

# Functional Requirements

## 1. Application, Screens, and Navigation

- **FR-1.1** The project shall be a launchable Godot 4 game and shall start without fatal errors, including when run headlessly with the configured project path. [BUILD]
- **FR-1.2** The title screen shall display the game title and an authored scene of mechs deploying onto a grid, with a clear control to begin or continue the campaign. [V1]
- **FR-1.3** Starting the campaign shall open an island-select map containing four visually distinct islands. Each island shall show multiple mission nodes connected by at least one branching path, completed nodes, available nodes, locked nodes, and the island boss node. [D1, V1]
- **FR-1.4** Only the first island shall initially be available. Completing an island's required path and boss shall unlock the next island; the fourth island shall culminate in the campaign finale. [D1]
- **FR-1.5** A mission selection shall lead into battle. Victory shall lead through mission results and, when applicable, upgrades before returning to campaign selection. Defeat shall offer a clearly labeled retry or return-to-map action. Completing the final island shall open the final victory screen. [D5]
- **FR-1.6** All screens shall expose their primary next action without requiring hidden hover-only controls, and all interactive controls shall provide visible hover/focus, pressed, disabled, and selected states.

## 2. Campaign and Mission Progression

- **FR-2.1** Each of the four islands shall contain multiple playable missions and an island-ending boss encounter. Branching routes shall allow the player to choose between at least two mission nodes at some point on each island. [D1, D4]
- **FR-2.2** Mission difficulty shall escalate within an island and across successive islands through authored combinations of enemy count or strength, enemy archetypes, terrain/building layouts, objectives, and boss mechanics. [D1]
- **FR-2.3** Campaign state shall retain unlocked islands, completed missions, chosen route, acquired upgrades, pilot unlocks, reactor cores, and cumulative statistics while the campaign remains active.
- **FR-2.4** Missions shall define a finite success condition, such as surviving a displayed number of turns, defeating a required target, or completing a displayed special objective. The active objective and progress toward it shall always be visible in battle.
- **FR-2.5** The game shall not mark a mission complete until its displayed success condition has been met and structural integrity remains above zero.

## 3. Combat Board and Turn State

- **FR-3.1** Standard combat shall occur on an 8×8 tile grid. Boss encounters may use a different board size when their unique mechanic calls for it. [M1, D4]
- **FR-3.2** Every tile shall visibly communicate its type and occupancy. At minimum, the board shall distinguish traversable terrain, blocked or hazardous terrain where used, buildings, the three player mechs, enemies, and announced spawn locations. [V2]
- **FR-3.3** Units shall occupy discrete grid tiles. Movement, target selection, attack lines, area effects, and displacement shall resolve in whole-tile increments and obey the board boundaries and blocking rules. [M1, M4]
- **FR-3.4** A battle turn shall have a player-planning phase followed by an enemy-resolution phase. At the start of planning, all living enemies and pending spawns shall already show their next intended actions. [M2]
- **FR-3.5** During planning, the player shall be able to select each living mech, move it once within its displayed movement range, and use no more than one ability with that mech. The interface shall visibly distinguish unused, moved, acted, and finished mechs. [M1]
- **FR-3.6** A mech's move and ability use shall remain independently available until spent, so a legal ability may be used before or after movement. Illegal tiles or targets shall not execute an action.
- **FR-3.7** Selecting a mech or ability shall display all legal destination or target tiles directly on the grid before confirmation. The currently selected target and predicted direction or area of effect shall be visually distinct from the remainder of the range. [M1, V2]
- **FR-3.8** The player shall explicitly end the planning phase. The game shall warn or clearly indicate when ending the phase while a living mech still has an unused move or ability.
- **FR-3.9** After planning ends, enemies shall resolve the actions that were telegraphed for that turn. Resolution shall be deterministic for identical board states; movement, collisions, damage, destruction, and spawns shall follow a consistent order that does not change silently between turns.
- **FR-3.10** After enemy resolution and all resulting effects finish, the game shall check defeat and mission-success conditions. If neither is met, it shall increment the turn indicator, generate the next intents, and return control to the player.

## 4. Enemy Intent and Behavior

- **FR-4.1** Every living enemy shall display its complete next action throughout the player-planning phase without requiring selection or hovering. Indicators shall identify, as applicable, movement destination, attack origin and direction/target tiles, area of effect, and spawn tile. [M2, V2]
- **FR-4.2** Intent indicators shall update immediately when the player's displacement, destruction of an enemy, or other legal action changes whether an announced action can execute. The display shall distinguish an active intent from one that has been blocked or invalidated.
- **FR-4.3** The game shall include at least four mechanically distinct, visually distinct enemy archetypes: a charger that announces a directional rush or line attack, artillery that announces a distant target/area, a spawner that announces a new enemy's location, and a bomber that announces an explosive target or blast area. [D2]
- **FR-4.4** The archetypes shall require different responses through differences in range, targeting pattern, movement, spawn behavior, or area effects; they shall not be cosmetic variants of one shared behavior. [D2]
- **FR-4.5** Enemy attacks shall be capable of threatening mechs, buildings, or both as indicated by the telegraph. A displaced enemy shall execute from its resulting position using the displayed updated or invalidated intent state.
- **FR-4.6** A telegraphed spawn shall identify its tile before the player acts. If the spawn tile is legally blocked when resolution occurs, the UI and rules shall produce a consistent, visible outcome rather than placing two units on one tile.

## 5. Squad, Abilities, and Displacement

- **FR-5.1** The playable squad shall contain exactly three deployed mechs with distinct roles and authored appearances: a durable close-range tank/pusher, a long-range shooter/sniper, and a support mech focused on shielding and repair. [D3]
- **FR-5.2** Across the squad and unlockable equipment, the available actions shall include push, pull, shoot, shield, repair, and at least one role-specific special ability. Each equipped ability shall state and display its range, valid targets, effect, and any power or availability restriction. [M4, D3]
- **FR-5.3** Push and pull effects shall move a target by one or more specified tiles in the indicated direction when the destination permits it. These effects shall be usable to move enemies away from buildings, redirect or invalidate attacks, force collisions, or remove enemies at eligible board edges/hazards. [M4]
- **FR-5.4** Collision, blocked displacement, and off-grid displacement shall have deterministic, visible consequences. When a displaced unit strikes another unit or blocking object, the affected pieces shall remain in legal tiles and any resulting impact damage/effect shall be applied consistently. [M4]
- **FR-5.5** Shoot abilities shall apply their stated damage to legal targets; shield abilities shall prevent or absorb their stated incoming damage/effect; repair abilities shall restore damage to a legal mech or repairable target without exceeding its maximum state.
- **FR-5.6** Every mech and enemy shall have a visible current state sufficient to judge survival, including health or equivalent damage feedback. A unit reduced to zero health shall be removed from active play after its destruction feedback completes.
- **FR-5.7** A destroyed mech shall no longer move or act. Mission play may continue with surviving mechs unless the active mission explicitly defines squad loss as a failure condition.

## 6. Buildings and Structural Integrity

- **FR-6.1** Buildings shall occupy board tiles, block occupancy, and be clearly distinguishable from terrain and units. Enemy intent displays shall make threats to buildings immediately recognizable. [M3, V2]
- **FR-6.2** Buildings shall have a defined intact/damaged/destroyed state or an equivalent deterministic destruction rule. When a building is destroyed, it shall visibly crumble and the battle's structural integrity shall decrease by the defined amount. [M3, A4]
- **FR-6.3** The HUD shall display current and maximum structural integrity as a labeled bar at all times during combat. Damage shall animate on the bar and remain reflected in its value. [M3, V3]
- **FR-6.4** If structural integrity reaches zero, the current mission shall immediately enter the failed state after the resolving effect completes. No later success check in that resolution may override this failure. [M3]
- **FR-6.5** The battle shall track the number of buildings present, destroyed, and saved for mission results and campaign totals. [D5]

## 7. Timeline Reset

- **FR-7.1** Each battle shall grant a finite, positive number of timeline resets. The combat HUD shall continuously show resets remaining and the starting allowance. [M5, V3]
- **FR-7.2** A timeline reset shall restore the complete board and battle state to the start of the current player-planning phase, before any mech action on that turn. This includes unit positions, health, alive/destroyed state, buildings, structural integrity, pending spawns, enemy intents, turn number, mech action availability, and temporary effects. [M5]
- **FR-7.3** Using a reset shall consume exactly one reset, and the consumed reset shall remain consumed after restoration so the action cannot restore its own charge. Reset use shall be counted for results. [M5, D5]
- **FR-7.4** Reset shall be disabled when no reset remains or before a valid turn-start snapshot exists. The disabled state shall be visible and shall not alter game state.
- **FR-7.5** Reset activation shall provide a distinct rewind animation and audio/visual transition before showing the restored state. [A4]

## 8. Upgrades, Pilots, and Reactor Cores

- **FR-8.1** Successful missions shall award reactor cores or access to an upgrade choice, with rewards shown before leaving the mission flow.
- **FR-8.2** Between missions, a styled upgrade screen shall offer meaningful choices in all three categories: new or improved weapons, pilot unlocks/abilities with passive traits, and reactor power allocation among mech systems. [D3, A3]
- **FR-8.3** Weapon upgrades shall change a stated gameplay property such as damage, range, target pattern, displacement, shielding, or repair. Pilot traits shall apply a stated passive rule. Reactor allocation shall enable or improve explicitly identified mech systems. [D3]
- **FR-8.4** The upgrade screen shall show available cores, each option's cost, current/equipped state, resulting effect, and whether the option can be afforded or powered. Unaffordable or unavailable purchases shall not consume resources.
- **FR-8.5** Purchased and equipped upgrades shall persist into subsequent campaign missions and their effects shall be reflected in ability descriptions, range previews, and combat resolution.

## 9. Boss Encounters

- **FR-9.1** Every island shall culminate in a recognizable boss encounter, and at least two boss encounters shall be mechanically distinct from each other and from normal missions. [D4]
- **FR-9.2** Boss differentiation shall use one or more observable grid mechanics such as a larger or altered board, a special protection/destruction objective, multiple combat phases, changing terrain, or a unique telegraphed ability unavailable to regular enemies. Merely increasing health or damage shall not be the sole difference. [D4]
- **FR-9.3** Boss phases, special objectives, and unique hazards shall be explained through concise on-screen rules and represented directly on the grid or HUD. Phase transitions shall preserve a valid board state and provide explicit visual feedback.

## 10. Results, Failure, and Victory

- **FR-10.1** On mission victory, a results screen shall show at least buildings saved, enemies defeated, timeline resets used, and a performance rating derived consistently from displayed mission performance. [D5]
- **FR-10.2** Results shall also identify the completed mission and rewards earned. Confirming results shall update campaign totals and node completion exactly once.
- **FR-10.3** Mission failure shall identify the failed objective, including zero structural integrity when applicable, and shall not award completion or unlock the next island.
- **FR-10.4** After the fourth island's finale, the final victory screen shall show the campaign outcome plus cumulative missions completed, buildings saved, resets used, and other accumulated combat totals where tracked. [D5]
- **FR-10.5** The performance rating calculation and cumulative statistics shall use the actual resolved battle state, including turns restored by reset, without double-counting events erased by a reset; reset activations themselves shall remain counted.

## 11. HUD, Readability, Art, and Feedback

- **FR-11.1** The combat HUD shall simultaneously show structural integrity, resets remaining, current turn and mission objective/progress, each mech's health, equipped abilities, and whether each mech's move and action remain available. [V3]
- **FR-11.2** At 1280×720, the entire active board and required HUD information shall fit without clipping or scrolling. Mechs, enemy archetypes, buildings, terrain types, intents, ability ranges, selected tiles, and active effects shall remain distinguishable at normal viewing size. [V4]
- **FR-11.3** Tactical information required to choose an action—unit locations and status, tile types, all enemy intents and pending spawns, buildings, legal movement/ability ranges, objective state, integrity, resets, and turn—shall be visible directly or upon selecting the relevant player ability; enemy intent and general board state shall never depend on hover-only disclosure. [V2]
- **FR-11.4** Title, island map, combat, upgrades, results, and victory screens shall share a coherent mech-tactics art direction, unified palette, typography, icon treatment, grid language, and styled UI chrome. Default Godot controls shall not appear unthemed in the shipped presentation. [A1, A3]
- **FR-11.5** Mechs, each enemy archetype, buildings, terrain, island variants, bosses, and major UI panels shall use authored sprite, pixel-art, illustrated, or textured assets. Plain rectangles, solid fills, labels, or untextured geometry shall not serve as the final representation of primary game elements. [M1-M5, D1-D5, V1-V4, A1-A3]
- **FR-11.6** The three mechs and at least four enemy archetypes shall be recognizable by silhouette and asset design rather than only by color or text. Islands and bosses shall likewise have materially different authored visual elements rather than palette swaps alone. [D1-D4, A2]
- **FR-11.7** Mech movement and attacks shall animate; enemies shall visibly activate their intent when resolving; buildings shall crumble on destruction; displacement shall show directional movement and an impact effect; damage, shielding, repair, spawning, death, and boss phase changes shall provide visible feedback. [A4]
- **FR-11.8** Timeline reset shall have a visually distinct rewind treatment, while mission success, mission failure, upgrades, and final victory shall each have clear state-transition feedback. State-changing actions shall not occur as silent instantaneous swaps. [A4]
- **FR-11.9** Range, selection, warning, friendly, hostile, objective, and disabled states shall not rely on color alone; icons, outlines, patterns, animation, or labels shall reinforce their meaning.

## 12. Input Safety and Boundary Conditions

- **FR-12.1** The game shall accept pointer input for grid selection and UI. Keyboard/gamepad support, if provided, shall expose the same actions with a visible focus indicator.
- **FR-12.2** Clicking outside the grid, selecting an occupied illegal destination, targeting outside an ability's range, or activating a disabled control shall leave game state unchanged and provide visible invalid-action feedback.
- **FR-12.3** A unit shall never finish resolution outside the legal board or share a tile with another solid unit/building. Any collision, blocked spawn, pull/push at an edge, or simultaneous target conflict shall resolve through one documented deterministic rule.
- **FR-12.4** User input that could create duplicate actions shall be locked while enemy resolution, destruction, rewind, boss transition, result tally, or another state-changing animation is executing.
- **FR-12.5** Restarting or leaving a mission shall require confirmation when it would discard uncommitted battle progress.

# Acceptance Criteria

- **AC-1 — Launch:** Running `godot --headless --path /workspace/game --quit-after 5` exits successfully without fatal errors. [BUILD; FR-1.1]
- **AC-2 — Complete front end:** Launching the game shows a styled title scene with mechs and a grid; starting play reaches a four-island map with visible locks, completed/available states, multiple nodes, and branching routes. [D1, V1; FR-1.2–FR-1.4, FR-2.1]
- **AC-3 — Grid turn:** In a standard mission, an 8×8 board contains three distinct mechs, buildings, and enemies. Each mech can make one grid-constrained move and one grid-constrained ability use during planning, with legal ranges shown before commitment. [M1, V2; FR-3.1–FR-3.8]
- **AC-4 — Complete intent:** At the start of every observed player turn, every enemy and pending spawn visibly identifies its next move, attack direction/area, or spawn tile without hover or selection. Displacement or destruction visibly updates or invalidates affected intent before resolution. [M2, V2; FR-4.1–FR-4.2]
- **AC-5 — Protection and failure:** Destroying a building produces destruction feedback, reduces the visible structural-integrity bar, and contributes to the results count. Reducing integrity to zero ends the mission in failure. [M3; FR-6.1–FR-6.5]
- **AC-6 — Tactical displacement:** At least one playable push and one playable pull effect can change enemy position on the grid. Demonstrable scenarios allow displacement to protect a building and to cause a collision, edge/hazard removal, or redirected/invalidated enemy action. [M4; FR-5.2–FR-5.4]
- **AC-7 — Limited rewind:** The HUD shows a finite reset allowance. After performing actions during a turn, activating reset consumes one charge and restores the exact turn-start board, integrity, health, intents, and action availability with rewind feedback; erased combat events are not counted in results. [M5; FR-7.1–FR-7.5, FR-10.5]
- **AC-8 — Enemy variety:** Playable content contains visually and mechanically distinct charger, artillery, spawner, and bomber enemies, each showing and executing its characteristic telegraph. [D2; FR-4.3–FR-4.6]
- **AC-9 — Squad and progression:** The tank/pusher, ranged/sniper, and support/repair mechs use distinct art and ability sets. Between missions, the player can inspect and acquire weapon changes, pilot passive traits, and reactor allocation upgrades, and acquired effects operate in later combat. [D3; FR-5.1–FR-5.6, FR-8.1–FR-8.5]
- **AC-10 — Island progression and bosses:** Each island provides multiple increasingly difficult missions and ends in a boss. Clearing an island unlocks the next. At least two playable bosses introduce different, clearly explained grid mechanics beyond increased statistics. [D1, D4; FR-2.1–FR-2.5, FR-9.1–FR-9.3]
- **AC-11 — Results and finale:** Every mission victory reports buildings saved, enemies defeated, resets used, rating, and reward. Completing the final island opens a victory screen with cumulative missions completed, buildings saved, and resets used. [D5; FR-10.1–FR-10.5]
- **AC-12 — HUD and readability:** During play at 1280×720, the full board and HUD are visible. Integrity, resets, turn/objective, mech health and abilities, tile types, units, buildings, intents, and ranges can be distinguished without clipping or relying on color alone. [V2–V4; FR-11.1–FR-11.3, FR-11.9]
- **AC-13 — Authored presentation:** Title, map, all four islands, combat, upgrades, results, and victory use consistent styled UI and authored visual assets. Primary units, buildings, terrain, bosses, or panels are not represented solely by raw shapes, flat fills, unstyled default widgets, color swaps, or text labels. [A1–A3; FR-11.4–FR-11.6]
- **AC-14 — Animation and feedback:** Observable play includes animated mech movement/attacks, enemy intent activation, building collapse, displacement impact, damage, shield/repair, spawn/death, and timeline rewind feedback; inputs cannot cause duplicate state changes during those sequences. [A4; FR-11.7–FR-11.8, FR-12.4]
- **AC-15 — Robust resolution:** Repeated tests of illegal movement/targets, board-edge displacement, blocked spawns, collisions, and conflicting actions never place pieces off-grid or in overlapping solid occupancy, never spend an illegal action, and resolve identical states identically. [FR-3.9, FR-4.6, FR-12.2–FR-12.3]
