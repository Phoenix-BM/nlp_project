# Overview

Knight Quest is a complete, shippable retro action-platformer vertical slice built in Godot 4 and presented at 1280×720. The game follows an armored knight from a peaceful village hub through eight linear, themed stages. Each stage combines platforming, melee combat, ammo-limited sub-weapons, optional treasure challenges, and a unique boss. Boss victories unlock stages in order and return the player to the hub. Persistent progression, a gem-funded shop, and an end-of-game statistics screen complete the play loop.

The presentation shall use cohesive, bright, chunky pixel art and themed UI throughout. The knight, enemies, bosses, environments, pickups, projectiles, title art, and interface chrome shall use authored sprite, tile, or illustrated assets rather than relying on solid-color geometry, programmatic shapes, raw text, or default Godot widgets as their final appearance.

## Game Purpose

The game shall deliver a compact but polished action-platforming campaign in which the player:

- learns responsive movement and a three-hit melee combo;
- chooses among distinct sub-weapons while managing shared ammunition;
- earns gems and optional treasure through combat and platforming skill;
- spends gems in the village to improve combat capability;
- defeats eight themed bosses to unlock and complete the campaign; and
- can leave and later continue with persistent progression intact.

# Functional Requirements

## 1. Application, Display, and Controls

- **FR-1.1** The deliverable shall be a Godot 4 project that launches without fatal errors using `godot --headless --path /workspace/game --quit-after 5`.
- **FR-1.2** The game shall be fully playable at 1280×720. HUD and menu elements shall remain inside the viewport and shall not obscure the knight, immediate hazards, or active enemies.
- **FR-1.3** The player shall be able to move left and right, jump, perform the primary melee attack, use the selected sub-weapon, switch sub-weapons, interact with hub objects, and navigate/confirm/cancel menus.
- **FR-1.4** Input response shall permit movement and combat without requiring the player to release a movement direction before jumping or attacking. The game shall visibly communicate every accepted attack, hit, pickup, purchase, and transition.
- **FR-1.5** All gameplay-critical objects shall be visually distinguishable from one another and from background layers: the knight, enemies, bosses, solid platforms, pits and hazards, projectiles, health pickups, gems, treasure chests, and portals.

## 2. Title, New Game, Continue, and Save Data

- **FR-2.1** On launch, the game shall show a styled title screen containing the name **Knight Quest**, thematic scene art featuring the knight or the knight's silhouette, and Start and Continue options.
- **FR-2.2** Start shall initialize a fresh campaign and place the player in the village hub with only Stage 1 unlocked. If existing progress would be replaced, the game shall request confirmation before overwriting it.
- **FR-2.3** Continue shall load the saved campaign and place the player in the village hub. Continue shall be visibly disabled or otherwise identified as unavailable when no valid save exists.
- **FR-2.4** The game shall persist at least: highest unlocked stage, defeated bosses/stages cleared, gem balance, maximum health upgrades, damage boost state, shared sub-weapon ammo, discovered/available sub-weapons, total gems collected, death count, and accumulated completion time.
- **FR-2.5** Save data shall be updated after a completed purchase, after a boss victory and stage unlock, and before returning to the title or closing through an in-game exit action. Loading shall restore purchase effects and progression, not merely the current scene.

## 3. Village Hub and Stage Selection

- **FR-3.1** A new or continued campaign shall use a small side-scrolling village as the central hub between stages.
- **FR-3.2** The hub shall contain an identifiable shop NPC with an interaction prompt and a stage-select gate containing eight individually identifiable portals.
- **FR-3.3** Initially, only the first portal shall be enterable. Defeating a stage boss shall permanently unlock the next numbered portal; already unlocked portals shall remain selectable.
- **FR-3.4** Locked portals shall be visibly different from unlocked portals and shall not start a stage. Interaction with a locked portal shall communicate that it is locked.
- **FR-3.5** Entering an unlocked portal shall load its associated stage without requiring an application restart.
- **FR-3.6** Completing a stage or failing through player death shall return the player to the village hub. A failure shall not unlock the next stage. On arrival, the player shall be placed at a safe hub spawn point with usable health.

## 4. Knight Movement, Health, and Failure

- **FR-4.1** Each stage shall support side-scrolling traversal over platforms and around pits or environmental hazards. Falling into a lethal pit or exhausting health shall count as a death and end the current stage attempt.
- **FR-4.2** The knight shall have current health and maximum health. Enemy attacks, hostile projectiles, bosses, and hazards shall reduce current health; health pickups shall restore current health without exceeding maximum health.
- **FR-4.3** After taking damage, the knight shall display clear hit feedback and shall not lose multiple health increments from one continuous overlap without an intervening recovery/invulnerability interval.
- **FR-4.4** Death shall have an authored animation or transition effect before the game returns to the hub, and the persistent death counter shall increase once per failed attempt.

## 5. Primary Melee Combat

- **FR-5.1** Pressing the primary attack button shall perform a melee strike capable of damaging enemies and bosses within its active area.
- **FR-5.2** Repeated attack presses within the combo continuation window shall chain exactly three ordered strikes. Letting the continuation window expire or being interrupted shall reset the next strike to hit one.
- **FR-5.3** All three strikes shall have visibly distinct authored swing animations. The third strike shall be mechanically stronger than the earlier strikes by dealing greater damage, reaching farther, or both.
- **FR-5.4** Each successful melee hit shall produce immediate contact feedback, including an impact effect and a visible flash or reaction on the struck enemy. One swing shall not repeatedly damage the same target during the same active hit window.

## 6. Sub-Weapons and Shared Ammo

- **FR-6.1** The game shall provide four selectable sub-weapons: throwing axe, boomerang cross, holy water, and dagger. At least three shall be available during ordinary campaign play without completing the entire game.
- **FR-6.2** The player shall be able to cycle among all currently available sub-weapons, and the HUD shall immediately update the selected icon/name.
- **FR-6.3** Every sub-weapon use shall consume a defined amount from one shared ammo pool. A sub-weapon shall not fire when the shared pool lacks the required ammo, and the game shall provide visible or audible empty-ammo feedback.
- **FR-6.4** Sub-weapons shall differ from the melee combo and from one another:
  - the throwing axe shall travel in an arcing ranged trajectory;
  - the boomerang cross shall travel outward and return, allowing hits on either leg of its path;
  - holy water shall create a temporary damaging area at or near its landing point; and
  - the dagger shall be a fast, direct ranged projectile.
- **FR-6.5** Each sub-weapon shall use an identifiable sprite and visible projectile or area-effect animation. Its damage shall receive any purchased damage boost according to the game's displayed or consistently applied damage rules.

## 7. Enemies, Drops, and Rewards

- **FR-7.1** Across the campaign, at least five visually distinct regular enemy types shall appear, including behavior equivalents of a melee charger, ranged shooter, flying enemy, shielded foe, and enemy spawner.
- **FR-7.2** Enemy behaviors shall require distinct responses: chargers close distance, shooters attack from range, flying enemies approach from the air, shielded foes block or reduce attacks from at least one direction/state, and spawners create additional threats until defeated.
- **FR-7.3** Defeated enemies shall be able to drop collectible gems and shall occasionally drop health pickups. A collected gem shall immediately increase both the spendable gem balance and the total-gems-collected statistic.
- **FR-7.4** Enemies shall visibly react when damaged and play a clear defeat effect when health reaches zero. Enemy attacks shall have readable attack poses, projectiles, or wind-ups rather than applying unexplained damage.

## 8. Stages and Optional Treasure

- **FR-8.1** The campaign shall contain these eight stages in this progression order: Haunted Crypt, Volcanic Forge, Frozen Peak, Sunken Temple, Sky Fortress, Poison Swamp, Clockwork Tower, and Shadow Throne.
- **FR-8.2** Every stage shall be a complete linear route with a start area, traversable platforms, at least one pit or environmental hazard, regular enemy encounters, and a boss encounter at its end.
- **FR-8.3** Each stage shall use its own authored environmental identity through theme-specific tile/sprite art, palette, background layers, enemies or enemy combinations, and a platforming/hazard challenge suited to the theme. Merely changing text labels or tinting an otherwise identical level shall not constitute a distinct stage.
- **FR-8.4** Every stage shall contain at least one optional treasure chest. At least one chest in the campaign shall require each of the following challenge forms: deviation from the main route via tricky jumps, discovery of a hidden passage or wall, and completion of a timed sequence.
- **FR-8.5** Optional treasure challenges shall be skippable without blocking access to the stage boss. Opening a chest shall provide gems or a unique item and shall give clear opening and reward feedback; already claimed one-time rewards shall not be repeatedly farmable after reload.

## 9. Boss Encounters and Stage Completion

- **FR-9.1** Each of the eight stages shall end in a themed boss encounter that begins after the player enters a bounded arena or otherwise triggers the fight.
- **FR-9.2** During a boss fight, the HUD shall show the boss's name and current health relative to maximum health. Reducing boss health to zero shall be the explicit victory condition.
- **FR-9.3** Each boss shall have a visually unique authored sprite and a unique combination of attacks or arena interactions. No two bosses shall be identical apart from palette or numerical changes.
- **FR-9.4** Every boss shall use multiple attack patterns or phases and shall select or sequence attacks so the encounter differs meaningfully from regular enemy combat. Across the bosses, strategies shall include responses such as jumping over attacks, avoiding projectiles or area hazards, exploiting recovery openings, and choosing safe melee or ranged positioning.
- **FR-9.5** Every damaging boss attack shall show a visible wind-up animation or arena telegraph before its damaging interval. Telegraphs shall remain visually distinguishable from the active damaging effect.
- **FR-9.6** A boss shall survive multiple ordinary hits and present a sustained encounter rather than dying to one normal combo. Boss damage, recovery openings, and attack cadence shall leave the encounter beatable with the player's available movement and weapons.
- **FR-9.7** Boss defeat shall stop hostile boss behavior, play a distinct defeat/victory effect, mark the stage cleared, unlock the next stage when applicable, save progress, and return the player to the hub. Defeating the eighth boss shall instead proceed to the campaign victory screen after recording completion.

## 10. Shop and Persistent Upgrades

- **FR-10.1** Interacting with the shop NPC shall open a styled, themed shop interface that displays the player's current gems and, for every offer, its category, cost, effect, and availability.
- **FR-10.2** The shop shall offer three effective purchase categories: a permanent maximum-health capacity upgrade, a shared sub-weapon ammo pack/restock, and a permanent damage boost.
- **FR-10.3** A purchase shall succeed only when the player has enough gems and the offer has not reached its applicable limit. Success shall deduct the displayed cost exactly once, apply the displayed effect immediately, provide confirmation feedback, and save the result.
- **FR-10.4** An unaffordable or maxed-out offer shall not deduct gems or change player state and shall visibly explain why the purchase failed.
- **FR-10.5** Maximum-health and damage upgrades shall persist between stages and sessions. Ammo purchased shall increase the shared ammo pool up to a defined capacity and shall persist until spent.
- **FR-10.6** The player shall be able to close the shop and regain movement in the hub without starting a stage or restarting the game.

## 11. HUD and Interface Feedback

- **FR-11.1** During stage gameplay, a consistently positioned HUD shall display current/max health, current spendable gems, the selected sub-weapon, and shared ammo count.
- **FR-11.2** The boss health bar shall appear only when a boss encounter is active and shall update as damage is applied.
- **FR-11.3** Health, ammo, gems, portal locks, shop selection, and boss health shall be readable through themed pixel-art frames, icons, meters, and text with sufficient foreground/background contrast. Raw default Godot controls shall not be visible in the shipped presentation.
- **FR-11.4** Animation and effects shall include three distinct melee swings, animated sub-weapon projectiles/effects, enemy hit flashes, boss wind-ups, chest/pickup feedback, and death and victory transitions. These effects shall not hide active hazards or prevent the player from reading combat state.

## 12. Victory and Campaign Statistics

- **FR-12.1** Defeating the Shadow Throne boss after clearing all eight stages shall display a styled victory/completion screen rather than immediately returning to ordinary hub play.
- **FR-12.2** The victory screen shall show, at minimum: stages cleared, total gems collected, deaths, and total elapsed campaign time. For a completed campaign, stages cleared shall show eight.
- **FR-12.3** Statistics shall reflect the entire saved campaign, including prior sessions, and shall not reset merely because the player moved between scenes.
- **FR-12.4** The victory screen shall provide an in-game route back to the title screen or hub and shall use thematic art and a visible completion transition consistent with the rest of the game.

## 13. Art and Presentation Consistency

- **FR-13.1** Title, village, all stages, characters, bosses, effects, HUD, shop, and victory screen shall share a coherent bright, chunky retro pixel-art style and unified visual scale.
- **FR-13.2** Platforms and hazards shall use authored tiles or sprites; characters and projectiles shall use authored sprites; and major screens shall use illustrated or pixel-art backgrounds. Solid fills may support composition but shall not serve as the primary final representation of gameplay objects or environments.
- **FR-13.3** Background layers shall remain subordinate in contrast to collision surfaces, hazards, pickups, and combatants. The village and each stage shall be identifiable from its imagery without relying solely on a written stage name.
- **FR-13.4** Scene transitions, interface focus/selection, attacks, damage, pickups, purchases, boss phase changes, and completion shall each have perceivable visual feedback. Audio may reinforce this feedback but shall not be the only indication of a gameplay-critical event.

# Acceptance Criteria

- **AC-1 — Build gate (FR-1.1):** From the expected installation path, `godot --headless --path /workspace/game --quit-after 5` exits with code 0 and no fatal error.
- **AC-2 — Title and save flow (FR-2.1–FR-2.5):** A tester can see the styled Knight Quest title and knight art, start a fresh save in the hub, make persistent progress, relaunch, choose Continue, and observe the same unlocks, gems, upgrades, ammo, and statistics.
- **AC-3 — Complete navigation loop (FR-3.1–FR-3.6, FR-9.7):** Without relaunching, a tester can navigate title → hub → unlocked portal → stage → boss → hub; the defeated boss's next portal becomes usable. Dying in a stage returns to the hub without unlocking a portal.
- **AC-4 — Melee combo (FR-5.1–FR-5.4):** Three timely attack presses produce three visibly different strikes in order; the third has demonstrably greater damage or reach; delaying the next press resets the sequence; hits create impact and enemy-reaction feedback.
- **AC-5 — Sub-weapons (FR-6.1–FR-6.5):** The tester can select and use the axe, boomerang cross, holy water, and dagger, observe their four specified behaviors, and see the shared ammo count decrease. At zero/insufficient ammo no projectile or damaging area is created.
- **AC-6 — Hub shop (FR-10.1–FR-10.6):** The shop offers health capacity, ammo, and damage categories. With sufficient gems, each purchase deducts its shown cost and produces its stated gameplay effect; insufficient funds do neither. Permanent upgrades remain after stage changes and relaunch.
- **AC-7 — Eight-stage campaign (FR-8.1–FR-8.3):** All eight named portals lead to eight playable stages as they unlock. Each stage has distinct authored environment art, a theme-appropriate challenge/enemy composition, platforms, a hazard or pit, and an end boss.
- **AC-8 — Enemy variety (FR-7.1–FR-7.4):** Across normal play, the tester encounters at least five visually distinct enemy types whose observable behaviors cover charging, shooting, flying, shielding, and spawning. Enemies can drop collectible gems and occasional health.
- **AC-9 — Optional treasure (FR-8.4–FR-8.5):** Every stage contains an optional chest that is not required to reach the boss. Across the campaign, testers can identify a tricky-jump detour, a hidden-route challenge, and a timed challenge, each ending in a chest reward.
- **AC-10 — Boss quality (FR-9.1–FR-9.6):** All eight stages have distinct bosses with visible named health bars. Each boss survives multiple standard hits, exhibits multiple patterns or phases, and visibly telegraphs damaging attacks before they become active. At least three bosses demonstrably demand different avoidance/attack strategies.
- **AC-11 — HUD and readability (FR-1.2, FR-1.5, FR-11.1–FR-11.4):** At 1280×720, current/max health, gems, selected sub-weapon, and ammo are visible during stages, with boss name/health added during boss fights. UI does not overlap critical play space, and gameplay objects remain distinguishable from backgrounds.
- **AC-12 — Authored presentation (FR-13.1–FR-13.4):** Inspection of title, hub, four or more stages, combat, shop, boss battle, and victory screen shows consistent authored pixel-art sprites/tiles and themed interface chrome. Default Godot widgets, plain ColorRects, untextured geometry, or text labels are not the dominant final visuals.
- **AC-13 — Animation and feedback (FR-4.3–FR-4.4, FR-11.4):** The tester observes distinct combo swings, animated sub-weapons, enemy hit flashes, boss wind-ups, pickup/purchase feedback, and death/victory transitions; no gameplay-critical result occurs only silently or invisibly.
- **AC-14 — Victory and statistics (FR-12.1–FR-12.4):** Defeating the eighth boss opens a styled victory screen showing eight stages cleared plus accumulated gems collected, deaths, and elapsed time. Relaunching and continuing preserves these recorded campaign values.
- **AC-15 — Full completion integrity:** A tester can progress from a fresh save through all eight stages, purchase and retain upgrades, revisit unlocked stages, fail and retry stages, defeat every boss, and reach the victory screen without an application restart, broken transition, or progression dead end.
