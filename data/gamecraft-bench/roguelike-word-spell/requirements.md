# Overview

Word Spell is a complete, playable Godot 4 micro-game in which a wizard advances through a branching dungeon by forming valid words from letter tiles. The run combines turn-based word combat, elemental substring effects, persistent tile-pool building, route selection, shops, rest stops, escalating floors, and a final boss. The presentation must be a polished magical/arcane vertical slice suitable for an itch.io or Steam page, not a prototype or collection of disconnected screens.

The primary play loop is: title screen → dungeon map → selected node → combat or non-combat interaction → combat reward when applicable → map → subsequent node. This continues across at least three increasingly difficult floors and ends in either player death or victory over the final boss. Run statistics persist across all of these transitions.

## Game Purpose

The game must create tension from choosing the longest and most synergistic valid word available in a random seven-tile hand before an enemy's telegraphed attack resolves. Players improve their odds over the course of a run by adding, upgrading, buying, selling, and removing tiles, and by selecting routes that balance combat rewards, healing, and shopping.

# Functional Requirements

## 1. Application and Run Flow

- **FR-1.1:** The game shall be implemented as a Godot 4 project located at `/workspace/game/` and shall launch without fatal errors.
- **FR-1.2:** On launch, the game shall show a styled title screen containing the name “Word Spell,” illustrated letter tiles arranged as a spell effect, and a control that starts a new run.
- **FR-1.3:** Starting a new run shall initialize the player's health, gold, statistics, dungeon progress, and a pool of exactly 20 common letter tiles, then display the first-floor map.
- **FR-1.4:** The game shall maintain one uninterrupted run through the title → map → node → reward → map flow; changing screens shall not reset health, gold, pool contents, upgrades, floor progress, or run statistics.
- **FR-1.5:** The dungeon shall contain at least three visibly identified floors. Encounter difficulty shall increase on later floors through stronger enemy health, damage, attack timing, or combinations of those attributes.
- **FR-1.6:** The last floor shall culminate in a boss encounter. The boss shall have substantially more health than regular enemies and enough health that it cannot be defeated by a single ordinary weak word, requiring multiple strong casts in normal play.
- **FR-1.7:** Player health reaching zero shall end the run in defeat. Defeating the final boss shall end the run in victory.

## 2. Dungeon Map and Nodes

- **FR-2.1:** Each floor map shall show the current floor and the player's current position, and shall present at least one genuine branch at which two or more reachable next nodes can be chosen.
- **FR-2.2:** Connections between nodes shall visibly communicate which destinations are reachable. A player may select only a node connected to the current position and may not revisit a completed node unless a displayed path explicitly permits it.
- **FR-2.3:** The map shall include visually distinct combat, rest, and shop node types, using themed node art rather than text labels alone.
- **FR-2.4:** Selecting a combat node shall start an encounter. Winning it shall open a reward screen before returning the player to the map.
- **FR-2.5:** A rest node shall offer a meaningful healing interaction that restores a displayed portion of missing health without exceeding maximum health, then mark the node complete and return to the map.
- **FR-2.6:** A shop node shall display specific tiles and/or tile upgrades with visible gold prices. The player shall be able to buy affordable offerings and sell tiles from the pool for gold. Purchases, sales, the updated pool, and the gold balance shall persist after leaving the shop.
- **FR-2.7:** Controls for completing or leaving rest and shop nodes shall be explicit; the player shall not have to restart the game to resume the route.

## 3. Combat State and Turn Sequence

- **FR-3.1:** Combat shall visibly display the player wizard's current and maximum health, the enemy's current and maximum health, the enemy's next-attack damage, its attack countdown, a seven-tile hand, a spelling bar, and indicators for available or activated elemental effects. These elements shall remain non-overlapping at 1280×720.
- **FR-3.2:** At the start of a player turn, the game shall draw seven tiles from the persistent player pool using a random draw process. Pool/discard reshuffling may be used when needed, but the hand shall contain seven tiles whenever at least seven usable tiles exist in the pool.
- **FR-3.3:** The player shall be able to drag individual hand tiles onto the spelling bar. Dropped tiles shall snap into ordered slots, and the visible word shall match the left-to-right tile order.
- **FR-3.4:** The player shall be able to rearrange tiles in the spelling bar and return tiles from the bar to the hand before submission. A tile instance may occupy only one location at a time.
- **FR-3.5:** A cast/submit control shall evaluate the assembled letters against a bundled word-validity source. The same submitted spelling shall always produce the same validity result; an empty spelling shall not be cast.
- **FR-3.6:** A valid word shall damage the enemy by a deterministic value that increases with word length. A seven-letter valid word shall deal more base damage than a three-letter valid word, and a three-letter valid word shall be categorized/presented as weak relative to longer words.
- **FR-3.7:** An invalid word shall deal no spell damage, show a visible fizzle effect and invalid-word feedback, and consume the player's turn.
- **FR-3.8:** After every submitted word, valid or invalid, the enemy attack countdown shall advance toward zero. When it reaches zero, the enemy shall deal its previously displayed next-attack damage to the player and then begin its next telegraphed attack cycle if both combatants remain alive.
- **FR-3.9:** The attack telegraph shall show both time-to-attack and damage clearly enough that the player can determine how many submitted turns remain and how much health will be lost. Enemy patterns may vary countdown duration and damage but shall not apply an untelegraphed normal attack.
- **FR-3.10:** After a resolved turn in which neither combatant has died, used tiles shall leave the hand and the hand shall replenish to seven from the pool for the next turn.
- **FR-3.11:** Enemy health reaching zero shall immediately prevent further enemy attacks, play defeat feedback, award combat gold, update run statistics, and open the post-combat reward screen.

## 4. Words, Elemental Effects, and Tile Rules

- **FR-4.1:** The game shall implement at least three distinct substring-triggered spell effects: a submitted valid word containing `fire` shall apply a burn effect, one containing `ice` shall apply a freeze effect, and one containing `heal` shall restore player health. Matching shall be case-insensitive.
- **FR-4.2:** Burn shall inflict clearly identified bonus damage or damage over time; freeze shall visibly delay, reduce, or cancel enemy attack progress; heal shall restore a displayed amount of health without exceeding maximum health. Each effect shall have a distinct illustrated icon and combat visual effect.
- **FR-4.3:** Elemental substrings shall be evaluated within the complete valid word rather than requiring the entire word to equal the trigger. If a word qualifies for multiple implemented effects, all qualifying effects shall resolve in a consistent displayed order.
- **FR-4.4:** The combat UI shall preview detected elemental triggers before submission or visibly announce them on resolution, and shall record each activation in the run's elemental-trigger statistic.
- **FR-4.5:** Letter tiles shall have visible rarity or special-status styling and shall include at least five mechanically distinct special variants across the game. The available variants shall include golden vowels that score double, enchanted consonants that trigger a stated bonus, and cursed tiles that impose a stated penalty when unused.
- **FR-4.6:** A golden vowel used in a valid cast shall contribute twice its normal scoring or damage contribution. An enchanted consonant's bonus shall activate only under its displayed condition. A cursed tile remaining unused when the turn is submitted shall apply its displayed penalty. Tile details shall communicate these rules before the choice or cast is committed.
- **FR-4.7:** Special tile artwork shall distinguish function and rarity through more than a text label or simple color swap; iconography, ornament, texture, or silhouette shall identify the variant while keeping its letter legible.
- **FR-4.8:** Enemy elemental weaknesses shall modify the outcome of matching elemental effects and shall be visible in combat so that the player can choose words strategically.

## 5. Enemies and Encounter Content

- **FR-5.1:** The game shall contain at least six distinct regular enemy types, plus the final boss.
- **FR-5.2:** Each of the six enemy types shall differ meaningfully from others in health pool, attack pattern, and elemental weakness; across the roster, these differences shall lead to different priorities for word length or elemental substrings.
- **FR-5.3:** Enemy types shall use genuinely distinct illustrated sprites or illustrated components. Names, text labels, programmatic shapes, or color swaps of one shared silhouette alone shall not constitute distinct enemy art.
- **FR-5.4:** Enemy behavior shall remain turn-based and readable: health changes, weakness bonuses, countdown changes, attack damage, and status effects shall be shown when they resolve.
- **FR-5.5:** Later floors shall draw from stronger enemies or stronger variants and shall not merely relabel otherwise identical encounters.

## 6. Rewards and Persistent Tile Management

- **FR-6.1:** Every regular combat victory shall present a reward screen with persistent choices that include all three management categories over the run: add a new tile, upgrade an existing tile, and remove a tile from the pool.
- **FR-6.2:** The reward interface shall identify the effect of each offered choice before confirmation. New-tile offers shall include the possibility of rare consonants, rare vowels, and tiles with bonus effects.
- **FR-6.3:** Adding a tile shall insert the selected tile instance into the draw pool. Upgrading shall modify a selected existing tile and retain its identity, such as turning an E into a golden double-scoring E. Removing shall permanently delete the selected tile instance for the remainder of the run.
- **FR-6.4:** A reward choice shall be applied once, visibly confirmed, and retained in every later hand draw, shop, and pool-management view.
- **FR-6.5:** The player shall never be allowed to remove or sell so many tiles that fewer than seven usable tiles remain, ensuring that combat can always produce a full hand.
- **FR-6.6:** Combat shall award a visible amount of gold. Gold shall be a run-persistent currency used by shop purchases and increased by valid tile sales.

## 7. Results and Statistics

- **FR-7.1:** Both defeat and victory shall display a themed results screen that clearly states the outcome.
- **FR-7.2:** The results screen shall show, at minimum: floor reached, longest valid word cast, total damage dealt, total tiles collected, and total elemental triggers activated.
- **FR-7.3:** The game shall track these values throughout the run. “Tiles collected” shall count tiles added to the pool during the run, “total damage” shall include applied base and bonus spell damage, and “elemental triggers” shall count each resolved elemental activation.
- **FR-7.4:** The results screen shall present a score derived from run performance, including floor reached and longest word cast, and shall provide an explicit control to start a new run or return to the title screen.

## 8. Presentation, Readability, and Feedback

- **FR-8.1:** Title, map, combat, reward, shop, rest, and results screens shall share a coherent magical/arcane word-casting art direction, typography, palette, and UI chrome.
- **FR-8.2:** Primary presentation shall use authored raster, vector, or pixel-art assets for backgrounds, letter tiles, enemies, spell effects, map nodes, icons, panels, and major controls. Raw default Godot widgets, flat solid fills, and untextured programmatic geometry shall not dominate the visible game.
- **FR-8.3:** At 1280×720, tile letters and tile effects shall be legible, enemy sprites shall be distinguishable, elemental icons/effects shall be identifiable, all HUD values shall fit their containers, and map nodes and connections shall be selectable without overlap.
- **FR-8.4:** Dragging a tile to a legal spelling-bar position shall animate it snapping into place. An illegal drop shall return the tile to its prior position without changing the word.
- **FR-8.5:** A valid cast shall play a casting animation before or while damage resolves. Each elemental effect shall include a distinct particle burst or equivalent authored animated effect. The enemy shall visibly react to damage, and an invalid cast shall produce a fizzle animation. State changes shall not occur silently.
- **FR-8.6:** Player damage, healing, gold changes, tile acquisition/upgrading/removal, enemy damage, status effects, and floor transitions shall each provide immediate visual feedback and updated readable values.

# Acceptance Criteria

- **AC-1 (Build; FR-1.1):** Running `godot --headless --path /workspace/game --quit-after 5` exits with code 0 and no fatal errors.
- **AC-2 (Title; FR-1.2, FR-8.1–FR-8.2):** Launching the game shows “Word Spell,” an authored letter-tile spell composition, and a start control in a coherent arcane visual style; gameplay does not begin before the player starts a run.
- **AC-3 (Continuous flow; FR-1.3–FR-1.7):** A tester can start with a 20-common-tile pool, choose a map node, finish its interaction, receive a combat reward where applicable, and continue on the map without a reset; the route spans at least three increasingly difficult floors and ends at the boss, defeat, or victory.
- **AC-4 (Word combat; FR-3.1–FR-3.10):** In combat, seven tiles can be dragged, reordered, and returned between the hand and spelling bar. A known valid three-letter word damages the enemy, a longer known valid word deals greater base damage, and a known invalid word deals no spell damage, visibly fizzles, and still advances the enemy countdown.
- **AC-5 (Telegraphs; FR-3.1, FR-3.8–FR-3.9):** Enemy current/max health, player current/max health, countdown, and next damage are simultaneously visible. Repeated casts reduce the countdown; at zero the exact telegraphed damage is applied, after which the next attack is telegraphed.
- **AC-6 (Elements; FR-4.1–FR-4.4):** Valid submitted words containing `fire`, `ice`, and `heal` respectively demonstrate three distinct outcomes—burn damage, attack delay/control, and capped healing—with distinct icons and effects; trigger statistics increase accordingly.
- **AC-7 (Tile variants; FR-4.5–FR-4.7):** At least five mechanically distinct special tile variants can be inspected. Tests confirm a used golden vowel doubles its contribution, an enchanted consonant resolves its described bonus, and an unused cursed tile applies its described penalty; each is identifiable through authored styling beyond a label or color alone.
- **AC-8 (Enemy depth; FR-4.8, FR-5.1–FR-5.5):** Content inspection or play exposes at least six regular enemy types with distinct illustrated art, health, attack patterns, and visible elemental weaknesses, plus a high-health boss. At least two enemies demand observably different elemental or word-length strategies.
- **AC-9 (Map; FR-2.1–FR-2.7):** The map visibly identifies floor and position, offers a branch of at least two reachable destinations, enforces connections, and includes distinct combat, rest, and shop nodes. Rest heals without exceeding maximum health; the shop supports priced purchase and tile sale; each returns to the continuing route.
- **AC-10 (Rewards and pool persistence; FR-6.1–FR-6.6):** Across combat rewards, the player can add a tile, upgrade an existing tile, and remove a tile. Confirmed changes appear in subsequent pool/hand views, removal/sale cannot reduce the pool below seven, and combat/shop gold changes persist.
- **AC-11 (Floors and boss; FR-1.5–FR-1.6, FR-5.5):** The map visibly transitions through at least three floors; sampled later encounters have increased mechanical difficulty; the final boss has more health than regular enemies and survives one ordinary weak cast.
- **AC-12 (Results; FR-7.1–FR-7.4):** Causing death and defeating the boss each open a styled outcome screen showing floor reached, longest valid word, total damage, tiles collected, elemental triggers, and a performance score, with a working new-run or title control.
- **AC-13 (Combat layout; FR-3.1, FR-8.3):** At 1280×720, all seven hand tiles, spelling bar, player health, enemy health, telegraphed countdown/damage, and elemental indicators are visible, legible, and non-overlapping.
- **AC-14 (Authored presentation; FR-2.3, FR-4.2, FR-4.7, FR-5.3, FR-8.1–FR-8.3):** Title, map, combat, tiles, enemies, shop, rest, rewards, and results use consistent themed art and styled chrome; real illustrated or pixel-art assets, rather than raw shapes or default controls, carry the primary visual presentation.
- **AC-15 (Animation and feedback; FR-8.4–FR-8.6):** Observation confirms tile snap and rejected-drop return animations, a valid casting animation, distinct elemental bursts, enemy hit reaction, invalid-word fizzle, and immediate visible updates for damage, healing, gold, tile changes, and floor transitions.
