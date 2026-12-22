# Overview

Sky Duel is a complete, polished 2D side-view aerial-combat micro-game built in Godot 4. The game centers on momentum-based dogfighting in which the player pilots a fighter aircraft, trades altitude for speed, fights increasingly varied enemy formations, earns score, and unlocks aircraft parts. A continuous game flow connects the aviation-themed hangar, sortie selection, combat, and post-sortie debrief.

This specification uses the rubric identifiers `M1`–`M5`, `D1`–`D5`, `V1`–`V4`, and `A1`–`A4` as traceability references.

## Game Purpose

The game shall create the fantasy of piloting a nimble fighter through open sky and winning physics-driven dogfights. Success shall depend on controlling orientation and thrust while accounting for gravity, drag, momentum, altitude, and velocity; lining up weapon shots; surviving enemy attacks and hazards; and choosing aircraft parts whose handling, firepower, survivability, and weight tradeoffs suit the player's style.

# Functional Requirements

## Game Flow and Screens

- On normal startup, the game shall display a styled hangar/title screen rather than entering combat directly. The screen shall show the title, the currently configured player aircraft, its equipped loadout, and a control that leads to sortie selection. [V1]
- The player shall be able to move from the hangar to sortie selection, launch a sortie, complete or fail combat, view a debrief, and return to the hangar or sortie-selection flow without restarting the executable. Screen transitions shall remain visually coherent. [V2]
- Sortie selection shall expose at least six playable sorties and indicate which sortie the player is selecting. [D1, V1]
- After each completed or failed sortie, a debrief screen shall report total score, enemies destroyed, firing accuracy, damage taken, and each newly unlocked part earned during that sortie. The debrief shall provide a way to continue the game flow. [D5, V2]

## Player Flight and Controls

- During a sortie, the player shall control the aircraft's rotation with left/right directional input, apply thrust with an input action, and fire the equipped weapon with an input action. The implemented bindings shall be discoverable in-game. [M1, M2]
- The aircraft shall retain velocity and turn with inertia rather than changing position or direction instantaneously. Thrust shall accelerate it along its facing direction, gravity shall continuously accelerate it downward, and drag shall oppose its movement. [M1]
- Climbing shall consume kinetic energy and reduce speed, while diving shall increase speed. The player shall therefore be able to trade altitude and velocity through flight maneuvers. [M1]
- The playable area shall use one consistent, clearly communicated boundary model: either aircraft wrap across specified edges or the world uses bounded edges. The player and enemies shall not become irretrievably lost outside the playable combat area.
- A low-energy or stalled flight state shall have a visible warning indicator and shall recover when the aircraft regains sufficient speed through thrust and/or diving. [V4]
- Applying thrust shall produce visible exhaust, and changes in aircraft orientation shall be supported by a visible banking/turning animation. [V4, A3]

## Weapons, Combat, Damage, and Failure

- Firing shall launch visible projectiles from the aircraft in its current facing direction. Projectiles shall travel through the world rather than resolving as instantaneous invisible hits. [M2]
- A projectile collision with an enemy or targetable boss component shall apply damage and produce visible hit feedback such as sparks. Destroyed enemies shall be removed from combat and produce a visible explosion sequence. [M2, V4]
- The equipped weapon option shall determine weapon behavior; available weapon options shall include meaningful alternatives such as spread fire or homing shots. [M3, D3]
- The player aircraft shall have finite health. Enemy weapons, collisions, and applicable environmental hazards shall reduce health, and the HUD shall show the current health state. [M5, V3]
- Damage shall have visible aircraft states. A damaged aircraft shall emit visible smoke or an equivalent persistent damage effect before destruction. [M5, V4]
- When health reaches zero, the aircraft shall enter a visible crash/destruction animation, player control shall cease as appropriate to that sequence, and the sortie shall end in failure before transitioning to a debrief. [M5, D5]
- Combat shall maintain score, ammunition state, shots fired, shots hit, enemies destroyed, and damage taken so the HUD and debrief can display the required values. Accuracy shall be derived consistently from shots hit relative to shots fired, including a defined zero-shots-fired result. [D5, V3]

## Enemies, Encounters, and Objectives

- Enemy aircraft shall enter combat in deliberate formations or encounter groups rather than appearing only as an undifferentiated stream.
- The game shall provide at least four visually distinct enemy aircraft types with distinct flight or combat behaviors: dive bombers that perform diving attacks, circling aces that maneuver around the player, heavy gunships that emphasize durability and heavy fire, and fast interceptors that emphasize speed. Their differences shall affect how the player engages them, not only their labels or appearance. [D2]
- Enemies shall move within the same physics-oriented aerial context as the player, visibly maneuvering through climbs, dives, and turns as appropriate to their behavior.
- Each sortie shall define an objective and expose its current status on the HUD. Completing the objective shall end the sortie successfully; player destruction shall end it in failure. [D1, V3]
- The campaign shall contain at least six sorties with increasing challenge. Across the set, sorties shall differ in sky environment, enemy composition, and objective; they shall not differ solely by enemy count. [D1]
- The campaign shall include environmental hazards, including storms and flak towers. Hazards shall be identifiable before or while they threaten the player and shall have gameplay consequences such as damage or interference with flight.
- At least one boss encounter shall feature a large aircraft with multiple independently presented turrets, targetable weak points, and at least two distinct attack phases. Phase changes shall alter its attack behavior or vulnerability, and defeating the boss shall require attacks on its weak points rather than merely depleting an undifferentiated large-enemy health bar. [D4]

## Score, Unlocks, and Aircraft Customization

- Destroying enemies and completing objectives shall award score. The game shall preserve the score needed for milestone progression across the hangar, sorties, and debriefs during the campaign.
- Reaching defined score milestones shall unlock new aircraft parts. A newly reached milestone shall unlock its part once, and the debrief shall identify newly unlocked parts. [M3, D5]
- The hangar shall allow the player to inspect and equip unlocked parts in at least four categories: engine, wings, weapons, and armor. Each category shall contain multiple options. Locked options shall be visibly distinguishable and shall not be equippable before their milestone is reached. [M3, M4, D3]
- Part choices shall have meaningful, visible performance tradeoffs: engines shall affect thrust, wings shall affect turning, weapons shall affect firing behavior or firepower, and armor shall increase survivability while adding weight. Multiple options shall not be statistically or behaviorally identical. [M3, M4, D3]
- The hangar shall display the relevant aircraft statistics and update them immediately when an equipment selection changes. It shall also show weight and energy-related constraints or consequences so the player can understand how the loadout affects flight. [M4]
- Equipping a part shall visibly alter the displayed aircraft and its in-sortie appearance; category options shall use distinguishable authored visual components rather than being represented only by text or color changes. [M3, M4, D3]
- The performance values shown in the hangar shall correspond to the behavior of the equipped loadout during the next sortie.

## Combat HUD and Feedback

- During combat, a readable, non-overlapping HUD shall display speed, altitude, health, ammunition, score, and current objective status. Information shall remain legible against every sortie environment. [V3]
- The speed and altitude displays shall update from the aircraft's live flight state, health and ammunition shall update when consumed or changed, score shall update when earned, and objective status shall update as objective progress changes. [V3]
- Player thrust, weapon fire, projectile impacts, enemy destruction, player damage, and stalls shall each produce distinct visible feedback. Required feedback includes exhaust, sparks, explosion animation, damage smoke, and a stall warning. [V4]

## Visual and Presentation Requirements

- Hangar, menus, HUD, aircraft, and sky environments shall share a coherent aviation-themed art direction and palette. Placeholder art, mismatched styles, and raw default Godot controls shall not dominate the presentation. [A1]
- Primary visual elements—including the player aircraft, each enemy type, projectiles, clouds, hazards, bosses, and environmental scenery—shall use authored sprite or illustrated assets with distinct designs. Solid-color rectangles, untextured geometry, programmatic shapes, or text labels alone shall not serve as their final representation. [M1–M5, D1–D4, A2]
- Different sortie environments shall use visibly different authored scenery or illustrated elements, not only palette swaps or environment-name labels. Enemy types and part variants shall likewise have real asset differences. [D1–D3]
- The sky shall include animated visual life: aircraft banking, exhaust trails, multi-frame or visibly staged explosions, persistent damage smoke, and layered cloud parallax. [A3]
- UI controls and data panels shall use styled aviation-themed widgets, framed panels, instrument imagery, and/or a consistent custom font treatment. No required screen shall fall back to an entirely raw default Label/Button presentation. [V1–V4, A4]

## Robustness and State Rules

- Starting or restarting a sortie shall initialize combat-only state consistently, including player health, ammunition, objective progress, transient enemies, projectiles, and effects, while retaining campaign score, unlocks, and the equipped loadout.
- A sortie shall resolve only once. Success and player destruction shall not generate duplicate score awards, unlocks, or debrief transitions.
- Projectiles, destroyed actors, and expired effects shall be removed when no longer needed so repeated combat does not accumulate inactive objects.
- Every required screen and combat state shall remain usable at the project's configured window size, with no required control or HUD element clipped or hidden behind another element.

# Acceptance Criteria

1. Running `godot --headless --path /workspace/game --quit-after 5` exits with code 0 and produces no fatal errors. [BUILD]
2. Normal startup displays a styled aviation hangar/title screen containing the current plane/loadout and a sortie-selection control; it does not start directly in combat. [V1]
3. In a sortie, observable flight demonstrates retained momentum, thrust acceleration, gravity, drag, inertial turning, speed loss while climbing, and speed gain while diving. [M1]
4. The player can rotate, thrust, and fire; visible projectiles travel in the facing direction, hits visibly affect enemies, and destroyed enemies explode and award score. [M2, V4]
5. The player takes visible damage, enters a damaged/smoking state, and at zero health visibly crashes; the sortie then fails and reaches the debrief. [M5]
6. The hangar offers multiple options in each of engine, wings, weapons, and armor; selecting unlocked options visibly changes the aircraft and displayed statistics, including meaningful weight/energy consequences, and the chosen performance changes apply in combat. [M3, M4, D3]
7. Earning enough score crosses defined milestones, unlocks previously locked parts, reports them on the debrief, and permits them to be equipped afterward. [M3, D5]
8. At least six selectable and playable sorties differ in authored sky scenery, enemy compositions, and objectives, increase in challenge, and collectively include storms and flak towers. [D1]
9. Dive bombers, circling aces, heavy gunships, and fast interceptors are each visibly distinct and exhibit their specified different behaviors in combat. [D2]
10. A boss encounter presents a large aircraft with multiple turrets, targetable weak points, and at least two observably different attack phases; defeating it requires targeting weak points. [D4]
11. The combat HUD simultaneously and legibly shows live speed, altitude, health, ammunition, score, and objective status without overlap. [V3]
12. Completing or failing a sortie displays a debrief with score, enemies destroyed, accuracy, damage taken, and new unlocks, and the player can continue to the hangar or sortie flow without restarting the game. [D5, V2]
13. Thrust exhaust, banking, hit sparks, explosions, damage smoke, stall warnings, and cloud parallax are visibly present and animated. [V4, A3]
14. The hangar, all six or more environments, player plane, distinct enemy types, projectiles, hazards, boss, HUD, and menus use coherent authored sprite/illustrated assets and styled UI; required functionality is not represented solely by default widgets, plain text, solid fills, or untextured programmatic shapes. [A1, A2, A4]
