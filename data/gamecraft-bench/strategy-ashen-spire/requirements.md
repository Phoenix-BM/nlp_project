# Overview

Ashen Spire is a compact, complete dark-fantasy roguelike deckbuilding card battler implemented in Godot 4. A run follows a cursed-tower ascent from a branching route map through multiple turn-based encounters to a final boss. The player must read telegraphed enemy actions, divide limited energy between offense and defense, and decide whether adding reward cards is worth reducing deck consistency.

The game shall be playable as one uninterrupted application flow: title screen, route map, combat, card reward, continued map progression, boss combat, and a victory or defeat result. It shall present as a polished vertical slice rather than debug scaffolding, using authored pixel-art or illustrated assets, themed controls, readable animation, and a consistent dark-fantasy visual language.

The target presentation resolution is 1280x720. All primary information and controls shall remain visible and non-overlapping at that resolution.

## Game Purpose

The player's goal is to guide a named or titled hero to the top of the Ashen Spire and defeat its boss before the hero's health reaches zero. Success depends on selecting a route, responding to visible enemy intent, managing energy and block each turn, and improving the persistent run deck through post-combat card choices. The run ends in victory when the boss is defeated or defeat when player health reaches zero.

# Functional Requirements

## 1. Application and Run Flow

- **FR-1.1:** Normal startup shall open a title screen showing the name **Ashen Spire** and a clearly interactive Start or Begin control. Activating it shall initialize a new run and open the route map. [V1, M5]
- **FR-1.2:** A new run shall initialize player health, the starter deck, route progress, and the named or titled hero identity. The starter deck shall contain basic attack and defense cards plus at least one mechanically role-flavored card or effect beyond generic Strike and Defend. [D4, M4]
- **FR-1.3:** The connected run flow shall be title -> route map -> combat -> reward -> route map for each non-boss victory, followed by boss combat -> victory. Player defeat from any combat shall instead lead directly to defeat. No application restart or debug-only navigation shall be required. [M5]
- **FR-1.4:** Player current health, deck contents, and map progress shall persist across every screen transition within a run. A card selected as a reward shall remain in the deck and be eligible to appear in all later combats. [M5, D5]
- **FR-1.5:** Victory and defeat screens shall stop combat and map interaction beneath them. Each shall provide both a Retry control, which starts a newly initialized run, and a Title control, which returns to the title screen without restarting the application. [V4, M5]
- **FR-1.6:** The victory screen shall identify that the boss and ascent were completed. The defeat screen shall clearly state the loss and report how far the player progressed, such as the highest floor or last node reached. [V4]

## 2. Route Map

- **FR-2.1:** The route map shall display a web of connected encounter nodes progressing upward toward a visually identifiable final boss node. At least one stage shall offer two or more simultaneously available connected nodes, allowing the player to choose one route and skip the alternative. [D1]
- **FR-2.2:** Every visible node shall have an unambiguous state: available, unavailable, completed, or current/selected. These states shall use themed visual treatment in addition to any text label. [D1]
- **FR-2.3:** Only available nodes shall accept selection. Selecting one shall provide readable map-travel or selection feedback and then start its assigned encounter. Unavailable or already completed nodes shall not start encounters. [D1, A4]
- **FR-2.4:** Completing an encounter shall visibly mark its node complete and unlock only the next nodes connected to it. The map shall retain completed and unavailable nodes so the chosen route and remaining progress are legible. [D1, D5]
- **FR-2.5:** The route shall contain enough combat nodes to expose at least three enemy types during a run or across valid route choices before the final result. [D3]

## 3. Combat Setup and HUD

- **FR-3.1:** Entering combat shall instantiate the run's current deck as a draw pile, create a discard pile, display the hero and encounter-specific enemy, draw the opening hand, refill energy to its configured per-turn maximum, and show the enemy's next intent. [M1, M2]
- **FR-3.2:** The combat HUD shall remain visible throughout actionable combat and continuously show: player current/maximum HP, player block, current/maximum energy, draw-pile count, discard-pile count, enemy current/maximum HP, enemy block, and enemy intent. HUD elements shall not be obscured by the hand or animations. [M3]
- **FR-3.3:** Changes to all HUD values shall be reflected immediately as the corresponding card or enemy action resolves. [M3]
- **FR-3.4:** The hand shall be compactly arranged and each card shall visibly show its name, energy cost, effect text, and card-specific art or iconography. The card frame, cost indicator, typography, and spacing shall be consistent across cards, while art and visual accents shall make different cards distinguishable. [M1, A2, V5]
- **FR-3.5:** The hero shall have a visible name or title and a distinct visual identity. At least one card's name, art, visual accent, and functioning effect shall reinforce that role. [D4]

## 4. Cards, Energy, and Resolution

- **FR-4.1:** A card may be played only during the player's actionable phase and only when current energy is at least its cost. Playing it shall deduct exactly its displayed cost, resolve its displayed effects, remove it from the hand, and place it in the discard pile after resolution. [M1]
- **FR-4.2:** Cards whose cost exceeds current energy shall be visibly unplayable and shall reject activation without changing energy, piles, health, block, statuses, or hand contents. Cards shall update between playable and unplayable styling whenever energy changes. [M1, V2]
- **FR-4.3:** Hovering or selecting an otherwise playable card shall visibly lift, scale, glow, or equivalently highlight it. This state shall remain distinct from both the normal playable state and the insufficient-energy state. [V2]
- **FR-4.4:** Attack effects shall reduce enemy block before enemy HP; defense effects shall add the stated amount to player block. Enemy attacks shall reduce player block before player HP. Damage and block shall never reduce HP or block below zero. [M1, M3]
- **FR-4.5:** The available card set shall include basic attack and defense and at least one functioning tactical effect beyond plain damage or block. Supported examples include a status such as poison, burn, vulnerable, or weak; extra card draw; energy gain; multiple hits; or conditional scaling. The selected effect's rules and duration shall be stated in card text and produce an observable mechanical difference. [M4]
- **FR-4.6:** Effects shall resolve in the order stated by the card. If a draw effect empties the draw pile while cards remain in discard, the discard pile shall be shuffled into a new draw pile and drawing shall continue. If both piles are empty, no additional card is drawn. [M4, M3]
- **FR-4.7:** Playing a card shall produce multi-frame cause-and-effect feedback before input fully resumes: the card moves or pulses, an effect travels or points toward the affected target, the target flashes/reacts, and the resulting damage, block, status, draw, or energy change is visibly communicated. [V3, A4]

## 5. Turn Cycle and Enemy Behavior

- **FR-5.1:** Before the player can end a turn, the enemy's next action shall be telegraphed with its action type and relevant value: attack amount, block amount, buff, or debuff. The intent shall correspond to the action actually performed unless a card explicitly changes it. [M2]
- **FR-5.2:** Activating End Turn shall disable card and End Turn input, discard every remaining hand card, and visibly enter an enemy-action phase. [M2]
- **FR-5.3:** During the enemy-action phase, the enemy shall perform the previously displayed intent with a readable timed animation and visible state feedback. The action shall update the same HP, block, and status state displayed by the HUD. [M2, A4]
- **FR-5.4:** If neither combatant has been defeated, enemy resolution shall be followed by a visibly distinct new-turn phase: expire or update turn-based effects, apply the game's block-retention rule consistently, restore player energy to the per-turn maximum, draw a fresh hand from the run deck, choose and display the enemy's next intent, and restore player input. [M2]
- **FR-5.5:** At least three enemy types shall exist across encounters. Each shall have a distinct name, authored sprite or silhouette, palette/visual identity, health profile, and intent sequence or behavior pattern. Differences shall affect play, rather than being name-only variants. [D3, A3]
- **FR-5.6:** Enemy action patterns shall include meaningful variation such as different attack values, defensive turns, buffs, debuffs, or alternating/conditional sequences. Each non-attack behavior shall be represented accurately in intent and produce an observable state change. [D3, M2]
- **FR-5.7:** When enemy HP reaches zero, no further enemy action shall occur. A defeated non-boss shall transition through victory feedback to the reward screen; a defeated boss shall transition to the victory result screen. When player HP reaches zero, remaining combat processing shall stop and the defeat result screen shall open. [M5, V4]

## 6. Card Rewards and Persistent Deckbuilding

- **FR-6.1:** Every non-boss combat victory shall open a reward screen containing at least three simultaneous, distinct card choices. Each choice shall use a designed card presentation and show its name, cost, effect text, and distinct art or visual identity. [D2, A2]
- **FR-6.2:** The reward set shall include mechanically distinct choices, not merely renamed cards with identical effects. [D2]
- **FR-6.3:** Selecting a reward shall play a selection animation, add exactly one copy to the persistent run deck, visibly update deck size or composition, prevent a second choice from the same reward set, and return the player to the updated route map. [D2, D5, A4]
- **FR-6.4:** A selected reward card shall be included when later combat draw piles are created and shall be drawable and playable according to its displayed rules. [D2, D5]
- **FR-6.5:** Deck size or deck composition shall be inspectable on the reward and/or map screen so the player can verify that the chosen card was retained before entering the next encounter. [D5]

## 7. Visual, Audio-Visual, and Presentation Requirements

- **FR-7.1:** Title, map, combat, cards, enemies, HUD, rewards, and results shall share a coherent dark-fantasy style: a limited muted/ashen palette with deliberate high-contrast highlights, consistent ornamental frames and panels, and recurring tower, ember, ash, rune, or card motifs. Default Godot control styling shall not be visible in the shipped presentation. [A1]
- **FR-7.2:** The title background shall use authored illustrated or pixel-art assets and include at least two visible atmospheric elements, such as a tower silhouette, torches, drifting mist/ash, runes, card motifs, or particles. It shall not be only text on a flat fill. [V1]
- **FR-7.3:** Hero and enemies shall be recognizable authored pixel characters or illustrated sprites, not primitive geometric placeholders. Enemy sprites shall be large enough to read at 1280x720 and shall retain distinct silhouettes. [A3]
- **FR-7.4:** Cards, map nodes, backgrounds, and primary panels shall use authored textures, illustrations, sprites, or pixel-art elements. Programmatic shapes and solid fills may support layout or tinting but shall not constitute the primary visible art. [M1-M5, D1-D5, V1-V5, A1-A4]
- **FR-7.5:** Important actions shall use smooth timed visual beats: card play, damage and block changes, enemy actions, reward selection, map travel, and scene transitions. Animations shall clarify sequence and cause without preventing completion of a normal interaction flow. [A4]
- **FR-7.6:** Victory and defeat screens shall have distinct themed compositions, prominent result messages, styled navigation controls, and dark-fantasy art or effects consistent with the rest of the game. [V4]
- **FR-7.7:** At 1280x720, the active hand, complete combat HUD, hero, enemy, intent, End Turn control, map nodes, and relevant panels shall fit without overlap, clipped required text, or large unused regions that make the interface feel sparse. [V5]

## 8. State Integrity and Boundary Conditions

- **FR-8.1:** Player and enemy HP shall be clamped between zero and their respective maximums; energy and pile counts shall not become negative. [M3]
- **FR-8.2:** Input that is invalid for the current phase or screen shall be ignored without mutating run state. Repeated rapid activation shall not play one card twice, choose multiple route nodes, collect multiple rewards, or trigger multiple scene transitions. [M1, M5]
- **FR-8.3:** A newly started or retried run shall not inherit health, deck additions, map completion, combat statuses, or rewards from the preceding run. Returning to title shall leave the application operational so Start can create a clean run. [M5]
- **FR-8.4:** Combat draw/discard operations shall preserve card count: except for explicit card creation/removal effects, every run-deck card shall exist in exactly one of draw pile, hand, discard pile, or active resolution during combat. [D5]
- **FR-8.5:** The Godot 4 project shall launch successfully using `godot --headless --path /workspace/game --quit-after 5`, exit with code 0, and produce no fatal errors. [BUILD]

# Acceptance Criteria

- **AC-1 — Startup and styling [BUILD, V1, A1]:** Launching normally shows the styled Ashen Spire title screen at 1280x720. The name and Start/Begin control are obvious, the background contains at least two atmospheric scene elements, authored art is present, and no fatal launch error or default-grey debug presentation appears.
- **AC-2 — Map choice and progression [D1]:** Starting a run opens a connected upward route with a visible fork and final boss node. Selecting an available branch begins its encounter; unavailable nodes cannot be selected; returning after victory shows the visited node completed and only connected successors available.
- **AC-3 — Complete combat information [M1, M3, A2]:** On entering combat, a hand is visible and every card shows name, cost, effect, and card art. Player HP/block/energy and draw/discard counts plus enemy HP/block/intent remain visible, legible, and update correctly throughout the encounter.
- **AC-4 — Energy and card lifecycle [M1, V2]:** Playing an affordable card deducts its exact cost, applies the printed effect, removes it from hand, and increments discard after resolution. Once energy is insufficient, affected cards visibly become unplayable and clicking them makes no state change. Hover or selection styling is visibly distinct from both states.
- **AC-5 — Tactical effect [M4, D4]:** At least one role-flavored non-basic card can be drawn and played, and its displayed special rule causes an observable result beyond one plain damage or block change.
- **AC-6 — Card feedback [V3, A4]:** A card play is observable over multiple frames and visually connects card, target, and result through movement/flash/effect plus a visible numerical or status change; it does not resolve as an unexplained instant HUD snap.
- **AC-7 — Full turn sequence [M2]:** The displayed enemy intent is readable before End Turn. End Turn discards the remaining hand, visibly hands control to the enemy, performs exactly that intent with animation, then—if combat continues—restores energy, draws a fresh hand, presents a new intent, and returns control to the player.
- **AC-8 — Enemy variety [D3, A3]:** Across reachable encounters, at least three named enemies have recognizably different authored sprites/silhouettes and mechanically differing intent patterns. Their HP, block, and intent indicators remain visible alongside them.
- **AC-9 — Rewards and deck persistence [D2, D5]:** A non-boss win presents three designed card choices with distinct names, costs, art, text, and mechanics. Choosing one visibly adds one card to the run deck; deck size/composition confirms the addition; after returning through the map, the added card can appear and function in a later hand while prior HP and route progress remain intact.
- **AC-10 — Complete run and boss victory [M5, V4]:** It is possible without restarting or using debug controls to traverse title -> map -> combat -> reward -> map -> boss. Killing the boss halts gameplay and displays a themed victory screen with Retry and Title controls; both controls lead to their specified destinations.
- **AC-11 — Defeat and recovery [M5, V4]:** Allowing player HP to reach zero in any combat immediately stops further actions and opens a themed defeat screen that reports ascent progress and offers Retry and Title. Retry creates a clean run, and Title permits starting a clean run without closing the application.
- **AC-12 — Composition and coherence [V5, A1-A4]:** Inspection of title, map, combat, reward, victory, and defeat at 1280x720 finds no overlap or clipped required information, no screen dominated by empty space or raw widgets, consistent borders/palette/motifs, distinct readable card and enemy art, and animated feedback for map travel, card play, enemy action, reward selection, and transitions.
