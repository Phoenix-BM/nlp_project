# Overview

Auto Chess is a complete, polished Godot 4 auto-battler micro-game. Eight competitors—one human player and seven AI players—participate in an elimination tournament. The human player makes strategic decisions during preparation by drafting units from a shared-style shop economy, managing gold, upgrading units, pursuing trait synergies, increasing player level, and arranging a formation on a multi-row grid. Combat then resolves automatically. Round losses reduce health, eliminated competitors leave the tournament, and play continues until the human player is eliminated or is the sole survivor.

The game shall use a coherent fantasy-arena presentation suitable for a shippable vertical slice. Character art, arena tiles, shop cards, bench, menus, HUD, scoreboard, effects, and result screen shall share a deliberate palette and visual language rather than Godot default controls, plain geometric placeholders, or text-only representations.

## Game Purpose

The game shall create a recurring tension between immediate army strength and long-term economic growth. The player must be able to improve survival odds by spending gold on units, rerolls, and leveling, while retained gold generates interest and can support a later power increase. Draft choices, unit upgrades, active trait synergies, and front-line/back-line positioning shall all have observable effects on combat outcomes.

# Functional Requirements

## 1. Application Flow and Tournament State

- **FR-1.1 [M5]** The application shall launch into a styled title or lobby flow and allow the player to start a tournament without developer intervention.
- **FR-1.2 [D3]** The lobby shall visibly present eight distinct competitor portraits: one identified human player and seven AI competitors.
- **FR-1.3 [M5]** Each tournament round shall proceed through preparation, automatic combat, round resolution, and advancement to the next round unless the tournament has ended.
- **FR-1.4 [M5]** The HUD shall identify the current phase and round. Preparation shall have a visible countdown; reaching zero shall automatically lock preparation and begin combat.
- **FR-1.5 [M5, D3]** Every competitor shall have persistent health. A combat loser shall take health damage based on the surviving enemy force, and the resolution shall visibly identify the loser, damage amount, and resulting health.
- **FR-1.6 [M5, D3]** A competitor whose health reaches 0 shall be eliminated and shall no longer participate in subsequent matchups. Elimination must be reachable through ordinary play.
- **FR-1.7 [M5]** The tournament shall end for the human player when the player is eliminated or when all seven AI competitors have been eliminated. It shall then show a styled result screen containing final placement and key run statistics, including at minimum rounds survived, wins/losses, and a meaningful economy or army statistic.
- **FR-1.8 [M5]** The result screen shall offer a working action to begin a new tournament or return to the title/lobby, resetting all run-specific state.

## 2. Preparation, Shop, Bench, and Board

- **FR-2.1 [M1]** During every preparation phase, the shop shall display five purchasable unit cards. Each card shall show illustrated unit art, name, purchase cost, tier, and trait information.
- **FR-2.2 [M1]** Selecting a shop unit when the player has enough gold and bench capacity shall deduct its exact cost, remove that offer from the shop, and add a corresponding unit to the bench with visible motion or feedback.
- **FR-2.3 [M1, V3]** A purchase attempted without enough gold, or without a legal destination, shall not change ownership or gold and shall provide immediate visible failure feedback on the relevant balance, card, or destination.
- **FR-2.4 [M1, V2]** The preparation layout shall show the shop, player bench, player board, and opponent side simultaneously as distinct, non-overlapping themed regions. Board cells and legal drop targets shall be visibly distinguishable.
- **FR-2.5 [M1, V2]** The player shall be able to drag owned units between bench slots and legal player-side board cells, and between player-side board cells, during preparation. A legal drop shall visibly move or swap the unit; an illegal drop shall leave the formation unchanged and visibly reject the action.
- **FR-2.6 [D4]** The combat board shall contain multiple rows and columns, permitting meaningful front-line, back-line, and lateral formations rather than a single row.
- **FR-2.7 [D5]** The player shall be able to reroll the shop for a clearly displayed gold cost. A successful reroll shall deduct that cost and replace the current offers with a newly generated set; insufficient gold shall preserve the offers and show visible failure feedback.
- **FR-2.8 [D5]** Shop contents shall also refresh between rounds so that offers do not remain permanently fixed.
- **FR-2.9 [D5]** The player shall have a persistent level that increases over time and/or through a clearly priced experience purchase. Level shall determine the maximum number of fielded units and alter shop odds to make higher-tier units increasingly available.
- **FR-2.10 [D5]** The interface shall show the current level, progress toward the next level, board-unit cap, and shop tier information sufficiently for the player to observe at least two distinct power tiers.
- **FR-2.11 [D5]** Attempts to field more units than the current cap shall fail without losing the unit and shall visibly communicate that the cap has been reached.

## 3. Units, Traits, and Upgrades

- **FR-3.1 [D1]** The game shall contain at least six distinct unit types. Each type shall have unique illustrated or pixel-art character artwork and a recognizable silhouette, and shall differ meaningfully in statistics and/or combat behavior.
- **FR-3.2 [D1]** The roster shall represent multiple combat roles, including melee front-line durability, ranged damage, and at least one assassin-like or support behavior. Range, targeting, movement, attack cadence, ability, or defensive characteristics shall make these roles observable in combat.
- **FR-3.3 [M4]** Whenever the player owns three eligible copies of the same unit at the same star level across bench and board, they shall automatically combine into one unit of the next star level. The merge shall consume exactly three copies and preserve the upgraded unit for later rounds.
- **FR-3.4 [M4, A2, V3]** A star upgrade shall visibly transform the unit through changed character treatment, increased scale/detail, star indicators, and an animated effect; it shall also increase defined combat statistics. The player shall be able to inspect the resulting star level and improved values.
- **FR-3.5 [D2]** Every unit shall belong to one or more named class/origin traits. At least three distinct synergy types shall exist, each with explicit activation thresholds and a different observable gameplay bonus.
- **FR-3.6 [D2]** Synergy counts shall be calculated from eligible units currently fielded on the player board, not merely owned bench units. Each bonus shall activate and deactivate immediately when formation changes cross its threshold.
- **FR-3.7 [D2, V1]** A persistent synergy tracker shall show current counts, the next threshold, and visually distinguish active bonuses from upcoming bonuses. Active effects shall be reflected in combat statistics, behavior, or visible status effects rather than existing only as labels.

## 4. Automatic Combat and Positioning

- **FR-4.1 [M2]** When combat begins, direct formation editing and combat commands shall be disabled. All fielded units shall act without player input until one side has no living units or a defined combat timeout resolves the round.
- **FR-4.2 [M2]** Units shall autonomously select valid enemies, move into attack or ability range, perform basic attacks, gain/use an ability resource or cooldown, cast distinct abilities, take damage, and die at zero health.
- **FR-4.3 [M2, V3]** Combat shall make movement, attack impacts/projectiles, ability casts, health changes, and deaths visually readable through animation, effects, health bars, and removal/death treatment. Combat shall not resolve only through text or an instantaneous state jump.
- **FR-4.4 [D4]** Target selection and travel distance shall make placement consequential: front-row units shall normally be engaged before protected back-row units, while role-specific behaviors such as assassins may deliberately bypass or reach the back line.
- **FR-4.5 [D4]** Attack range, collision/pathing, and targeting shall use actual cell or world position so that changing the formation while keeping the same roster can change engagement order and combat outcome.
- **FR-4.6 [M2, M5]** Combat shall visibly resolve to a winner or a consistently defined draw result, then transition to round resolution. Surviving enemy units shall contribute to loser damage under a consistent displayed rule.
- **FR-4.7 [A5]** Round start/end transitions, attacks, abilities, deaths, and damage resolution shall use animation, tweening, particles, or equivalent authored motion. The arena shall retain subtle ambient life during preparation.

## 5. Economy

- **FR-5.1 [M3]** Gold shall be a persistent tournament resource. Buying units, rerolling, and any paid leveling action shall deduct gold; unused gold shall carry into subsequent rounds.
- **FR-5.2 [M3]** After each round, the player shall receive an itemized payout comprising base income, interest derived from saved gold, and a win- or loss-streak bonus when the applicable streak threshold is met.
- **FR-5.3 [M3]** Interest shall increase at defined savings thresholds and may have a defined cap. The current or upcoming interest amount and the threshold rule shall be visible before the player commits spending.
- **FR-5.4 [M3, V3]** Gold gains and expenditures shall update the balance accurately and use visible animated feedback. No transaction shall reduce gold below zero.
- **FR-5.5 [M3]** Win and loss streak state shall persist across rounds, reset or change consistently when the result changes, and affect payouts according to a player-visible rule.

## 6. AI Competitors and Scoreboard

- **FR-6.1 [D3]** All seven AI competitors shall remain simulated concurrently while alive, each maintaining its own health, roster/board state, and economy or equivalent progression state.
- **FR-6.2 [D3]** AI competitors shall draft and field formations according to strategies that can produce differences in unit choice, trait focus, power, or positioning. At least three AI opponents must be available as distinct active competitors at all times before eliminations reduce the field.
- **FR-6.3 [D3]** Each round shall resolve matchups for living competitors, including non-player pairings, and apply their results and health damage so the overall field can be whittled down to one survivor.
- **FR-6.4 [D3]** A scoreboard available between rounds shall list all eight competitors with portrait, identity, current health, and elimination state; it shall update after every resolution and make the human player's standing clear.
- **FR-6.5 [V2]** During the player's combat, ownership and opposing sides shall be visually distinct, and the current opponent shall be identified by portrait/name and health.

## 7. HUD, Feedback, and Presentation

- **FR-7.1 [V1]** During gameplay, the HUD shall continuously show current gold with a custom coin treatment, player health with a custom heart/shield icon or gauge, round number, phase/timer, level/unit cap, and synergy tracker in clear non-overlapping regions.
- **FR-7.2 [V2, A3]** Board cells shall use textured or illustrated fantasy-arena flooring. The board, bench, and shop shall use visually distinct themed backgrounds and borders rather than one undifferentiated flat surface.
- **FR-7.3 [A4]** Shop cards, controls, icons, synergy badges, scoreboard, tooltips/panels, lobby, and result screen shall use custom themed assets and styled widgets; raw Godot defaults and debug-style text rows are not acceptable as the final presentation.
- **FR-7.4 [A1, A2]** Unit art shall remain legible against the board, distinct across unit types, and consistent with the fantasy-arena style. Teams, selection state, star level, and active effects shall be readable without replacing character art with colored rectangles.
- **FR-7.5 [V3, A5]** Buying, dragging, dropping, rerolling, leveling, merging, gold changes, phase transitions, combat hits, deaths, and round damage shall each cause an observable visual response. Important state changes shall not rely solely on text messages or instantaneous cuts.

## 8. Robustness and Boundary Conditions

- **FR-8.1** Empty bench slots, empty board cells, sold-out shop slots, dead units, and eliminated opponents shall be handled without invalid interactions or fatal errors.
- **FR-8.2** Phase changes shall cancel or finalize active drag operations safely; the player shall not be able to buy, reroll, level, or reposition units during combat unless an explicitly presented action is designed for that phase.
- **FR-8.3** If one side enters combat with no fielded units, that side shall lose through the standard visible resolution flow rather than leaving combat unresolved.
- **FR-8.4** Simultaneous final deaths and combat timeout shall use a deterministic draw/tiebreak rule, apply a consistent outcome, and always advance the tournament.
- **FR-8.5** The project shall run in Godot 4 and launch headlessly from `/workspace/game` without fatal startup errors.

# Acceptance Criteria

- **AC-1 [BUILD]** Running `godot --headless --path /workspace/game --quit-after 5` exits successfully with status 0 and no fatal errors.
- **AC-2 [M1, V2, V3]** In preparation, five illustrated shop cards are visible alongside distinct shop, bench, and multi-row board zones. Buying an affordable card decreases gold and visibly adds its unit to the bench; an unaffordable purchase fails visibly and leaves gold unchanged; the bought unit can be dragged to a highlighted legal board cell.
- **AC-3 [M2, D4, V3]** When preparation expires, editing locks and both formations autonomously move, target, attack, cast abilities, lose displayed health, and die with animation until a visible winner is declared. Moving the same ranged/tank roster between front and back rows before separate combats can change engagement order or outcome.
- **AC-4 [M3]** Across consecutive rounds, gold carries forward and the displayed payout separately accounts for base income, savings interest, and any active win/loss streak bonus. Purchases and rerolls deduct their shown costs, and retained savings yield more income at a documented interest threshold.
- **AC-5 [M4]** Acquiring three same-unit, same-star copies consumes them and creates one permanent higher-star unit with improved statistics, visible star/character treatment, and an upgrade animation.
- **AC-6 [M5]** A playable run traverses title/lobby, preparation, combat, loser damage, subsequent rounds, competitor elimination, and a result screen. Human health falls after losses, reaching 0 produces an elimination result, and eliminating all opponents produces a first-place/victory result.
- **AC-7 [D1]** The playable roster contains at least six visually distinct illustrated unit types, with observable differences spanning melee, ranged, tank, and assassin or support behaviors.
- **AC-8 [D2]** At least three class/origin synergies can be activated by fielding their threshold counts. The tracker distinguishes active and upcoming thresholds, and each active synergy produces an observable combat effect.
- **AC-9 [D3]** The lobby and scoreboard contain one human and seven AI competitors. At least three AI opponents demonstrably maintain distinct boards, health, and strategy, all non-player matchups update the tournament, and eliminated competitors are marked on the scoreboard.
- **AC-10 [D5]** Paying the displayed reroll price replaces shop offers. Level progression increases the field cap and changes access/odds so at least two unit power tiers can be observed in play.
- **AC-11 [V1]** At all gameplay phases, gold, player health, round, phase/timer, level/cap, and active synergies are readable in separate themed HUD regions with icons, gauges, cards, or badges and without overlap.
- **AC-12 [A1–A5]** The title/lobby, portraits, character sprites, textured arena, shop, bench, HUD, scoreboard, effects, and result screen form a coherent fantasy-arena presentation. They do not use default Godot gray controls, plain colored geometry as final character/arena art, or text-only feedback; combat, upgrades, economy changes, transitions, and ambient board details include visible authored motion.
