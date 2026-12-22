# Overview

Mech Sortie is a complete, shippable top-down mech shooter built in Godot 4. The game combines weighty mech combat with pre-mission loadout planning and a persistent salvage economy. The playable loop is: configure the mech in the hangar, select and deploy to a campaign mission, complete the mission objective while destroying enemies and collecting salvage, review the debrief, purchase weapons or chassis upgrades, and redeploy.

The game shall be implemented as a polished vertical slice rather than a prototype. Its presentation shall consistently use authored sprite or illustrated assets, animation, effects, and a military-industrial visual language across the hangar, campaign map, battlefields, units, HUD, and menus. Primary content and mechanics shall not be represented solely by untextured geometric shapes, solid-color fills, raw Godot controls, or text labels.

## Game Purpose

The player shall experience the fantasy of piloting a heavily armed walking mech through hostile territory. The central planning challenge is choosing weapons for limited arm, shoulder, and back hardpoints while balancing weight, energy, ammunition, range, and heat tradeoffs against the next mission's terrain, objective, and enemy composition. Combat and progression shall reward effective loadout choices through successful missions, recovered salvage, newly purchased equipment, and chassis upgrades.

# Functional Requirements

## 1. Application and Game Flow

- **FR-1.1:** The project shall run in Godot 4 and launch into a styled hangar screen during normal startup.
- **FR-1.2:** A complete play session shall support the uninterrupted flow `Hangar -> Campaign Map / Mission Select -> Deployment -> Combat -> Debrief -> Hangar or next mission selection` without requiring the executable to restart.
- **FR-1.3:** Screen transitions shall preserve the player's salvage balance, owned equipment, installed loadout, purchased chassis upgrades, mission unlock state, and campaign progress.
- **FR-1.4:** The game shall communicate each major state change, including mission deployment, objective completion, mission failure, debrief, purchases, and equipment changes, through readable themed UI and visually coherent transitions.

## 2. Hangar, Armory, and Loadout Configuration

- **FR-2.1:** The hangar shall display the player's mech as an authored visual asset and shall visibly identify its arm, shoulder, and back hardpoint slots.
- **FR-2.2:** An armory panel shall list the weapons currently owned or available for purchase. Each weapon entry shall expose the information needed to compare its tactical role, including weapon type, valid hardpoint placement, weight, energy demand, ammunition or heat behavior, effective range, and purchase cost where applicable.
- **FR-2.3:** The player shall equip an owned weapon by dragging it from the armory onto a compatible hardpoint. The player shall also be able to replace or remove installed weapons before deployment.
- **FR-2.4:** The hangar shall continuously show total equipped weight and energy use against the mech's corresponding capacities. A loadout that exceeds either capacity shall be visibly identified and shall not be deployable.
- **FR-2.5:** Invalid drops, incompatible hardpoints, and capacity violations shall leave the prior valid loadout intact and provide immediate visible feedback explaining the failed equip action.
- **FR-2.6:** Installing, replacing, or removing a weapon shall visibly change the weaponry shown on the mech at the corresponding hardpoint.
- **FR-2.7:** Multiple hardpoints may be occupied simultaneously, and installed weapons shall remain independently usable in combat.
- **FR-2.8:** The player shall be able to spend collected salvage to acquire new weapons and chassis upgrades. Purchases shall be rejected when the salvage balance is insufficient, and successful purchases shall immediately update the balance and the applicable inventory or chassis capability.

## 3. Weapons and Resource Tradeoffs

- **FR-3.1:** The armory shall contain at least six purchasable, visually distinct weapons. The roster shall include the tactical behaviors represented by an autocannon, missile rack, laser, and shotgun, plus at least two additional weapons or variants with genuinely different firing patterns or roles.
- **FR-3.2:** Weapons shall differ in more than damage values. Across the roster, differences shall include firing pattern, useful range, ammunition or heat limits, weight or energy cost, and tactical purpose.
- **FR-3.3:** Missile weapons shall favor ranged engagement and create a meaningful close-range vulnerability through their firing characteristics. Autocannons shall be effective against nearby targets but limited by heat buildup. Lasers and shotguns shall have behavior and feedback that are observably distinct from missiles and autocannons.
- **FR-3.4:** Ammunition-limited weapons shall consume ammunition when fired and shall not fire at zero ammunition. Heat-producing weapons shall accumulate heat, expose that state on the HUD, and be temporarily unable or less able to fire when their heat limit is reached until they cool.
- **FR-3.5:** Weapon fire shall be mapped to distinct, communicated inputs using mouse buttons and number keys so that equipped weapons or hardpoint groups can be fired independently.

## 4. Player Mech Control and Combat

- **FR-4.1:** Combat shall use a top-down battlefield view. The player shall move the mech with WASD.
- **FR-4.2:** Movement shall convey a heavy walking machine: acceleration and deceleration shall be gradual enough to create momentum, rather than instantly setting or stopping full movement speed.
- **FR-4.3:** The mech's torso and aiming direction shall rotate toward the mouse cursor independently of its movement direction and lower-body travel.
- **FR-4.4:** Firing an available weapon shall produce a weapon-specific firing animation or muzzle flash and a visible projectile, beam, or shot pattern. Impacts shall produce visible hit sparks or equivalent impact effects, and destroyed units shall produce an explosion sequence.
- **FR-4.5:** The mech shall have finite armor or health and shall lose it when hit by enemy attacks or other defined hazards. The current value shall always be readable on the combat HUD.
- **FR-4.6:** Damage progression shall be visible on the mech. Increasing damage shall introduce authored effects or animation such as armor degradation, smoke, sparks, and a limping movement state; these effects shall intensify or change before destruction rather than appearing only at zero health.
- **FR-4.7:** Reaching zero armor or health shall destroy the player's mech, stop normal combat control, and produce a mission-failure outcome with a route back into the game flow.

## 5. Enemies and Combat Tactics

- **FR-5.1:** The campaign shall contain at least five visually and behaviorally distinct enemy classes: infantry, light vehicles, turret emplacements, rival mechs, and heavy armor.
- **FR-5.2:** Enemy classes shall not be simple cosmetic or numeric variants. They shall differ in movement, attack behavior, durability, preferred engagement distance, vulnerability, or another observable combat behavior so that different positioning or weapon choices are useful against them.
- **FR-5.3:** Infantry shall operate as mobile small ground units; light vehicles shall have mobility or attack behavior distinct from infantry; turret emplacements shall function as fixed defenses; rival mechs shall present mobile mech-scale weapon threats; and heavy armor shall present a durable threat that benefits from deliberate weapon selection or positioning.
- **FR-5.4:** Enemies shall use distinct authored sprites or illustrations with mechanical designs appropriate to their class and animated movement or attack cycles where applicable.

## 6. Salvage and Persistent Progression

- **FR-6.1:** Destroyed enemies shall drop visible salvage crates. The player shall collect a crate by bringing the mech into contact with it.
- **FR-6.2:** Collection shall remove the crate from the battlefield, visibly flash or otherwise acknowledge the pickup, and immediately increase the mission's collected-salvage count on the HUD.
- **FR-6.3:** Salvage earned from a completed mission shall be added to the persistent currency balance and shall fund weapon and chassis-upgrade purchases in the hangar.
- **FR-6.4:** The debrief shall distinguish and report salvage earned during the mission. The resulting persistent balance shall be consistent with the reported reward and subsequent purchases.

## 7. Campaign and Missions

- **FR-7.1:** The campaign map shall provide at least eight playable missions with escalating difficulty and a final boss encounter.
- **FR-7.2:** Missions shall vary through authored terrain, objective type, and enemy composition. They shall not differ only by enemy count, color swaps, or descriptive labels.
- **FR-7.3:** Across the campaign, the following objective types shall all be playable:
  - **Destroy All:** complete when every required enemy has been destroyed.
  - **Defend:** protect a designated point for the stated encounter duration or waves; fail if the protected point is destroyed or otherwise lost.
  - **Escort:** protect a convoy as it moves to its destination; complete when the required convoy target reaches the destination and fail if the required convoy asset is destroyed.
  - **Eliminate Target:** complete when the designated priority target is destroyed, subject to any other explicitly displayed mission conditions.
- **FR-7.4:** The active objective, current progress, and any failure condition shall be visible on the HUD and shall update immediately when relevant events occur.
- **FR-7.5:** Mission selection shall communicate mission identity, objective, terrain or operational context, and expected enemy composition well enough for the player to make a loadout decision before deployment.
- **FR-7.6:** Later missions shall increase challenge through stronger or more varied enemy compositions, terrain or objective pressure, and culminate in the final boss mission.

## 8. Final Boss Mission

- **FR-8.1:** The campaign's final mission shall feature a visually distinctive rival boss mech.
- **FR-8.2:** The boss shall have multiple attack phases. At least two phases shall have observably different attack patterns or combat behavior, and the phase transition shall be visibly communicated.
- **FR-8.3:** The boss encounter shall create opportunities to exploit loadout strengths such as range, close-range burst, sustained fire, or heavy-target damage; it shall not be solvable as merely a standard enemy with increased health and one repeated attack.
- **FR-8.4:** Destroying the boss shall satisfy the final mission objective and proceed through the normal completion and debrief flow.

## 9. Combat HUD and Player Feedback

- **FR-9.1:** The combat HUD shall place mech health or armor, each equipped weapon's ammunition and/or heat state, objective status and progress, and collected salvage in readable, non-overlapping regions.
- **FR-9.2:** The HUD shall identify which input activates each equipped weapon and shall visibly communicate unavailable states such as empty ammunition, overheating, or cooldown.
- **FR-9.3:** Player actions and combat events shall have immediate visual feedback: weapon firing effects, visible shots, impact sparks, explosions, salvage pickup feedback, progressive mech damage, and objective updates.
- **FR-9.4:** Critical health, objective failure risk, weapon overheating, and mission completion or failure shall be visually distinguishable from normal HUD states.

## 10. Mission Resolution and Debrief

- **FR-10.1:** Completing or failing an objective shall end active combat through a clear result state rather than abruptly closing or resetting the game.
- **FR-10.2:** After each mission, the debrief shall show: mission result, salvage earned, damage taken, firing accuracy, enemies destroyed broken down by enemy type, and a mission rating.
- **FR-10.3:** Accuracy shall be derived consistently from the player's recorded shots and hits. Damage taken and enemy counts shall reflect events from the completed attempt.
- **FR-10.4:** The debrief shall provide a clear control to continue to the hangar or campaign flow while retaining the applicable progression results.

## 11. Visual and Presentation Requirements

- **FR-11.1:** The hangar, campaign interface, combat HUD, menus, battlefields, mech, enemies, weapons, terrain, effects, and salvage crates shall share a coherent military-industrial palette and art style.
- **FR-11.2:** The player mech, all enemy classes, visible equipped weapons, terrain elements, and salvage crates shall use real authored sprite or illustrated art with distinct mechanical silhouettes. Programmatic rectangles and untextured geometry shall not serve as the final representation of primary gameplay elements.
- **FR-11.3:** Combat shall include a mech walking cycle, enemy movement cycles where applicable, weapon firing effects, projectile or beam animation, explosion sequences, impact effects, and progressive damage smoke and sparks.
- **FR-11.4:** UI panels and controls shall use industrial frames, cockpit-inspired elements, custom fonts or typography treatment, icons, and authored backgrounds as appropriate. Raw default Godot Label and Button presentation shall not remain in the shipped interface.
- **FR-11.5:** Text and indicators shall remain legible against their backgrounds, and screen elements shall not overlap at the supported game window size.

## 12. Boundary and Consistency Rules

- **FR-12.1:** The game shall prevent mission deployment when the loadout violates weight or energy capacity, while allowing the player to correct the loadout without losing owned equipment.
- **FR-12.2:** A weapon shall fire only when it is equipped, its assigned input is activated, and its ammunition, heat, and other firing conditions permit it.
- **FR-12.3:** Each salvage crate shall be collected at most once, and each destroyed enemy shall contribute at most once to kill statistics and its configured salvage drop.
- **FR-12.4:** A mission shall resolve once per attempt. After resolution, combat events shall not continue changing its debrief statistics or progression rewards.
- **FR-12.5:** Restarting or replaying a mission shall initialize attempt-specific state—including health, objective progress, temporary heat, projectiles, enemies, and collected mission salvage—without corrupting persistent ownership, upgrades, currency, or campaign progress.

# Acceptance Criteria

- **AC-1 (Build; BUILD):** Running `godot --headless --path /workspace/game --quit-after 5` exits with code 0 and produces no fatal errors.
- **AC-2 (Movement and aim; M1):** In combat, WASD moves the mech with observable acceleration/deceleration, while the torso continuously aims toward the mouse independently of travel direction. The mech and context use authored visual assets.
- **AC-3 (Hardpoints and firing; M2):** The player can equip multiple weapons across arm, shoulder, and back slots and activate them with distinct mouse-button or number-key inputs. Autocannon, missiles, laser, and shotgun have visibly and mechanically distinct behavior.
- **AC-4 (Hangar customization; M3):** The startup hangar supports drag-and-drop equipping, displays weight and energy totals and limits, rejects invalid loadouts, and updates the visible weapons on the displayed mech.
- **AC-5 (Salvage economy; M4):** Destroying enemies creates collectible salvage crates; contact collects them with feedback; earned salvage persists and can be spent on weapons or chassis upgrades.
- **AC-6 (Damage and failure; M5):** Enemy attacks reduce finite mech health. Damage progression visibly includes effects such as armor degradation, smoke, sparks, and limping, and zero health causes mission failure.
- **AC-7 (Campaign depth; D1):** At least eight playable missions are selectable and differ in authored terrain, objective, and enemy composition. Collectively they implement destroy-all, defend, escort, and eliminate-target objectives and escalate toward the finale.
- **AC-8 (Enemy roster; D2):** Infantry, light vehicles, turrets, rival mechs, and heavy armor are present, have distinct authored visuals, and exhibit tactical behavior differences rather than sharing identical behavior.
- **AC-9 (Weapon roster; D3):** At least six purchasable weapons are available, with authored visual differences and distinct firing patterns, ranges, resource constraints, and tactical roles—not damage-only variations.
- **AC-10 (Boss; D4):** The final campaign mission contains a distinctive rival boss mech with at least two visibly different attack phases and mechanics that reward suitable loadout strengths.
- **AC-11 (Debrief; D5):** Every resolved mission reaches a themed debrief showing result, salvage earned, damage taken, accuracy, enemies destroyed by type, and a mission rating.
- **AC-12 (Startup and navigation; V1, V2):** Normal startup displays a styled military-industrial hangar with the mech, labeled hardpoints, armory, and mission-select access. A player can navigate from hangar through deployment, combat, debrief, and back without restarting.
- **AC-13 (HUD; V3):** During combat, health, weapon ammunition/heat, objective state, and collected salvage are simultaneously readable in non-overlapping themed HUD regions.
- **AC-14 (Action feedback; V4):** Firing shows weapon-specific muzzle/shot effects, impacts show sparks, destruction shows explosions, salvage pickup flashes, accumulated damage changes the mech visually, and objective events update the HUD immediately.
- **AC-15 (Art direction; A1, A2):** Hangar, battlefields, mechs, all enemy types, weapon attachments, terrain, salvage, HUD, and menus use consistent authored sprite or illustrated assets and a coherent military-industrial style; primary visuals are not raw shapes, solid fills, or mismatched placeholders.
- **AC-16 (Animation; A3):** The running game visibly demonstrates mech walking, applicable enemy movement, weapon firing, impact/explosion sequences, and damage smoke or sparks.
- **AC-17 (Styled interface; A4):** Hangar, mission selection, HUD, debrief, and other player-facing panels use industrial or cockpit-styled frames, typography, icons, and controls, with no dominant raw default Godot UI.
- **AC-18 (State integrity):** Invalid equip actions and insufficient-funds purchases do not corrupt inventory or currency; mission rewards are granted no more than once per completion; and replaying a mission resets attempt state while retaining valid persistent progression.
