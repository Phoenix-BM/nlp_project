# Overview

WildRealm is a complete, playable creature-capture open-world RPG built in Godot 4. The game shall combine free exploration, chance-based wild encounters, turn-based creature battles, capture and squad management, persistent resource pressure, NPC interaction, creature growth, and progression through a badge-gated region.

The playable experience shall form one uninterrupted loop: title screen → town and world exploration → wild or trainer battle → return to exploration → healing and NPC interaction → gym-leader victory → badge award and region unlock. The player shall be able to complete this loop without restarting the application or manually reloading a scene.

The game shall target a clear 1280×720 presentation and use a coherent bright, cheerful, adventurous, nostalgic visual style. Terrain, characters, creatures, effects, and interface art shall share one illustrated or pixel-art visual language rather than appearing as unrelated placeholders or default Godot controls.

## Game Purpose

The player explores outward from a safe town, discovers wild creatures in dangerous tall grass, captures and trains a squad, manages finite HP, capture balls, and skill cooldowns across encounters, and returns to a healer when necessary. Increasingly difficult territory shall reward the player with new creatures and culminate in defeating a gym leader, earning a badge, and opening a previously inaccessible region.

# Functional Requirements

## 1. Application, Title, and Scene Flow

- **FR-1.1 — Runnable project:** The game shall be a Godot 4 project located at `/workspace/game/` and shall launch without fatal errors using `godot --headless --path /workspace/game --quit-after 5`.
- **FR-1.2 — Title screen:** On launch, the game shall display a styled title screen containing the name “WildRealm,” a scenic non-solid-color background, and a clearly visible interactive button labeled “Start Adventure” or “Play.”
- **FR-1.3 — Start transition:** Activating the start button shall play a brief animated fade, slide, or zoom and place the player in the town; it shall not hard-cut or leave the button without effect.
- **FR-1.4 — Connected loop:** All title, overworld, dialog, battle, victory, and unlock states shall be connected. Every completed or fled battle shall return the player to the overworld with relevant progression and resource state preserved.
- **FR-1.5 — No dead ends:** Normal player actions shall not create a state that requires quitting or restarting the application to continue.

## 2. Overworld and Regions

- **FR-2.1 — Free movement:** The player shall move continuously in eight directions throughout all currently accessible walkable areas. Movement shall use smooth multi-frame animation, and the player’s position shall remain visually clear against the terrain.
- **FR-2.2 — Minimum regions:** The map shall contain at least three visually distinct regions: a small town, grassy wild fields, and an initially locked region beyond a natural barrier such as water, a gate, or mountains.
- **FR-2.3 — Region differentiation:** Each region shall use its own terrain artwork or texture treatment, palette, and props. Region boundaries shall be visually recognizable at 1280×720 without relying on text labels.
- **FR-2.4 — Town contents:** The town shall visibly contain a healer NPC, a trainer NPC, and a path leading to the wild fields.
- **FR-2.5 — Hazard readability:** Tall grass or another designated encounter surface shall be visually different from safe ground through illustrated texture and silhouette, not labels alone.
- **FR-2.6 — Barrier readability:** Before it is unlocked, the natural barrier shall visibly block entry to the locked region and make the inaccessible route obvious.
- **FR-2.7 — Unlocked content:** The locked region shall contain visibly different terrain and at least one meaningful new gameplay element, such as different wild creatures or a new challenge.

## 3. Wild Encounters

- **FR-3.1 — Encounter checks:** While the player moves through tall grass or a designated wild area, the game shall perform chance-based encounter checks. Safe ground shall not trigger random wild encounters.
- **FR-3.2 — Encounter transition:** A triggered encounter shall play a visible multi-frame transition such as a flash, zoom, dim/fade, or shake before showing the battle scene; the change shall not be instantaneous.
- **FR-3.3 — Encounter variety:** Wild encounters shall draw from at least three visually distinct creature species and shall vary creature level.
- **FR-3.4 — Mechanical variety:** At least two wild species shall have different stat profiles or move sets that cause observable strategic differences in battle; species shall not differ only by name or color.
- **FR-3.5 — Territory scaling:** Creatures encountered farther from town, including those in newly unlocked territory, shall be tougher through higher levels, stronger statistics, or more demanding move sets.

## 4. Turn-Based Battle

- **FR-4.1 — Combatants:** Battle shall visibly show the active player creature and the opposing wild or trainer creature using distinct, recognizable sprite or illustrated assets.
- **FR-4.2 — Status display:** For both combatants, the battle interface shall show creature name, level, an HP bar, and current/max HP values without overlap at 1280×720.
- **FR-4.3 — Player actions:** On the player’s turn, the interface shall provide Attack, Capture, and Flee actions. The currently selected or focused action shall have a visible highlight or indicator.
- **FR-4.4 — Skills:** Choosing Attack shall expose at least two distinct skill buttons. Skills shall have gameplay differences, and any cooldown shall be shown and enforced so an unavailable skill cannot be used until its cooldown expires.
- **FR-4.5 — Turn resolution:** Selecting an available skill shall resolve the player action, update the opponent as applicable, and allow a surviving opponent to take its turn. Input shall be gated while action animations are resolving to prevent duplicate actions.
- **FR-4.6 — Attack feedback:** Every damaging action shall include visible multi-frame feedback, such as attacker movement, a flash, or a projectile. The target HP bar and numeric HP shall animate from the prior value to the new value rather than snapping instantly.
- **FR-4.7 — Defeat handling:** A creature at zero HP shall be unable to act. Defeating an opponent shall end that opponent’s participation and trigger the appropriate victory and experience flow.
- **FR-4.8 — Fleeing:** Flee shall visibly return the player from a wild battle to the overworld using a transition. Flee shall be disabled or unavailable during forced trainer and gym-leader battles.
- **FR-4.9 — Persistent resources:** Current creature HP, skill cooldown state, and remaining capture balls shall carry forward between battles until restored or replenished by an implemented game rule. Returning to exploration alone shall not automatically restore them.
- **FR-4.10 — Battle readability:** Action groups, skills, combatants, HP, levels, and names shall be visually grouped in themed panels and remain legible without obscuring one another at 1280×720.

## 5. Capture System

- **FR-5.1 — Ball inventory:** The player shall have a finite displayed quantity of capture balls, and each capture attempt shall consume one ball.
- **FR-5.2 — Valid target:** Capture shall be usable against wild creatures and shall not capture trainer- or gym-owned creatures.
- **FR-5.3 — Throw animation:** Selecting Capture with a ball available shall animate a visible ball traveling in an arc or equivalent continuous path from the player side to the target.
- **FR-5.4 — Capture resolution:** After reaching the target, the ball shall play a multi-frame shake or wobble animation before resolving success or failure.
- **FR-5.5 — Feedback:** The result shall display clear text feedback using “Caught!” for success or “It broke free!” for failure.
- **FR-5.6 — Success state:** A successfully caught creature shall be added persistently to the player’s roster with its own species, current HP, level, XP, stats, and moves, and the battle shall then return to exploration.
- **FR-5.7 — Failure state:** On a failed capture, the wild creature shall remain in battle and play shall continue; the consumed ball shall not be refunded.
- **FR-5.8 — Empty inventory:** When no capture balls remain, Capture shall be visibly unavailable or shall produce clear feedback without starting a throw or reducing the count below zero.

## 6. Squad Management and Persistence

- **FR-6.1 — Squad capacity:** The player shall be able to retain and use at least two creatures in a squad, including captured creatures.
- **FR-6.2 — Independent state:** Each squad member shall independently retain current/max HP, level, XP, stats, moves, and relevant cooldowns; changing the active creature shall not copy another creature’s state.
- **FR-6.3 — Swap control:** The player shall be able to choose another usable squad member during battle or through an accessible squad menu.
- **FR-6.4 — Visible swap:** Swapping shall visibly change the active creature’s sprite, name, level, HP values/bar, skills, and other applicable battle statistics.
- **FR-6.5 — Unusable members:** A creature with zero HP shall not be selectable as an active battler until healed.
- **FR-6.6 — Roster persistence:** Captured creatures shall remain in the roster after battle and through subsequent exploration and encounters for the current play session.

## 7. Experience and Leveling

- **FR-7.1 — XP awards:** Defeating a wild creature, trainer creature, or gym-leader creature shall award experience to the player’s applicable creature or creatures according to a consistent implemented rule.
- **FR-7.2 — XP display:** The active player creature’s XP progress toward its next level shall be represented by a visible XP bar.
- **FR-7.3 — Animated gain:** On receiving XP, the bar shall animate smoothly from its old value to its new value rather than changing in one frame.
- **FR-7.4 — Level threshold:** When accumulated XP reaches the defined threshold, the creature’s level shall increment and excess XP, if any, shall be handled consistently rather than discarded without notice.
- **FR-7.5 — Level-up feedback:** Each level increase shall update the displayed level and play a visible flash, popup, particle burst, or equivalent multi-frame effect.
- **FR-7.6 — Growth:** Leveling shall improve at least one battle-relevant statistic so that training produces observable squad growth.

## 8. NPC Interaction and Healing

- **FR-8.1 — NPC presentation:** The trainer and healer shall be visible in the overworld as two distinct recognizable character sprites, clearly separated from terrain and from one another.
- **FR-8.2 — Interaction:** When the player uses the interaction control within interaction range of an NPC, a dialog panel shall open and show that NPC’s message.
- **FR-8.3 — Dialog styling:** NPC dialog shall appear in a themed panel with a designed background and border or portrait frame; it shall not be unstyled text placed directly on the world.
- **FR-8.4 — Trainer challenge:** Interacting with the trainer shall lead from dialog into a forced trainer battle in which Flee is disabled.
- **FR-8.5 — Trainer persistence:** After the trainer is defeated, that result shall be retained so the interaction does not repeatedly force the same undefeated-state battle unless the game explicitly presents it as a rematch.
- **FR-8.6 — Healing:** Interacting with the healer shall fully restore every roster creature’s HP and restore persistent battle resources that the healer is designed to refresh, including skill cooldown availability. The dialog shall clearly confirm restoration.

## 9. Gym Leader, Badge, and Region Unlock

- **FR-9.1 — Gym challenge:** The game shall provide a gym leader encounter reachable through normal exploration and interaction. The gym-leader battle shall be forced, with Flee disabled.
- **FR-9.2 — Badge award:** Defeating the gym leader shall award a badge and give the player explicit visible confirmation of the reward.
- **FR-9.3 — Unlock condition:** The badge shall change the previously locked region to accessible; the region shall not unlock before the badge is earned.
- **FR-9.4 — Unlock animation:** Unlocking shall have clear, context-appropriate, multi-frame visual feedback, such as a bridge lowering, gate opening, or blocker disappearing with an effect.
- **FR-9.5 — Traversal:** After the animation completes, the former barrier shall no longer prevent the player from entering the newly opened territory.
- **FR-9.6 — Persistent progression:** Gym defeat, badge ownership, barrier removal, and region accessibility shall remain in effect throughout the rest of the current play session.

## 10. Visual and Animation Requirements

- **FR-10.1 — Authored assets:** Primary terrain, player, NPCs, creatures, title background, and key interface elements shall use textured, illustrated, or pixel-art assets. Solid-color rectangles, default primitives, and raw default Godot widgets shall not serve as the primary finished visuals.
- **FR-10.2 — Coherent style:** Terrain tiles, sprites, portraits, capture ball, effects, HUD panels, dialog panels, and buttons shall use a consistent scale, outline/detail treatment, and bright cheerful palette; unrelated photorealistic or stylistically incompatible assets shall not be mixed in.
- **FR-10.3 — Themed interface:** HUD panels, skill and action buttons, dialog boxes, and the capture control shall use authored backgrounds, frames, icons, or rounded/themed styling with clear visual hierarchy.
- **FR-10.4 — Animation continuity:** Player movement, encounter transition, attacks, capture-ball travel and shaking, HP depletion, XP gain, level-up feedback, region unlocking, and title/world/battle scene transitions shall each animate across multiple frames with no instantaneous visual state change.
- **FR-10.5 — Contextual transitions:** The game shall use context-appropriate effects across major moments rather than relying exclusively on one identical generic fade for every transition.

## 11. Boundary and State Rules

- **FR-11.1 — Collision:** The player shall be prevented from walking through non-walkable scenery, NPCs where applicable, and the locked barrier, while remaining able to traverse intended paths.
- **FR-11.2 — Input modes:** Overworld movement shall be suspended while dialog, encounter transitions, battle actions, victory feedback, or unlock sequences require exclusive input.
- **FR-11.3 — Value bounds:** HP and XP displays shall remain within their defined ranges, capture-ball counts shall never be negative, and cooldown counters shall never be below zero.
- **FR-11.4 — Squad defeat:** If no squad member can battle, the game shall return the player to a recoverable state, such as the town healer, and restore enough state to continue; it shall not leave the player trapped in battle.
- **FR-11.5 — Action feedback:** Any unavailable action—such as fleeing a forced battle, using a cooling-down skill, selecting a defeated squad member, or throwing a ball with none available—shall be disabled or shall display a clear reason it cannot occur.

# Acceptance Criteria

- **AC-BUILD (FR-1.1):** Running `godot --headless --path /workspace/game --quit-after 5` exits with code 0 and produces no fatal errors.
- **AC-M1 (FR-3.1–FR-3.2, FR-4.3, FR-4.6, FR-4.8, FR-5.3):** Walking in tall grass can trigger an encounter through an animated transition. In the resulting turn-based battle, Attack, Capture, and Flee are functional and respectively produce attack feedback, a visible ball throw, or a return to the overworld.
- **AC-M2 (FR-4.1–FR-4.6, FR-4.10):** At 1280×720, both combatants display names, levels, current/max HP, and HP bars; at least two distinct skills are usable. A skill produces visible attack motion and a smoothly depleting opponent HP bar.
- **AC-M3 (FR-5.1–FR-5.8, FR-6.6):** A capture attempt consumes one ball, visibly travels to the wild target, shakes, and reports “Caught!” or “It broke free!” A successful target remains in the roster and is usable after the encounter.
- **AC-M4 (FR-7.1–FR-7.6):** Winning a wild or NPC battle awards XP, visibly animates the XP bar, and, when the threshold is crossed, increments the creature’s level with a visible level-up effect and battle-relevant growth.
- **AC-D1 (FR-2.1–FR-2.3):** The map visibly contains town, fields, and barrier/locked territory with differentiated textured or illustrated terrain. The player moves freely in all eight directions across accessible ground.
- **AC-D2 (FR-3.3–FR-3.5):** Normal play can encounter at least three visibly different species at varying levels, and at least two species demonstrate different statistics or move sets that affect battle decisions.
- **AC-D3 (FR-8.1–FR-8.6):** Two distinct NPC sprites are visible. The trainer opens styled dialog and initiates a non-fleeable battle; the healer opens styled dialog and fully restores squad HP and refreshable cooldowns.
- **AC-D4 (FR-2.6–FR-2.7, FR-9.1–FR-9.6):** The barrier initially prevents entry. Defeating the gym leader awards a badge, plays visible unlock feedback, removes the traversal block, and exposes territory with different terrain, creatures, or challenges.
- **AC-D5 (FR-6.1–FR-6.6):** The roster can contain at least two captured creatures. Swapping changes the active sprite, skills, level, and HP shown in battle, and each member retains independent HP, level, and XP.
- **AC-V1 (FR-1.2–FR-1.5, FR-9.1–FR-9.6):** In one application run, the player can progress through Title → Explore → Encounter/Battle → Explore → NPC Interaction → Gym Leader → Unlocked Region without a broken transition or forced restart.
- **AC-V2 (FR-4.2–FR-4.4, FR-4.10):** At 1280×720, both battle statuses and the Attack, Capture, and Flee controls are simultaneously readable without overlap, and keyboard/controller focus or pointer selection has a visible highlight.
- **AC-V3 (FR-2.2–FR-2.6, FR-8.1):** At 1280×720, the player, encounter grass, safe ground, both NPCs, region boundaries, and locked barrier are identifiable by visual design without explanatory map labels.
- **AC-A1 (FR-1.2–FR-1.3):** Launch shows a themed WildRealm title, scenic authored background, and functional Start Adventure/Play button; activating it animates into the town.
- **AC-A2 (FR-10.1–FR-10.2):** All visible world, creature, NPC, and interface assets use a coherent illustrated or pixel-art language and bright palette, without primary placeholder primitives, clashing styles, or unrelated photorealistic assets.
- **AC-A3 (FR-8.3, FR-10.1–FR-10.3):** The map has readable surface detail; characters and creatures are recognizable sprites; HUD, buttons, capture control, and dialog use themed assets or custom styling rather than raw Godot defaults.
- **AC-A4 (FR-2.1, FR-3.2, FR-4.6, FR-5.3–FR-5.4, FR-7.3–FR-7.5, FR-9.4, FR-10.4–FR-10.5):** Movement, encounter entry, attacks, capture travel/shaking, HP and XP changes, level-up, region unlock, and title/world/battle transitions are visibly multi-frame and smooth; major transitions include context-specific effects rather than only hard cuts or one repeated generic fade.
