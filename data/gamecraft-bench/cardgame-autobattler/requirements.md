# Overview

Cardgame Autobattler is a complete Godot 4 draft-and-watch micro-game. A match consists of the human player and seven simulated AI players. During each round, the player recruits creatures from a random shared-pool-style shop, manages a bench, arranges a limited front and back row, and may spend gold to improve the team level. When preparation ends, combat resolves automatically against an opponent. Round losses reduce player health, competitors are eliminated at zero health, and the match continues until the human player is eliminated or becomes the last surviving player.

The game must provide one uninterrupted, replayable flow from title screen through drafting, combat, round results, subsequent rounds, elimination, and final placement. It must launch as a valid Godot 4 project at `/workspace/game/` and run without fatal errors using the required headless build command.

## Game Purpose

The experience must make the preparation phase the player's strategic focus. The player chooses which random creatures to buy or sell, whether to save or spend gold, when to level, which tribal bonuses to pursue, and where to place each unit. Combat requires no tactical input; it visually demonstrates the consequences of those prior decisions. The intended fantasy is building an increasingly powerful, synergistic dream team in a warm fantasy tavern while the eight-player field steadily narrows.

# Functional Requirements

## 1. Application and Match Flow

- The game shall open on a title screen rather than directly in gameplay.
- The title screen shall show the game name on a wooden tavern sign, a non-default illustrated or pixel-art tavern interior, creature silhouettes seated at tables, and an interactive **Find Match** control styled as a tavern door.
- Activating **Find Match** shall initialize an eight-player match consisting of the human player and seven AI competitors, then transition into round 1's Shop Phase.
- Every non-eliminating round shall follow this connected sequence: Shop Phase, Combat Phase, Round Results, then the next Shop Phase.
- Round Results shall clearly communicate at least the combat outcome, health damage if any, the human player's remaining health, and the number of competitors remaining before allowing or automatically performing the transition to the next round.
- An AI competitor whose health reaches zero shall be removed from subsequent rounds. The human player shall be assigned a final placement when eliminated; if all opponents are eliminated first, the human player shall be assigned first place.
- Match termination shall transition to a Final Placement screen that displays the human player's numerical rank among all eight competitors and clearly identifies victory when the player places first.
- The player shall be able to reach every phase and complete a match without restarting the application.

## 2. Shop Phase and Creature Management

- Each Shop Phase shall display between three and five randomly selected creature offers. Offer selection shall be refreshed for each round and shall use the current level's shop-quality distribution.
- Each offer shall visibly present the creature's unique name, illustrated sprite, purchase price, attack, health, tribe, and concise ability information.
- Buying an offer shall be allowed only when the player has enough gold and has an available bench or legal board slot. A successful purchase shall deduct the exact price, remove the offer from the shop, and place the creature on the bench or directly in the selected legal board position.
- If the player lacks gold or storage space, the purchase shall not change game state and shall provide visible feedback explaining the blocking condition.
- The bench shall have a visible, finite set of slots separate from the combat board. Benched creatures shall not participate in combat or count toward active tribal synergies.
- The player shall be able to sell any owned creature during the Shop Phase. Selling shall remove it from the bench or board and immediately grant a displayed partial refund that is greater than zero and less than its purchase price.
- The Shop Phase shall show a visible countdown timer and a **Ready** control. Reaching zero or activating **Ready** shall lock purchases, sales, leveling, and placement and transition to Combat Phase.
- Shop offers shall animate into view or visibly refresh between rounds; creature purchases, sales, and placements shall provide immediate themed visual feedback.

## 3. Board Arrangement and Positioning

- The player's board shall be a visibly textured playing surface divided into labeled or visually unmistakable front-row and back-row slots.
- The number of occupied board slots shall never exceed the player's current board-size limit. The current limit and occupied count shall be visible in the Shop Phase.
- During the Shop Phase, creatures shall be draggable between bench slots and legal board slots and between board positions. Dropping on an illegal or occupied destination without a valid swap shall return the creature to its origin and visibly indicate rejection.
- Dropping one owned creature onto another valid occupied slot may swap their positions; no creature may be duplicated or lost during movement.
- Front-row creatures shall be eligible targets before protected back-row creatures. Back-row creatures shall become targetable when no valid protecting front-row target remains or when an explicit ability permits bypassing the front row.
- Ranged creatures placed in the back row shall be able to attack while protected by the front row. At least some creature types shall have an ability whose effect or eligibility changes based on front- versus back-row placement.
- Board changes shall update active synergy counts and displayed creature effects before combat begins.

## 4. Creature Roster and Abilities

- The game shall contain at least 15 distinct creature types spanning low-cost fodder through high-cost powerhouses.
- Every creature type shall have a unique name and a distinct authored illustrated or pixel-art sprite, rather than a primitive, label-only variation, or color swap.
- Creature types shall differ meaningfully in their combination of cost, attack, health, tribe, attack range or positional role, and ability; the roster shall not reuse identical stat and ability profiles for every type.
- Each creature shall belong to at least one of the five required tribes: Beast, Undead, Mech, Dragon, or Elemental. Its tribal identity shall be apparent in both its art and its card iconography.
- The roster shall include abilities covering all three trigger classes: start-of-combat, on-attack, and on-death. Ability text shall identify the trigger and effect.
- Ability resolution shall produce its defined gameplay effect and a visible, tribe-appropriate effect so that the trigger can be recognized without reading debug text.

## 5. Tribal Synergies

- Beast, Undead, Mech, Dragon, and Elemental shall each have three escalating synergy tiers activated by 2, 4, and 6 active board creatures of that tribe.
- A higher tier shall replace or build upon the lower tier and shall be stronger than it. Synergies shall make meaningful combat changes through attack, health, resurrection, or another explicit special effect.
- The Beast synergy shall include an escalating attack benefit. The Undead synergy shall culminate in a once-per-combat resurrection effect when its required formation/tier condition is met, including the described full-row Undead strategy.
- A themed synergy tracker shall remain visible during team preparation. For all five tribes it shall show a distinct tribe icon, the current active-board count, the 2/4/6 thresholds, the active tier, and progress toward the next tier.
- Active tiers shall be visually distinguished from potential or locked tiers. Bench creatures shall not increase tracker counts.
- Synergy bonuses shall be applied at combat start from the final locked board composition and shall be reflected in combat statistics or effects.

## 6. Economy and Level Progression

- The interface shall continuously show the player's current gold, current level, round number, and cost to reach the next level during the Shop Phase.
- Base gold income shall increase as the round number advances; it shall not remain a single flat value for the entire match.
- At the start of a round, the player shall receive interest equal to 1 gold for every complete 10 gold saved at the defined income checkpoint. The game shall expose the interest earned in the income or results feedback.
- Consecutive wins and consecutive losses shall be tracked independently. A qualifying win streak and a qualifying loss streak shall each grant bonus gold, and the awarded streak bonus shall be visible.
- The results or income presentation shall break down base income, interest, and streak bonus so the resulting gold total can be understood.
- A level-up action shall be available only during the Shop Phase, cost the displayed amount of gold, and fail without state change when funds are insufficient.
- A successful level-up shall deduct its cost, increase the player's level, increase the maximum board size, and improve shop quality by increasing access to stronger and more expensive creatures.

## 7. Automatic Combat

- Combat shall begin with the locked player board and a visible opponent board. No player command shall be required or accepted to select attacks, targets, or abilities once combat starts.
- Start-of-combat abilities and synergy bonuses shall resolve before normal attacks and shall provide visible effects.
- Living creatures shall attack in a deterministic displayed order. On its turn, a creature shall select the nearest legal living enemy, respecting front-row protection and any explicit range or targeting rule.
- An attack shall animate the attacker toward or visually connect it to the target, apply damage, trigger any applicable on-attack ability, and then return or settle before the next attack begins.
- Every combat creature shall have a visible health bar. Damage and healing shall animate the bar smoothly from its previous value to its new value rather than snapping in one frame.
- A creature whose health reaches zero shall cease acting and targeting immediately, resolve its on-death ability once if applicable, play a visible multi-frame death effect, and then disappear from the board.
- Combat shall continue automatically until one side has no living creatures or a defined draw condition is reached. The visuals shall make the winner or draw unambiguous.
- Ability triggers, attacks, health changes, and deaths shall be paced sequentially enough for the player to follow the causal order.

## 8. Health, Opponents, and Elimination

- The human player and each AI competitor shall have a visible or inspectable health pool initialized above zero.
- If the human player loses combat, health damage shall be calculated from the number of surviving enemy creatures; more survivors shall cause more damage than fewer survivors. A win or draw shall not apply losing-round damage to the human player.
- AI matchups shall also be simulated each round so AI competitors can lose health and be eliminated; the field shall not be a static list.
- The Shop Phase or Results presentation shall show the human player's health, the current number of surviving competitors, and enough standings information to communicate escalating elimination pressure.
- Reaching zero health shall eliminate that competitor. Eliminated competitors shall not re-enter the match.
- Elimination announcements shall use a visible animated banner or transition and shall not appear as a single-frame state change.

## 9. Visual Presentation, Feedback, and Animation

- All gameplay shall remain readable and non-overlapping at a 1280×720 viewport. The Shop Phase shall simultaneously and clearly expose shop offers, board, bench, gold, level, round, health, phase timer, board-size limit, and synergy tracker.
- The visual language shall be consistent across title, shop, board, creatures, icons, combat, results, and placement screens: a warm fantasy-tavern palette dominated by wood tones and gold accents.
- The board shall use an authored texture; shop offers shall use illustrated card frames; each tribe shall use its own authored icon; controls and panels shall use themed widgets and fonts. Default Godot-gray UI, untextured geometry, raw solid-color primitives, and placeholder-only presentation shall not be used for visible final assets.
- Creature sprites, card art, and effects shall share one coherent illustrated or pixel-art style. Each creature's visual design shall be distinct and communicate its tribe.
- Creature placement, shop refresh, attacks, ability triggers, deaths, health-bar changes, round transitions, and elimination announcements shall each use smooth multi-frame tweens or sprite animation. Screen and round transitions shall use fades or slides rather than hard cuts.
- Interactive controls shall visibly respond to hover, press, success, disabled, and failure states where applicable.

# Acceptance Criteria

## Build and End-to-End Flow

- **BUILD:** Running `godot --headless --path /workspace/game --quit-after 5` exits with status 0 and reports no fatal errors.
- **V3 / A1:** From launch, the tester can activate the tavern-door **Find Match** button and traverse Title → Shop → Combat → Round Results → next Shop repeatedly → Elimination → Final Placement without restarting; the title uses the required authored tavern scene and themed game-name presentation.
- **M3:** A match begins with exactly eight competitors total. Round losses reduce health according to surviving-enemy count, AI players are progressively eliminated, and match end shows the human player's final rank from 1 through 8.

## Draft, Economy, and Positioning

- **M1:** In one Shop Phase, the tester can observe 3–5 random offers, buy an affordable creature into the finite bench or board, drag it to a legal board slot, sell it for a positive partial refund, and enter combat using either the timer or **Ready**.
- **D3:** Across multiple rounds, base income demonstrably rises; saving at least 10 gold yields 1 interest per complete 10 saved; both a qualifying win streak and loss streak award bonus gold; and purchasing a level increases both board capacity and access to higher-quality shop units.
- **D4:** The tester can rearrange creatures between front row, back row, and bench by dragging. Enemy attacks prioritize protected front-row units, a back-row ranged unit attacks while protected, and at least one displayed ability changes behavior with row placement.
- **V1:** At 1280×720, shop cards with stats and tribal identity, board, bench, gold, level, round, health, timer, board capacity, and synergy information are simultaneously legible and do not overlap.

## Content and Synergies

- **D1:** The tracker visibly contains Beast, Undead, Mech, Dragon, and Elemental, each with 2/4/6 thresholds and distinct authored iconography. Fielding the required counts activates three observably escalating combat bonuses, while benched units do not count.
- **D2:** Content inspection finds at least 15 uniquely named creature types with distinct authored sprites and non-identical combinations of stats, cost, tribe, and abilities, including both inexpensive and high-cost units.
- The roster includes functioning start-of-combat, on-attack, and on-death abilities, and includes the Beast attack synergy and an Undead once-per-combat resurrection strategy.

## Combat and Presentation

- **M2:** After preparation ends, combat completes with no player combat input: units act in order, target the nearest legal enemy with front-row priority, execute all three trigger classes, track health, and remove units at zero health.
- **V2:** A tester can identify every attack, ability trigger, health loss, death, and final outcome from animated visual cues; health bars interpolate visibly and defeated creatures play a death effect before disappearing.
- **A2 / A3:** Every visible screen uses a coherent warm tavern visual language with wood and gold theming, textured board and backgrounds, illustrated card frames and creature sprites, distinct tribal art and icons, and styled controls; no final gameplay element relies on default widgets or primitive placeholders.
- **A4:** Placement, shop refresh, attacks, abilities, death, health changes, round changes, and elimination announcements all animate over multiple frames, and screen changes use a fade or slide with no hard cuts.
