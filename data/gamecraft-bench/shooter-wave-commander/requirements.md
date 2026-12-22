# Overview

Wave Commander is a complete 2D wave-defense shooter for Godot 4. The player controls a lone mobile defender near the center of a bounded arena, aims freely in 360 degrees, and survives increasingly complex enemy assaults. A full run contains 20 waves, with a boss encounter on every fifth wave. Between cleared waves, the player spends earned currency on weapon improvements, defense, deployable mines, and limited-use airstrikes. The game must provide a continuous, polished flow from title screen through combat and upgrade phases to a results screen.

The implementation must use a coherent military-action visual language throughout. Core characters, enemy variants, projectiles, arena elements, upgrade icons, and major interface imagery must use authored sprite or illustrated assets rather than relying on plain geometric primitives, solid-color placeholders, or default Godot controls.

## Game Purpose

The game must create pressure through two linked decisions: moment-to-moment positioning and target selection during combat, and limited-resource spending between waves. Later waves must demand adaptation by combining different enemy roles, spawn directions, formations, boss phases, and arena conditions. Victory is achieved by clearing wave 20; defeat occurs when the player's health or shield is depleted.

# Functional Requirements

## 1. Application Flow and Game States

- **FR-1.1 — Startup:** Normal startup must open a styled, military-themed title screen displaying the name **Wave Commander**, military imagery, difficulty choices, and a deploy/start control. It must not start directly in combat.
- **FR-1.2 — Difficulty selection:** The player must select a difficulty before deployment. Difficulty choices must produce an observable gameplay difference through documented balance parameters such as enemy durability, enemy damage, enemy count, or earned currency; the selected difficulty applies for the complete run.
- **FR-1.3 — Continuous flow:** Without restarting the executable, the game must progress through title screen, wave announcement, combat, between-wave shop, subsequent regular or boss waves, and results. Transitions must preserve run statistics, currency, upgrades, health/shield state, consumables, and selected difficulty.
- **FR-1.4 — Run completion:** Clearing wave 20 must end the run in victory. Depleting player health/shield at any point must end the run in defeat. Both outcomes must open the results screen.
- **FR-1.5 — Replay:** The results screen must offer a clear way to begin another run and a way to return to the title screen; starting a new run must reset run-specific combat, economy, upgrade, and statistics state.

## 2. Player Control and Combat

- **FR-2.1 — Movement:** During combat, WASD input must move the player freely on both axes. Movement must remain within the current playable arena boundary and must allow the player to dodge enemy contact, projectiles, and hazards.
- **FR-2.2 — Aiming:** The player's weapon must continuously orient toward the mouse cursor with unrestricted 360-degree aiming; aim must not be quantized to cardinal directions.
- **FR-2.3 — Firing:** Holding or pressing the primary mouse button must fire toward the current cursor direction, subject to the weapon's current fire-rate, damage, and spread values. Player projectiles must collide with valid enemies and apply damage.
- **FR-2.4 — Combat feedback:** Every shot must have visible muzzle feedback and a visible projectile or trail. Enemy destruction must produce an explosion effect. A successful hit must provide visible target feedback, and player damage must produce a visible hit flash or equivalent unmistakable effect.
- **FR-2.5 — Observable upgrades:** Fire-rate upgrades must shorten the delay between shots, damage upgrades must increase damage dealt, and spread upgrades must visibly alter the projectile pattern. Weapon appearance and/or firing effects must visibly reflect acquired weapon upgrades.
- **FR-2.6 — Player survivability:** The player must have a finite, HUD-visible health or shield pool. Enemy attacks, enemy projectiles, contact, and active hazards must reduce it as applicable. It must never fall below zero, and reaching zero must immediately stop active combat and transition to defeat results.

## 3. Waves, Escalation, and Formations

- **FR-3.1 — Structured waves:** Enemies must spawn as finite, authored wave groups. A combat wave is cleared only after its scheduled enemies have spawned and all remaining enemies from that wave have been destroyed or otherwise removed by player combat abilities.
- **FR-3.2 — Announcement:** Before each combat wave becomes active, a prominent animated announcement must identify the wave number and identify boss waves. The player must have a brief opportunity to perceive the announcement before enemies engage.
- **FR-3.3 — Escalation:** Across waves, enemy count, enemy-role variety, and formation complexity must trend upward. Later waves must not merely repeat wave 1 with different labels.
- **FR-3.4 — First wave:** Wave 1 must use simple enemies approaching primarily from one direction, establishing movement, aiming, and firing before complex formations are introduced.
- **FR-3.5 — Formation set:** Across a full run, waves must include all of the following distinguishable patterns: a single-direction rush, a two-sided pincer attack, a simultaneous surrounding swarm, and a shielded column with support units positioned behind the shielded front line.
- **FR-3.6 — Multi-direction pressure:** At least some non-boss waves must attack from multiple arena edges or directions simultaneously.
- **FR-3.7 — Arena evolution:** Between selected waves, the arena must visibly change through at least one of these authored conditions: added cover, activated hazard zones, or a reduced playable boundary. Any active condition must have clear visual telegraphing, must preserve a navigable area, and must not place the player inside impassable geometry when activated.

## 4. Enemy Roles

The game must contain at least five mechanically and visually distinct regular enemy types. Different types require distinct authored sprite designs, silhouettes, or animations—not only color swaps or labels—and must exhibit the following behaviors:

- **FR-4.1 — Rusher:** Rapidly closes distance and attacks at short range or by contact.
- **FR-4.2 — Ranged shooter:** Attempts to engage from a distance and fires avoidable projectiles toward the player.
- **FR-4.3 — Shielded tank:** Advances slowly, has substantially greater survivability than basic enemies, and visibly uses shielding or armor to protect itself or enemies behind it.
- **FR-4.4 — Splitter:** On destruction, visibly divides into multiple weaker hostile units that remain part of the current wave.
- **FR-4.5 — Support unit:** Assists nearby enemies through a visible effect such as healing, shielding, or strengthening them, making it a distinct priority target.
- **FR-4.6 — Readability:** Enemy attacks and support effects must be visually telegraphed. Enemy projectiles and harmful effects must be distinguishable from player projectiles and beneficial effects.

## 5. Boss Waves

- **FR-5.1 — Schedule:** Waves 5, 10, 15, and 20 must be boss waves.
- **FR-5.2 — Boss identity:** Each boss wave must include a large, visually distinct boss plus support or escort units. A boss must have greater durability than regular enemies and require sustained focused fire; scaling or variants may increase difficulty on later boss waves.
- **FR-5.3 — Multiple phases:** Each boss encounter must have at least two behaviorally distinct attack phases. Crossing a defined health threshold must trigger a clearly animated phase transition and change the boss's attack pattern, attack cadence, movement, summoned support, or another observable combat behavior.
- **FR-5.4 — Boss clarity:** Boss presence, remaining durability, and phase transition must be readable during combat. Defeating only the boss does not clear the wave while its required escorts or support units remain.

## 6. Currency, Shop, and Upgrades

- **FR-6.1 — Earnings:** Destroying enemies must award currency, with the updated total visible during combat and in the shop. Currency and purchased upgrades persist for the current run only.
- **FR-6.2 — Shop timing:** Clearing waves 1–19 must enter a brief between-wave shop before the next wave. Combat spawning and hostile attacks must be paused during this phase.
- **FR-6.3 — Shop information:** Each shop option must use a distinct authored icon and display its name, effect, current level or inventory count where relevant, and price. Unaffordable purchases must be visibly disabled or rejected without deducting currency.
- **FR-6.4 — Resource tension:** Prices and rewards must be balanced so the player cannot purchase every offered improvement after every wave, requiring tradeoffs between offense, defense, deployables, and special abilities.
- **FR-6.5 — Fire-rate upgrade:** A purchasable, stackable weapon upgrade must increase firing frequency in later combat.
- **FR-6.6 — Damage upgrade:** A purchasable, stackable weapon upgrade must increase per-hit damage in later combat.
- **FR-6.7 — Spread upgrade:** A purchasable weapon upgrade must add or widen a visible multi-projectile firing pattern in later combat while retaining aiming toward the cursor.
- **FR-6.8 — Shield repair:** A purchasable defense option must immediately restore a stated amount of player health/shield, capped at its maximum.
- **FR-6.9 — Deployable mines:** A purchasable consumable must add mine inventory. During combat, the player must be able to deploy a mine using an on-screen documented input; it must remain at a valid arena position, visibly arm, and damage or destroy enemies that enter its trigger area. Deployment must consume one mine and be prevented at zero inventory.
- **FR-6.10 — Airstrike charges:** A purchasable consumable must add limited airstrike charges. The current number of charges and activation input must be shown in the HUD.
- **FR-6.11 — Purchase tracking:** Every successful upgrade or consumable purchase must increment the run's upgrades-purchased statistic. A purchase must deduct its displayed price exactly once and immediately update all affected UI.
- **FR-6.12 — Continue control:** The player must explicitly leave the shop using a visible continue/deploy control; doing so starts the next wave announcement.

## 7. Airstrike Special Ability

- **FR-7.1 — Activation:** During active combat, the player may trigger an airstrike using the input named in the HUD if at least one charge is available. A successful activation must consume exactly one charge; activation at zero charges must not fire the ability.
- **FR-7.2 — Effect:** The airstrike must destroy all currently active regular enemies on screen. It must also provide meaningful benefit against a boss without bypassing the intended sustained boss fight; the chosen boss interaction must be consistent and communicated through damage feedback.
- **FR-7.3 — Presentation:** Activation must produce a dramatic, arena-wide authored visual sequence, such as targeting indicators followed by strike sweeps and explosions. The effect must be clearly more prominent than a normal shot or kill explosion.
- **FR-7.4 — Wave integrity:** Enemies destroyed by the airstrike must count toward destroyed-enemy statistics and wave completion. It must not consume enemies that have not yet spawned or skip required boss phases.

## 8. HUD and Information Design

- **FR-8.1 — Required HUD data:** During combat, the HUD must continuously show player health/shield, current wave out of 20, remaining/current-wave enemy count, currency, airstrike charges, and mine inventory where applicable.
- **FR-8.2 — Layout:** HUD elements must occupy readable, non-overlapping screen regions and must not obscure the player's immediate combat area. Values must update promptly when their underlying state changes.
- **FR-8.3 — Visual styling:** HUD, shop, title, announcements, and results must use consistently styled military frames, tactical motifs, custom typography and/or authored interface art. Raw default Godot Label, Button, and panel styling is not acceptable for the final presentation.

## 9. Results and Statistics

- **FR-9.1 — Results content:** The victory or defeat results screen must clearly identify the outcome and show waves survived, total enemies destroyed, total upgrades purchased, and highest wave reached.
- **FR-9.2 — Definitions:** “Enemies destroyed” includes regular enemies, spawned splitter children, support units, and bosses credited to the player or an owned ability. “Upgrades purchased” counts every successful shop transaction, including repeat levels and consumable purchases. “Highest wave reached” is the greatest wave whose combat phase began. “Waves survived” is the number of waves fully cleared.
- **FR-9.3 — Persistence:** Highest wave reached must be retained across runs for the current installation and shown on the results screen; the current run's other displayed statistics must reflect only that run.

## 10. Visual and Animation Requirements

- **FR-10.1 — Coherent art direction:** Title, arena, player, enemies, bosses, projectiles, cover, hazards, HUD, shop, upgrade icons, announcements, and results must share a consistent military-action palette, rendering style, and level of finish.
- **FR-10.2 — Authored gameplay assets:** The player, each enemy role, bosses, projectiles, arena elements, and upgrade icons must be represented by real sprite, pixel-art, or illustrated assets with distinct designs. Programmatic shapes may support effects or collision/debugging but must not be the primary visible representation.
- **FR-10.3 — Animation coverage:** The presentation must include enemy movement animation, projectile trails, explosion particles or animated explosions, animated wave-start effects, player hit feedback, and animated boss phase transitions.
- **FR-10.4 — State visibility:** Interactive, selected, unaffordable, damaged, shielded, armed, hazardous, and disabled states must be visually distinguishable wherever those states occur.

## 11. Reliability and Boundary Conditions

- **FR-11.1 — Bounded entities:** The player must not leave the active arena boundary. Spawn points must not place enemies directly overlapping the player, inside impassable cover, or outside reachable play space.
- **FR-11.2 — Safe transitions:** Combat inputs must not cause purchases during the shop or activate weapons behind title/results screens. Shop input must not affect combat entities.
- **FR-11.3 — Counter integrity:** Enemy count, currency, consumable inventory, upgrade level, and results totals must never display negative values. Splitter children and summoned support must be included in the remaining-enemy count while alive.
- **FR-11.4 — Project viability:** The Godot 4 project at `/workspace/game/` must launch with `godot --headless --path /workspace/game --quit-after 5`, exit successfully, and produce no fatal errors.

# Acceptance Criteria

- **AC-1 (M1):** From a deployed run, WASD moves the player in any combination of horizontal and vertical directions without leaving the arena; moving the mouse rotates aim continuously through 360 degrees; primary-click fire travels toward the cursor; these mechanics use authored player, weapon, and projectile visuals.
- **AC-2 (M2, D2):** Observing a run shows a visible announcement before every wave, increasing enemy pressure and variety over time, and all four formation patterns: single-direction rush, pincer, surrounding swarm, and shielded column with support.
- **AC-3 (D1):** The run contains rushers, ranged shooters, shielded tanks, splitters, and support units. Each has both a recognizably different authored visual design and the distinct behavior specified in FR-4.1 through FR-4.5.
- **AC-4 (M3, D3):** After clearing a non-final wave, a styled shop offers fire rate, damage, spread, shield repair, mines, and airstrike charges with prices and distinct icons. Purchases are currency-gated and their effects or inventory changes are observable in subsequent combat.
- **AC-5 (M4):** Purchasing an airstrike charge, entering combat, and activating it decreases the displayed charge count by one, triggers an arena-wide strike effect, and destroys all active regular enemies on screen. With zero charges, the same input does not activate a strike.
- **AC-6 (M5):** Taking enemy damage visibly flashes or otherwise reacts, lowers the displayed health/shield, and reaching zero ends combat on a defeat results screen.
- **AC-7 (D4):** Waves 5, 10, 15, and 20 are announced as boss waves and contain a large boss plus support units. Each boss visibly changes attack behavior after a health-based phase transition.
- **AC-8 (D5):** Death and completion of wave 20 each open a styled results screen showing waves survived, enemies destroyed, upgrades purchased, and highest wave reached with values consistent with the completed run.
- **AC-9 (V1, V2):** A normal launch begins on a military-themed title screen with game name and difficulty selection. A tester can proceed through title, combat, shop, boss, and results states without relaunching the executable or encountering a visually broken transition.
- **AC-10 (V3):** At a representative busy combat moment, health/shield, wave number, enemy count, currency, and airstrike charges are simultaneously legible, non-overlapping, and update after damage, spawning/destruction, purchases, and ability use.
- **AC-11 (V4):** Firing produces muzzle/projectile feedback, kills produce explosions, wave start produces an animated announcement, player damage produces a hit effect, and a weapon upgrade visibly changes firing behavior or weapon effects.
- **AC-12 (A1–A4):** Screens and gameplay share a coherent military-action art style; principal game objects and upgrade variants use authored art; combat includes movement, trail, explosion, announcement, and phase-transition animation; and no major screen relies on raw default widgets or plain primitive placeholders as its final presentation.
- **AC-13:** Arena changes are clearly telegraphed and leave a navigable, valid player position; cover blocks as designed, hazards visibly indicate danger before applying damage, and any shrinking boundary remains visibly defined.
- **AC-14:** The headless launch command in FR-11.4 exits with code 0 and reports no fatal errors.
