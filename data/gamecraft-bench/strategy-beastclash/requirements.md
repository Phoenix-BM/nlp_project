# Overview

**Product:** Strategy: Beast Clash  
**Engine and location:** Godot 4 project at `/workspace/game/`  
**Game form:** A complete, polished, single-lane real-time strategy micro-game.

The game depicts a lively but fierce war between animal kingdoms on a side-view savanna-and-jungle frontier. The player selects a kingdom, manages food, deploys autonomous creatures, grows through combat, evolves into stronger eras, and attempts to destroy the opposing den before the enemy destroys the player's den.

The implementation shall use a coherent authored visual style across creatures, dens, terrain, interface, icons, effects, and all screens. Primary game elements shall use illustrated, hand-drawn, or pixel-art assets rather than default Godot controls, plain rectangles, untextured geometry, or indistinct colored shapes.

## Game Purpose

The player shall win through strategic economic and deployment decisions rather than direct creature control. Meaningful decisions shall include when to spend or save food, which creature role to deploy, when to invest in gatherers, and how to prepare for evolution. Armies shall reward cooperation between blockers, ranged attackers, and gatherers, while an escalating computer opponent prevents one static deployment plan from remaining sufficient throughout a battle.

# Functional Requirements

## 1. Application Flow

- **FR-1.1:** Launching the project shall present a styled title screen from which the player can begin a game.
- **FR-1.2:** Beginning a game shall open a kingdom-selection screen before entering battle.
- **FR-1.3:** The selection screen shall offer at least three named animal kingdoms. Each option shall have distinct authored artwork and shall communicate its fighting temperament.
- **FR-1.4:** Each kingdom shall differ from the others through at least two observable gameplay properties, selected from creature roster, creature costs, food economy, evolution path, and battle tempo. Kingdoms shall not be cosmetic reskins.
- **FR-1.5:** Selecting a kingdom shall configure the player's faction and start the battle.
- **FR-1.6:** Destroying the enemy den shall stop battle play and open a styled result screen with an unmistakable victory message.
- **FR-1.7:** Destruction of the player's den shall stop battle play and open a styled result screen with an unmistakable defeat message.
- **FR-1.8:** The result screen shall allow the player to start another battle and shall provide a route back to the title flow without relaunching the executable.

## 2. Battlefield and Sides

- **FR-2.1:** A battle shall take place on one side-scrolling, side-on lane bounded by the player's den at one end and the enemy den at the other.
- **FR-2.2:** The lane shall use textured or illustrated savanna-and-jungle terrain with visible surface detail. Each den shall be an illustrated structure visibly separate from the terrain.
- **FR-2.3:** The player's den, creatures, and deployment area shall be immediately distinguishable from the enemy den, creatures, and deployment area through faction-specific silhouettes and artwork, not merely text or tint changes.
- **FR-2.4:** The battlefield and interface shall occupy framed, non-overlapping regions. Interface panels shall not obscure the active lane.
- **FR-2.5:** Both dens shall have health. Damage shall visibly reduce the corresponding den-health display, and zero health shall trigger the appropriate battle result.

## 3. Food Economy and Deployment

- **FR-3.1:** The player shall have a numeric food resource that increases automatically over battle time.
- **FR-3.2:** Gatherer creatures shall improve or supplement the player's food generation while performing their economy role.
- **FR-3.3:** The battle interface shall provide a deployment control for every currently unlocked player creature. Each control shall show the creature's distinct icon or artwork and food cost.
- **FR-3.4:** Activating an affordable deployment control shall subtract exactly that creature's displayed cost, spawn the creature at the player's den, and visibly begin its movement into the lane.
- **FR-3.5:** A creature shall not spawn when its cost exceeds the player's current food. The relevant control shall show an immediate, clear refusal such as a disabled state, red flash, or short message.
- **FR-3.6:** The food counter and deployment-control affordability states shall update whenever food is gained or spent.

## 4. Creature Roles and Autonomous Movement

- **FR-4.1:** The player shall be able to field at least three functionally and visually distinct creature types: a front-line blocker, a ranged attacker, and an economy gatherer.
- **FR-4.2:** Creature types shall have different silhouettes or sprites, costs, and behaviors; recoloring one common sprite is insufficient.
- **FR-4.3:** Blockers shall be comparatively suited to absorbing damage and holding opposing units at the front line.
- **FR-4.4:** Ranged attackers shall attack from behind friendly front-line units at a distance, making their placement behind blockers tactically useful.
- **FR-4.5:** Gatherers shall make a visible contribution to food production and shall represent an economic investment distinct from the blocker and ranged roles.
- **FR-4.6:** Once deployed, creatures shall be controlled by the game rather than directly piloted by the player. They shall continuously traverse intermediate lane positions toward the opposing den until combat, death, or battle end interrupts them.
- **FR-4.7:** Creatures shall not teleport across the lane or pass through active opposing front-line creatures.

## 5. Combat and Front Line

- **FR-5.1:** When opposing creatures enter their valid attack ranges, they shall engage. Melee/front-line units shall stop or visibly slow while fighting; ranged units may attack from their defined distance.
- **FR-5.2:** Every creature shall have health that decreases when it receives valid attacks.
- **FR-5.3:** Attacks and hits shall have persistent visual feedback across multiple frames, using suitable combinations of attack animation, projectile motion, impact flashes, damage numbers, health-bar changes, particles, or screen shake.
- **FR-5.4:** A creature reaching zero health shall cease participating, play a visible death effect such as a fade, shrink, or particle burst, and then be removed.
- **FR-5.5:** Surviving units shall resume advancing after opposition is removed, causing the visible front line to move toward the side that is losing engagements.
- **FR-5.6:** A creature reaching an enemy den shall be able to attack it using the same readable attack and damage-feedback principles.
- **FR-5.7:** Defeating enemy creatures shall contribute to the player's growth/evolution progress.

## 6. Computer Opponent

- **FR-6.1:** The computer opponent shall automatically spend its own battle economy or equivalent deployment budget to field creatures from its den.
- **FR-6.2:** Enemy forces shall include a mix of battlefield roles rather than repeatedly spawning one equivalent unit.
- **FR-6.3:** Enemy pressure shall increase as a battle progresses through higher deployment frequency, greater unit count, stronger units, evolution, or a combination of these observable changes.
- **FR-6.4:** Enemy unit artwork and behavior shall be visibly different from the player's units; enemy content shall not consist solely of renamed, recolored, or statistically altered copies with identical appearance and behavior.
- **FR-6.5:** Enemy units shall use the same lane, collision, combat, health, death, and den-attack rules applicable to player units.

## 7. Growth and Evolution

- **FR-7.1:** The battle shall display the player's current era and a growth meter with its current progress and next threshold.
- **FR-7.2:** Growth progress shall visibly increase from combat victories; it may additionally increase with time, but time alone shall not replace the combat-growth relationship.
- **FR-7.3:** Reaching a threshold shall automatically advance the kingdom to a new era. At least one such transition shall be reachable and observable during ordinary play.
- **FR-7.4:** Evolution shall visibly update the era indicator and the player's den and shall unlock at least one new creature or role combination.
- **FR-7.5:** The newly available later-era content shall be both visually grander and meaningfully stronger than opening-era creatures. At least two clear power tiers shall be represented by distinct artwork, silhouettes, and tactical capabilities, not by a hidden statistic or label alone.
- **FR-7.6:** Evolution shall expand the player's tactical roster rather than remove all usefulness or availability of earlier choices.
- **FR-7.7:** Evolution feedback shall persist across multiple frames and shall include a noticeable transition such as animation, particles, glow, den transformation, or screen shake.

## 8. Battle HUD and Feedback

- **FR-8.1:** Throughout active battle, the current food amount, growth/era progress, player-den health, and enemy-den health shall remain visible without opening another view.
- **FR-8.2:** Food, evolution progress, and den health shall occupy distinct, readable, non-overlapping HUD regions.
- **FR-8.3:** The HUD, deployment controls, and result screens shall use consistent themed chrome, custom panel backgrounds or illustrated frames, iconography, and a styled or custom font. No primary control or display shall appear as an unstyled default Godot widget.
- **FR-8.4:** Resource changes, health changes, unit deployment, rejected purchases, evolution, and battle results shall each have immediate visual feedback. Important state changes shall remain observable across multiple rendered frames rather than appearing only as a momentary or disconnected text label.
- **FR-8.5:** Result transitions shall be animated and shall clearly separate the ended battle state from the result state.

## 9. Animation, Atmosphere, and Presentation

- **FR-9.1:** All in-battle creatures shall use authored animal or creature sprites and shall visibly animate or move during marching, attacking, taking hits, and dying.
- **FR-9.2:** Movement, attacks, deaths, den damage, evolution, food/health display changes, and screen transitions shall use animation, tweening, particles, shake, or another multi-frame effect instead of relying solely on instant state changes.
- **FR-9.3:** The battlefield shall include continuous ambient life, such as drifting particles, swaying foliage, moving atmospheric layers, or pulsing den details.
- **FR-9.4:** Creatures, dens, terrain, interface frames, icons, effects, and screens shall share a coherent palette and a lively-but-fierce animal-war art direction.
- **FR-9.5:** Later-era apex creatures shall feel substantially larger or more imposing than opening critters through scale, silhouette, animation, effects, or a combination of these treatments without compromising HUD readability.

## 10. Runtime Quality

- **FR-10.1:** The deliverable shall be a playable Godot 4 project located at `/workspace/game/`, not a disconnected prototype or static presentation.
- **FR-10.2:** The title, selection, battle, victory, defeat, replay, and return flows shall operate in one application session.
- **FR-10.3:** The project shall launch headlessly with `godot --headless --path /workspace/game --quit-after 5`, exit with code 0, and emit no fatal errors.

# Acceptance Criteria

- **AC-1 (M1):** In battle, food is always visible and changes over time. Deploying a unit reduces food by its displayed cost. Attempting an unaffordable deployment produces a clear refusal and no unit.
- **AC-2 (M2):** A player action spawns a creature at the player den, and consecutive observed frames show that creature autonomously advancing through intermediate positions toward the enemy den.
- **AC-3 (M3):** Opposing creatures stop or slow when they meet, lose visible health, produce multi-frame attack/hit feedback, and play a removal effect at zero health. Victorious survivors advance, visibly shifting the front line.
- **AC-4 (M4):** A visible growth meter advances from combat, crosses a reachable threshold, changes the era and den presentation, and unlocks stronger playable content.
- **AC-5 (M5):** Without restarting, a tester can traverse title, choose a kingdom, enter battle, reach either victory by destroying the enemy den or defeat by losing the player den, see the matching styled result, and start or navigate to another battle.
- **AC-6 (D1):** The selection screen contains at least three named kingdoms with distinct authored art and temperaments. Comparing their battles reveals at least two gameplay differences per kingdom; their distinctions are not cosmetic only.
- **AC-7 (D2):** At least one blocker, ranged attacker, and gatherer are deployable. Their buttons show different art and food costs, their in-battle silhouettes differ, and observation confirms their respective defense, ranged-damage, and economy behaviors.
- **AC-8 (D3):** The opponent visibly deploys distinguishable enemy creatures throughout battle, fields a mix, and becomes more dangerous later through additional or stronger forces.
- **AC-9 (D4):** Two or more power tiers are observable. Evolution adds a visually grander, tactically distinct, stronger creature or role combination while leaving the roster broader than a simple hidden-stat upgrade.
- **AC-10 (V1):** A battle screenshot shows current food, evolution/era progress, and both den-health values simultaneously in distinct, styled, non-overlapping regions.
- **AC-11 (V2):** A battle screenshot allows the player side, enemy side, both distinct dens, active lane, and separated HUD panels to be identified without relying only on labels.
- **AC-12 (V3):** Multi-frame observation captures all four feedback cases: a deployed creature appearing and moving, combat impact/damage, evolution state change, and refusal of an unaffordable purchase.
- **AC-13 (A1):** The complete game uses a consistent lively-but-fierce animal-war visual language; no primary element is an unthemed placeholder, plain solid block, or default Godot presentation.
- **AC-14 (A2):** Every in-battle creature is represented by authored animal/monster sprite art, with distinct type and tier silhouettes rather than primitives, blobs, or recolors of one sprite.
- **AC-15 (A3):** The lane contains detailed illustrated or textured savanna/jungle terrain, and both dens are illustrated structures visibly distinct from the ground and from each other.
- **AC-16 (A4):** Food, evolution, den health, deployment controls, kingdom selection, title, and results all use consistent themed panels, frames, icons, and styled typography; no primary widget retains default Godot styling.
- **AC-17 (A5):** Sampled frames show motion or effects for marching, attacking, death, evolution, resource/health updates, and result transitions, plus at least one continuously animated ambient battlefield element.
- **AC-18 (BUILD):** Running `godot --headless --path /workspace/game --quit-after 5` completes with exit code 0 and no fatal error.
