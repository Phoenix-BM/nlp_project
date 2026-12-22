# Overview

Dig Descent is a complete, shippable vertical-descent platformer for Godot 4. In each run, the player controls a diver falling through an endlessly generated shaft. The player fires downward to destroy terrain and enemies while the weapon's recoil temporarily slows or redirects the fall. The run becomes progressively faster and more hazardous with depth. Destroyed gem-bearing blocks and other rewarded kills provide gems whose value is affected by the current combo; gems can be spent at periodic mid-run shops. A run ends when health reaches zero, after which all run-specific progress is discarded and the player can begin again from the surface.

The game shall be designed and laid out for clear play at 1280x720. Its title screen, shaft environments, player, enemies, blocks, collectibles, shop, HUD, and results screen shall share a coherent vertical-descent art direction, unified palette, and clear visual hierarchy. Gameplay-critical elements shall use authored sprite, tile, pixel-art, or illustrated assets rather than relying on untextured geometry, solid-color programmatic shapes, placeholder labels, or default Godot widgets.

## Game Purpose

The game shall create escalating risk during a continuous downward plunge. The player must balance downward progress, horizontal steering and hazard avoidance, downward attacks, recoil-assisted movement, combo preservation, gem collection, and upgrade purchases. The central skill is using one weapon as both an offensive tool and a movement tool while adapting to increasingly dense procedural encounters. There is no persistent run progression: death returns the player to the surface with no gems or upgrades carried into the next run; only the recorded high score persists.

# Functional Requirements

## Application States and Run Flow

- **FR-01 — Title state:** On launch, the game shall show a styled title screen containing the name **Dig Descent**, the recorded high score, thematic artwork, and an operable Start button. Gameplay shall not begin before Start is activated. [V1]
- **FR-02 — Starting a run:** Activating Start shall initialize a new run at the surface, reset all run-specific values, and begin the descent immediately. Run-specific values include health, gems, combo, maximum combo, depth, enemies killed, and purchased upgrades. [V2]
- **FR-03 — Continuous state flow:** The game shall support the complete flow `title -> descent gameplay -> shop encounter(s) -> continued descent -> game over -> retry or title` without requiring the application to be restarted. Transitions shall not expose broken, empty, or default-engine screens. [V2]
- **FR-04 — End of run:** When player health reaches zero, active descent gameplay shall stop and the game-over state shall appear. [M3, D5]
- **FR-05 — Results:** The game-over screen shall show the actual depth reached, gems collected during the run, maximum combo achieved, and enemies killed, together with an operable Retry button. [D5]
- **FR-06 — Retry and persistence:** Retry shall start a fresh run from the surface with no gems, upgrades, or other run benefits retained. The high score displayed on the title screen shall be updated when the completed run exceeds it. A route back to the title screen shall also be available from the post-run flow. [V1, V2]

## Player Movement, Weapon, and Collision

- **FR-07 — Falling:** During active gameplay, the diver shall continuously move downward under gravity. The player shall be able to steer within the shaft while falling so hazards and landing surfaces can be approached or avoided. [M1]
- **FR-08 — Downward fire:** Activating the fire input shall launch a visible projectile beneath the diver. Projectiles shall travel downward and interact with valid targets below the player. [M1]
- **FR-09 — Recoil:** Every valid shot shall apply a visible upward impulse to the diver. This impulse shall measurably slow the current descent or alter the diver's trajectory; it shall not be cosmetic only. Shooting feedback shall include both recoil motion and a muzzle flash. [M1, A4]
- **FR-10 — Terrain interaction:** Projectiles shall destroy soft blocks and gem blocks but shall not destroy hard blocks. Projectile contact with an enemy shall damage or kill that enemy according to its implemented durability. [M1, D2]
- **FR-11 — Landing:** The diver shall be able to land on valid platform surfaces. Landing shall provide a stable safe moment and shall reset the current combo immediately. [M2]
- **FR-12 — Damage:** Contact with an enemy, spikes, or the top edge of the screen shall remove health. After taking nonfatal contact damage, the implementation shall prevent one continuous overlap from draining the entire health pool instantaneously, such as by separating the player or applying a brief damage cooldown. [M3]
- **FR-13 — Health:** The diver shall have a finite, visible health value. Health shall never exceed its implemented maximum, and reaching zero shall end the run. [M3, V3]

## Combo, Gems, and Run Statistics

- **FR-14 — Combo accumulation:** Destroying an enemy or a destructible block while airborne shall increment the current combo. Consecutive qualifying destructions shall accumulate until the diver lands. [M2]
- **FR-15 — Combo reset:** Landing on a platform shall reset the current combo to its base state. Taking damage or entering a shop shall not silently reset it unless the diver also lands. [M2]
- **FR-16 — Gem multiplier:** The current combo shall apply an increasing multiplier to the value of gems awarded or collected. A higher combo must yield more gem currency for an otherwise equivalent gem reward than the base combo does. The displayed gem count shall reflect the multiplied award. [M2]
- **FR-17 — Gem collection:** Destroying gem blocks shall release visible collectible gems. Collected gems shall add currency to the current run and be available for shop purchases. Gems shall have an authored sparkle animation or equivalent animated highlight. [D2, A4]
- **FR-18 — Statistics:** The game shall continuously track current depth, current gems, current combo, maximum combo reached, enemies killed, and the run's score/high-score metric. Enemy kills shall increment only when an enemy is defeated during the current run. [D5, V1, V3]

## Procedural Shaft and Content

- **FR-19 — Procedural generation:** Each new run shall generate a different arrangement of platforms, enemies, blocks, and hazards. Variation shall affect the playable layout and encounter sequence rather than only decoration, while preserving a traversable downward route. [M4]
- **FR-20 — Endless assembly:** New shaft content shall be assembled ahead of the descending player and obsolete content may be removed after it leaves play. Generation shall continue for as long as the player survives; the game shall not expose an unintended empty end. [M4]
- **FR-21 — Terrain types:** The shaft shall contain at least four mechanically and visually distinct terrain types: destructible soft blocks, indestructible hard blocks, spike hazard blocks that damage on contact, and destructible gem blocks that release currency. Their silhouettes, textures, or authored tile art shall let players distinguish their behavior without depending only on text labels or simple color swaps. [D2]
- **FR-22 — Enemy variety:** At least three visually distinct enemy types shall occur: horizontal drifters that traverse laterally, vertical bouncers that move up and down, and chasers that steer toward the diver. Their movement patterns shall create meaningfully different avoidance or attack decisions. [D1]
- **FR-23 — Enemy defeat feedback:** Defeated enemies shall be removed from play, count toward the kill/combo systems, and show an authored explosion or equivalent destruction animation rather than disappearing silently. [M2, D1, A4]
- **FR-24 — Depth tiers:** At least three depth tiers shall be observable during a run. Crossing tier thresholds shall change the environment's authored background/tile theme and shall increase difficulty through faster scrolling/descent pressure and denser hazard placement. Tier changes shall affect both presentation and gameplay. [D3, A2]
- **FR-25 — Difficulty validity:** Increased hazard density shall not eliminate all navigable routes or create unavoidable damage at generation time. Player, projectiles, enemies, all block types, gems, and hazards shall remain visually distinguishable from every tier background. [D3, V4]

## Shops and Upgrades

- **FR-26 — Shop frequency:** A recognizable shop platform shall be inserted periodically, every few depth tiers, as part of the procedural descent. Reaching it shall present a mid-run shop and allow the player a safe opportunity to evaluate purchases before continuing downward. [M5, V2]
- **FR-27 — Shop inventory:** Each shop encounter shall offer three purchasable choices drawn from the supported upgrades: weapon spread, fire rate, health refill, and shield. Price, effect, and affordability shall be readable for every offered choice. [M5]
- **FR-28 — Purchase rules:** A purchase shall succeed only when the player has at least the displayed gem cost. A successful purchase shall deduct exactly that cost and apply its effect immediately; an unaffordable purchase shall leave currency and state unchanged and provide visible feedback. [M5]
- **FR-29 — Upgrade effects:** Upgrade categories shall have observable mechanical effects: weapon spread increases the number or angular coverage of downward projectiles; fire rate reduces the interval between allowed shots; health refill restores health without exceeding maximum health; and shield provides a visible defensive benefit by preventing at least one otherwise valid damage event. [M5, D4]
- **FR-30 — Mechanical categories:** Across the shop system, at least three distinct gameplay categories shall be represented: an offensive weapon modification, a defensive option, and a utility/sustain option. At least three distinct upgrade options shall be available during play, and no upgrade may be cosmetic only. [D4]
- **FR-31 — Shop feedback and exit:** Purchase success and the resulting upgrade shall be visually confirmed. Entering and leaving a shop shall use a visible transition animation, and the player shall be able to continue the same run afterward with health, gems, statistics, combo state subject to landing, and purchased effects preserved. [V2, A4]

## HUD, Presentation, and Feedback

- **FR-32 — Gameplay HUD:** During descent, a styled HUD shall continuously show health, gem count, current combo, and depth. It shall remain readable at 1280x720 and occupy screen-edge regions so it does not obscure the principal movement and hazard area. [V3, A3]
- **FR-33 — Combo feedback:** The combo indicator shall update immediately after each qualifying destruction and visibly pulse or animate on increment. Landing shall visibly return it to the base state. [M2, A4]
- **FR-34 — Visual readability:** The diver, projectiles, enemies, soft blocks, hard blocks, spike blocks, gem blocks, and collectible gems shall each have distinct authored visuals, legible silhouettes, and sufficient contrast against all backgrounds at 1280x720. [V4, A2]
- **FR-35 — Cohesive art:** Title artwork, shaft themes, character and enemy sprites, terrain tiles, shop presentation, HUD chrome, and game-over presentation shall use a consistent visual style and hierarchy. Raw default Godot controls shall not be visible in the shipped presentation. [A1, A3]
- **FR-36 — State-change feedback:** Shooting, recoil, enemy defeat, combo increase, gem availability/collection, damage, purchases, tier changes, and shop entry/exit shall each provide immediate visual feedback. Required authored animations include muzzle flash and recoil motion, enemy destruction, combo pulse, gem sparkle, and shop transitions. [A4]

# Acceptance Criteria

- **AC-01 — Build gate:** Opening `/workspace/game/` with Godot 4 and running `godot --headless --path /workspace/game --quit-after 5` exits with status 0 and reports no fatal errors.
- **AC-02 — Title and start:** Launching the game at 1280x720 first displays themed artwork, **Dig Descent**, a high-score value, and a styled Start button. Activating Start begins a fresh falling run without relaunching the application. [FR-01–FR-03]
- **AC-03 — Weapon as movement:** During a fall, firing produces a downward projectile and muzzle flash, applies a clearly observable upward displacement or descent slowdown, destroys a soft block on impact, and fails to destroy a hard block. [FR-07–FR-10]
- **AC-04 — Combo economy:** Destroying multiple enemies or destructible blocks before landing raises the visible combo; an equivalent gem reward at the raised combo increases the gem count by more than it does at base combo; landing resets the displayed combo. [FR-11, FR-14–FR-17, FR-33]
- **AC-05 — Damage and death:** Separate contacts with an enemy, spikes, and the top screen edge each reduce visible health. Reducing health to zero stops gameplay and opens the results screen. [FR-12, FR-13]
- **AC-06 — Procedural replay:** Starting at least two fresh runs produces observably different platform, enemy, block, and hazard arrangements while retaining a traversable descending route in each. [FR-19, FR-20, FR-25]
- **AC-07 — Terrain set:** Gameplay visibly contains soft, hard, spike, and gem blocks; testing projectile and player interactions confirms their four distinct behaviors. Gem blocks release collectible currency. [FR-10, FR-17, FR-21]
- **AC-08 — Enemy set:** During play, horizontal drifters, vertical bouncers, and chasers are visually distinct and demonstrate lateral, vertical, and player-seeking movement respectively. Enemy defeat produces an animation and updates combo and enemy-kill statistics. [FR-22, FR-23]
- **AC-09 — Tier escalation:** Continued descent reveals at least three visually distinct environment tiers. Later tiers scroll faster and contain a higher hazard density than the first tier while gameplay elements remain readable. [FR-24, FR-25, FR-34]
- **AC-10 — Shop operation:** A periodic shop platform presents three choices from spread, fire rate, health refill, and shield, with readable prices and effects. An affordable purchase deducts gems and visibly changes gameplay; an unaffordable purchase does not alter currency or upgrades. Across available choices, offensive, defensive, and utility/sustain categories are represented. [FR-26–FR-31]
- **AC-11 — HUD and feedback:** Throughout gameplay the styled HUD shows health, gems, combo, and depth without covering the central play space. Muzzle flash/recoil, enemy destruction, combo pulse, gem sparkle, damage response, and shop transitions are visible at their corresponding events. [FR-32–FR-36]
- **AC-12 — Results accuracy:** After a controlled run, the game-over screen values for depth, collected gems, maximum combo, and enemies killed match the values observed during that run, and Retry starts a zeroed run from the surface. [FR-05, FR-06, FR-18]
- **AC-13 — Complete flow:** A tester can navigate title, gameplay, a shop encounter, continued gameplay, game over, retry, and return to title without restarting the executable or encountering a broken transition. [FR-03, FR-31]
- **AC-14 — Art and UI quality:** At 1280x720, all critical entities and terrain types are distinguishable against every tier, the title/gameplay/shop/results screens share one authored art direction, and no primary interface is presented using raw default widgets, plain placeholder labels, or untextured solid geometry. [FR-34–FR-36]
