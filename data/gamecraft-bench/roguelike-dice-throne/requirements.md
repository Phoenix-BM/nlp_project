# Overview

Dice Throne is a complete, polished fantasy dice-combat roguelike implemented as a Godot 4 project at `/workspace/game/`. A run takes a warrior from a styled title screen through a branching dungeon map, repeated dice-driven encounters, loot and shopping decisions, and a final boss. The defining progression system is the player's evolving dice pool: equipment replaces, upgrades, or adds physical faces on individual dice, changing the possible results and enabling different builds during a run.

The game must run as a continuous playable experience at 1280×720. It must launch successfully with `godot --headless --path /workspace/game --quit-after 5`, exit with code 0, and produce no fatal errors.

## Game Purpose

The player must make informed tactical choices by rolling at least five dice, locking useful results, and rerolling the remainder up to two times per combat turn. Because player and enemy outcomes are represented by visible ability faces, the player can understand upcoming attacks, defense, healing, and special effects. Route choices and face-modifying equipment must create meaningful build variation before the run culminates in a boss fight. A completed or failed run must report the player's progress and accomplishments.

# Functional Requirements

## 1. Run Start and Persistent Run State

- The title screen must display the name **Dice Throne**, animated tumbling dice, and glowing ability-face icons, plus a clear control that starts a new run. Starting a run must not require restarting the application. [V1, V2]
- A new run must give the player exactly five standard dice. Every standard die must initially contain six faces: sword, sword, shield, heart, skull, and blank. [M1]
- Run state must persist across screen transitions and include player health, current floor or map progress, dice and their current face configurations, collected equipment, total encounters won, and the best single-turn damage roll achieved in the run. [M5, D3, D5, V2]
- The normal flow must be title → map → selected node → any node-specific outcome → map, repeated until defeat or the boss result. Combat victories must lead to loot before the next map choice. Shop and rest nodes must return to the same run rather than resetting it. [V2]

## 2. Dungeon Map and Nodes

- The map must present multiple connected routes with at least one genuine branch where the player chooses between two or more reachable next nodes. Only currently reachable nodes may be selected. [D3]
- The map must visibly distinguish combat, elite, shop, and rest nodes with authored fantasy-themed icons or illustrations rather than differentiation by text or color alone. [D3, A1]
- Combat nodes must start a regular-enemy encounter; elite nodes must start a visibly stronger encounter; shop nodes must open a shop; and rest nodes must provide a clearly described recovery benefit that is applied to the current run. [D3]
- The route must ultimately lead to a boss node. Selecting it must start the run's boss encounter. [D4]
- Shops must display purchasable face modifications and purchasable new dice, their prices, the player's available purchasing resource, and whether each offer is affordable. A successful purchase must immediately update the run's dice pool or a selected die's faces and must deduct its price; an unaffordable purchase must not change state. [D3, M5]

## 3. Combat Display and Turn States

- The combat screen must simultaneously provide non-overlapping areas for the player character, enemy character, both health displays, player dice, enemy dice, the remaining-rerolls counter, face-effect feedback, and the current action control. All must remain legible at 1280×720. [V3, V4]
- Each combatant's current and maximum health must be visibly represented. Health may not exceed maximum health or fall below zero. Reaching zero health ends that combat immediately after the current effect finishes. [V3]
- A player combat turn must progress through these explicit states: initial roll, keep/reroll decisions, finalized player results, visible enemy roll, preview with both result sets visible, effect resolution, and next turn or combat end. Controls not valid for the current state must be disabled or hidden. [M1, M2, M4, V2, V3]
- At the start of each player turn, all player dice must roll simultaneously with a readable tumble/physics animation and land face-up. Each result must correspond to one of that die's current six face entries. [M1, A4]
- The enemy must roll its own visible, configured dice with a tumble animation after the player finalizes. The finalized player dice must remain visible while the enemy results are shown, so both complete sets can be inspected together before incoming effects finish resolving. Enemy results may not be hidden or chosen without a visible roll. [M4]

## 4. Keep, Reroll, and Finalize Interaction

- After the initial player roll, selecting an unlocked die must lock it; selecting it again before finalization must unlock it. Locked dice must remain on their current face while unlocked dice are rerolled. [M2]
- Locked and unlocked dice must have immediately distinguishable authored visual states. A locked die must remain in place and show a persistent glow or equivalent illustrated lock treatment. [M2, V4, A4]
- The player may initiate no more than two rerolls in a turn. Each reroll must animate all and only the unlocked dice and decrement the displayed counter once. A reroll must be allowed even if the player has locked no dice; if all dice are locked, the reroll action must be disabled because it would change nothing. [M2, V3]
- The reroll counter must start at 2 for every new player turn, display the remaining count, and prevent further rerolls at 0. [M2, V3]
- The player must be able to finalize before spending both rerolls. After finalization, locks and results may no longer be changed that turn. If the second reroll is used, the resulting roll must be finalizable without a third reroll. [M2]

## 5. Face Resolution and Feedback

- Every displayed face must use a large, distinct icon. At minimum, sword, shield, heart, skull, blank, fire-sword, and boss-only faces must be recognizable without relying solely on a text label or color. Blank faces must visibly read as intentional blanks and produce no effect. [M1, V4, A2]
- Player and enemy dice must use the same visible face-to-effect model. Each combatant's finalized results must be counted and resolved consistently according to its configured faces. [M3, M4]
- Sword faces must deal damage to the opposing combatant. Shield faces must create block that reduces incoming damage in the current resolution. Heart faces must restore health without exceeding maximum health. Skull faces must trigger a defined special ability for their owner rather than behaving as a sword, shield, heart, or blank. [M3]
- The interface must preview or narrate what each rolled icon contributes and must make resolution order and resulting health changes understandable. Damage reduced by block, healing, and special-ability outcomes must be visibly reported. [M3, V3]
- Each base face effect must have distinct audiovisual feedback: sword damage uses a slash impact and floating damage number; shield uses a defensive flash; heart uses a healing sparkle and visible health increase; skull uses a unique special-effect treatment. Dice tumbles and face activations must not resolve only through silent, instantaneous state changes. [M3, A4]
- Numerical strengths, special definitions, and resolution ordering must be internally consistent and available to the player through tooltips, an in-combat legend, or equivalent concise explanations. The best-roll statistic must update when a player turn's total damage exceeds the previous highest single-turn damage in that run. [M3, D5]

## 6. Enemies and Boss

- The game must contain at least six distinct regular or elite enemy types. Each type must have an authored character sprite or illustration and a materially different dice configuration; the set must include attack-focused, defense-focused, and special-ability-focused configurations. Text labels or simple color swaps alone do not count as distinct enemy presentation. [D1, A2]
- Enemy identity, health, dice count, die faces, and special-face meaning must be visible before or during the encounter so the player can adapt keep/reroll choices. [D1, M4]
- The final boss must have unique authored character art, higher-threat custom dice, and at least one unique boss-only face type absent from all regular-enemy dice. Its unique faces must have explained, visible gameplay effects. Defeating the boss must end the run in victory. [D4]

## 7. Loot, Equipment, and Face Modification

- Winning a combat or elite encounter must open a loot screen before returning to the map. Loot choices must show illustrated equipment icons, names, and exact changes to die faces. The player must be able to select an offered reward and, when a target is needed, select the die and face to modify. [M5, D2, V2, A2]
- The game must include at least eight distinct equipment items whose effects provide multiple categories of face modification: replacing an existing face, upgrading an existing face, and adding a new ability face by changing a selectable existing face. The item set must include offensive elemental upgrades, defensive conversions, and special-ability additions; items may not all apply the same modification under different names. [M5, D2]
- At least three of the available items must demonstrably alter the selectable faces of existing dice. Applying an item must update both the die's visible face set and its future roll possibilities. [M5]
- A Flame Sword item must replace one sword face on a selected die with a fire-sword face. The fire-sword must deal greater damage than a normal sword, with double normal-sword damage as the target behavior described to the player. [M5]
- An Enchanted Armor item must add a shield face to a selected die by replacing a selectable face on that six-faced die. The resulting die must still have exactly six rollable faces. [M5]
- Modification selection must reject invalid targets without consuming the item—for example, Flame Sword cannot target a die with no sword face. Before confirmation, the game must show the old face, the new face, and the affected die; after confirmation, the change must persist for the rest of the run. [M5, D2]
- New dice bought from shops must join the player's pool and be rollable on subsequent turns, so the active player pool remains at least five dice. [D3]

## 8. End-of-Run Results and Replay

- Player defeat must occur when player health reaches zero. Boss defeat must produce victory. Either outcome must transition to a themed results screen without requiring an application restart. [D4, D5, V2]
- Both death and victory results must show the outcome, floor reached, best single roll measured as the highest damage dealt in one player turn, every collected equipment item, and total encounters won. If no equipment was collected, the equipment field must explicitly say so. [D5]
- The results screen must provide a clear action to begin a fresh run and a clear action to return to the title screen. A fresh run must reset all run-specific health, map, dice, equipment, and statistics to their initial values. [V2]

## 9. Visual and Presentation Requirements

- Title, map, combat, loot, shop, rest, and results screens must share a coherent fantasy dice-combat art direction, typography, palette, bold icon style, and themed UI chrome. Primary interfaces may not be raw default Godot widgets. [V1, A1, A3]
- Dice must use polished illustrated or 3D-style bodies and authored face art; enemies must use character art; and each equipment item must use its own meaningful illustrated icon. Plain numbered squares, solid-color placeholders, and label-only variants are insufficient. [M1, D1, D2, A2]
- Health bars, buttons, counters, map connections, node frames, shop cards, and loot cards must use styled fantasy-themed assets or widgets. Programmatic rectangles or untextured geometry must not dominate the visible presentation. [A1, A3]
- Face icons must remain large and legible during rolling, locking, preview, and resolution. Player and enemy dice must be visually grouped and labeled, and no HUD element may obscure a die or another required combat indicator at 1280×720. [V3, V4]
- Screen transitions, dice rolls, locking, face activation, damage, healing, block, loot acquisition, and node selection must provide visible animation or feedback consistent with the shared art direction. [A4]

# Acceptance Criteria

1. **Build and launch:** Running `godot --headless --path /workspace/game --quit-after 5` succeeds with exit code 0 and no fatal errors. [BUILD]
2. **Initial run:** From the styled Dice Throne title screen, starting a run opens a branching map and provides five dice whose six faces are sword, sword, shield, heart, skull, and blank. [V1, V2, M1]
3. **Complete player roll:** In combat, at least five illustrated dice tumble and land with readable icons; a die can be toggled locked/unlocked, only unlocked dice reroll, and no more than two rerolls can occur before finalization. [M1, M2, V4, A4]
4. **Transparent contest:** After player finalization, the enemy visibly rolls configured dice; finalized player and enemy results are simultaneously readable before resolution, and the enemy faces cause visible effects. [M4]
5. **All core faces work:** A controlled or repeated playthrough can visibly demonstrate sword damage, shield mitigation, heart healing, and a skull special ability, each with a distinct effect; blanks do nothing. [M3]
6. **Combat HUD:** At 1280×720, player dice, enemy dice, health displays, reroll count, locks, and resolution feedback are all legible, visually distinct, and non-overlapping. [V3, V4]
7. **Enemy breadth:** Content inspection or play can identify at least six visually distinct non-boss enemy types with materially different dice, including attack-, defense-, and special-focused configurations. [D1]
8. **Face-building breadth:** Content inspection or play can identify at least eight illustrated equipment items with different replacement, upgrade, conversion, or special-face effects; at least three visibly change existing die faces. [M5, D2]
9. **Named modifications:** Flame Sword replaces a selected sword with a fire-sword that deals double normal-sword damage, and Enchanted Armor can replace a selected face with a shield; the modified faces appear on that die in later rolls. [M5]
10. **Branching run flow:** Without restarting, the player can travel through a genuine map branch and encounter combat, elite, shop, and rest node behavior; a shop can sell both modifications and a new die. A combat win proceeds through loot and back to the map. [D3, V2]
11. **Boss:** The route culminates in a visually distinct boss with custom dice and at least one explained face unavailable to regular enemies; defeating it produces victory. [D4]
12. **Results:** Death and victory each show floor reached, highest damage in one player turn, collected equipment, and encounters won, and allow a new run or return to title. [D5]
13. **Production presentation:** Across every screen, the game uses coherent authored fantasy art, illustrated dice faces, enemy sprites, equipment icons, themed interface chrome, animations, particles or comparable authored effects, and floating combat numbers; raw default UI and solid geometric placeholders do not dominate any primary screen. [V1, A1, A2, A3, A4]
