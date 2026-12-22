# Overview

Chess Variant is a complete, playable Godot 4 tactical chess micro-game that combines recognizable chess movement with hit points, adjacent combat, cooldown-based special abilities, and board terrain. It presents a polished medieval-fantasy vertical slice with a sequential campaign, tactical AI, authored visual assets, animated feedback, and a complete title-to-results play loop.

The terms **player** and **enemy** identify the two opposing sides. A **turn** is one side's opportunity to perform one legal move, attack, or ability action. A **level** is a predefined battle with its own board layout, terrain, rosters, objective, and difficulty. Exact HP, damage, cooldown, and ability-range values may be selected during balancing, but they shall be defined per piece type, displayed where relevant, and applied consistently.

## Game Purpose

The game shall reward chess intuition while forcing the player to account for persistent HP, terrain control, unique powers, and cooldown timing. Early campaign levels shall teach individual mechanics before later levels combine additional piece types, more complex terrain layouts, and stronger AI. The primary player goal in every battle is to capture the enemy king while preventing the capture of the player's king.

# Functional Requirements

## Application Flow and Campaign

- **FR-01 — Launch and title:** The project shall launch without fatal errors in Godot 4 and open on a styled title screen that identifies the game and provides a control to enter the campaign.
- **FR-02 — Campaign map:** Entering the campaign shall show a medieval-fantasy level-select map containing at least five sequential levels. Each level node shall visibly communicate whether it is locked, unlocked, or completed.
- **FR-03 — Progression gates:** Level 1 shall be available initially. Completing a level shall mark it complete and unlock the next sequential level. A locked level shall not be playable.
- **FR-04 — Escalation:** The campaign shall increase difficulty across its levels. Early levels shall introduce one mechanic at a time; later levels shall use additional piece types, more complex combinations and placements of terrain, and stronger AI decision-making.
- **FR-05 — Level setup:** Selecting an unlocked level shall load its predefined board, terrain layout, player roster, enemy roster, and a visible objective. Terrain placement and/or roster composition shall vary between levels so that levels present distinct tactical situations.
- **FR-06 — Results:** Capturing the enemy king shall end the battle in victory; loss of the player's king shall end it in defeat. A styled result screen shall state the outcome. Defeat shall offer Retry and a return to campaign selection. Victory shall offer Retry, a return to campaign selection, and advancement to the next level when one exists.
- **FR-07 — Retry and advance:** Retry shall restart the current level from its initial state. Advance shall load the newly unlocked next level, or return to the campaign map after the final level.
- **FR-08 — Piece unlocks:** Campaign progression shall unlock new player piece types for use in later levels; all piece types shall not be available from the start. Each new-piece unlock shall be communicated by a dedicated reveal that shows the piece's identity and its tactical capability before the player continues.

## Board, Turns, and Selection

- **FR-09 — Board:** Battles shall use a clearly bounded grid board with individually distinguishable tiles and visible tile borders. Every piece and terrain effect shall occupy a specific tile.
- **FR-10 — Side distinction:** Player and enemy pieces shall be immediately distinguishable through consistent visual treatment while preserving unique silhouettes for each piece type.
- **FR-11 — Turn ownership:** Player and enemy turns shall alternate. The HUD shall clearly identify whose turn it is, and player input shall not move or activate enemy pieces or take battle actions during the enemy turn.
- **FR-12 — Selection:** Clicking or tapping a player piece on the player's turn shall select it, show its details in the HUD, and highlight only its currently legal movement destinations. Selecting another eligible player piece shall replace the selection.
- **FR-13 — Movement validation:** A movement action shall be accepted only when its destination obeys that piece's defined chess-style movement pattern, board occupancy, path-blocking rules where applicable, board boundaries, and impassable terrain. Clicking an invalid destination shall not consume the turn or alter board state.
- **FR-14 — Standard movement families:** The roster shall contain at least four distinct piece types whose normal moves use different recognizable chess movement families, including examples such as orthogonal sliding, diagonal sliding, and L-shaped jumping. Sliding pieces shall not pass through occupied or blocking tiles; a jumping movement pattern may pass over intervening tiles but may not land on an illegal tile.
- **FR-15 — Movement action:** Completing a legal move shall animate the piece from origin to destination, resolve the destination terrain effect, consume the acting side's turn, update cooldowns, and then pass control to the other side unless the battle has ended.

## Pieces, Statistics, and Combat

- **FR-16 — Piece diversity:** At least four distinct piece types shall exist. Each shall have a unique authored sprite or illustration, silhouette, movement pattern, special ability, stat profile, and tactical role; variants differentiated only by name or color do not count as distinct types.
- **FR-17 — Statistics:** Every piece, including kings, shall have a piece type, side, current and maximum HP, attack damage, movement definition, ability, and cooldown state. Multiple-hit survival shall be possible: pieces shall not universally disappear after one damaging hit.
- **FR-18 — Adjacent combat:** A piece shall be able to attack an adjacent enemy piece when allowed by the active-turn rules. An attack shall deal damage based on the attacker's defined damage stat, consume the turn, and provide visible hit and HP-change feedback.
- **FR-19 — Defeat and removal:** When a non-king piece's HP reaches zero, it shall be removed from the board with a visible capture/removal effect. When a king's HP reaches zero, or the king is otherwise captured through the same combat rules, the battle shall immediately resolve in favor of the opposing side.
- **FR-20 — State visibility:** Selecting a piece shall display at minimum its type, current and maximum HP, ability name or icon, ability description sufficient to understand its effect, and current cooldown. Damage and healing shall visibly update HP values or bars.

## Special Abilities and Cooldowns

- **FR-21 — Unique abilities:** Each piece type shall have a unique special ability. Across the roster, abilities shall include the tactical roles represented by charge or dash, shield, teleport, and area attack; each ability's targets, range, and effect shall be explicitly encoded and consistently enforced.
- **FR-22 — Ability control:** The selected piece's ability shall be represented by a themed button with an illustrated frame and a visible cooldown display. Activating an available targeted ability shall show its valid target or effect tiles before confirmation. Ability-range highlights shall be visually distinct from normal-move highlights.
- **FR-23 — Ability validity:** An ability shall only be confirmable when its piece is eligible, its cooldown is zero, and the chosen target satisfies that ability's rules. Invalid targets and abilities still cooling down shall be rejected without consuming the turn.
- **FR-24 — Ability turn cost:** A confirmed ability shall apply its defined effect, consume the entire acting side's turn, start that ability's defined cooldown, and show ability-specific visual feedback such as a charge trail, shield effect, teleport flash, projectile, or area impact.
- **FR-25 — Cooldown timing:** Cooldowns shall decrease according to a single documented in-game convention as turns advance. The displayed counter shall always match the remaining wait, and an ability shall become usable again only when its counter reaches zero. The AI shall obey identical cooldown rules.

## Terrain

- **FR-26 — Terrain set:** The game shall include at least three visually and mechanically distinct terrain types: healing, damage, and blocking terrain.
- **FR-27 — Healing terrain:** A piece that ends movement on a healing tile shall restore a defined amount of HP without exceeding maximum HP. The tile shall use a green healing treatment and trigger visible healing feedback.
- **FR-28 — Damage terrain:** A piece that ends movement on a damage tile shall lose a defined amount of HP. The tile shall use a red hazardous treatment, trigger visible damage feedback, and remove or defeat the piece if the damage reduces HP to zero.
- **FR-29 — Blocking terrain:** Grey blocking terrain shall be impassable. It shall reject landing and, for non-jumping movement, block traversal. Blocking terrain shall have no occupant.
- **FR-30 — Terrain legibility:** Terrain shall be integrated into textured stone tiles through distinct authored overlays such as glowing runes, cracks, or vegetation. Color shall reinforce, but shall not be the sole distinguishing visual cue.

## Artificial Intelligence

- **FR-31 — Rule parity:** The enemy AI shall choose only legal actions and shall use the same movement, combat, terrain, ability, cooldown, and turn-consumption rules as the player.
- **FR-32 — Tactical choice:** The AI shall evaluate available moves, adjacent attacks, and abilities rather than select uniformly at random. Its evaluation shall favor capturing or damaging valuable targets, avoid unnecessary lethal terrain damage, seek healing terrain when injured, use an available ability when its tactical result exceeds ordinary actions, and reduce immediate threats to its king.
- **FR-33 — Difficulty growth:** Later-level AI shall be stronger through increased evaluation depth, improved weighting, stronger roster/setup, or a combination of these observable measures; it shall continue to protect its king and use abilities throughout the campaign.
- **FR-34 — AI presentation:** During the enemy turn, chosen moves, combat, abilities, terrain resolution, HP changes, and cooldown updates shall be shown using the same visual feedback standards as player actions before control returns to the player.

## Interface, Feedback, and Presentation

- **FR-35 — Battle HUD:** The battle screen shall place the selected-piece panel, turn indicator, level objective, and ability control in clear, non-overlapping regions that do not obscure required board interactions.
- **FR-36 — Action feedback:** Movement shall animate; attacks shall show impact; abilities shall show effect-specific animation or particles; shields shall remain visibly identifiable while active; teleportation shall show departure and arrival feedback; terrain activation shall animate; and defeated pieces shall visibly disappear through a removal effect rather than vanish without feedback.
- **FR-37 — Turn feedback:** Turn transitions shall use a visible animated cue, and input shall remain consistent with the active side while action animations resolve.
- **FR-38 — Art direction:** Boards, pieces, terrain, menus, HUD, buttons, effects, and result screens shall share a coherent medieval-fantasy art direction featuring stone textures, enchanted-warrior pieces, fantasy UI chrome, and glowing rune motifs. The shipped presentation shall not rely on default Godot controls, plain solid-color grids, or primitive shapes as final artwork.
- **FR-39 — Authored assets:** Piece types shall use distinct illustrated or pixel-art fantasy-warrior assets. Boards shall use textured stone tile assets; menus shall use authored backgrounds; and ability controls and cooldown indicators shall use themed frames and iconography.
- **FR-40 — Atmosphere:** Battle boards shall include restrained ambient motion such as drifting particles or pulsing rune glows. Ambient effects shall preserve board, piece, terrain, and highlight readability.

# Acceptance Criteria

- **AC-01 [BUILD]:** Running `godot --headless --path /workspace/game --quit-after 5` exits with status 0 and reports no fatal launch error.
- **AC-02 [M1, V2]:** In a battle, selecting each available player piece highlights only legal destinations for its movement family. A legal destination animates movement and consumes the turn; an illegal or out-of-board destination changes neither position nor turn. Sliding paths respect obstacles, and an L-shaped piece demonstrates its defined jump behavior.
- **AC-03 [M2, V1, V2, V3]:** For each represented ability role—charge/dash, shield, teleport, and area attack—the selected-piece HUD identifies the ability and cooldown, activation displays its valid range, confirmation produces a distinct visible effect and consumes the turn, the counter becomes nonzero, repeated activation is rejected, and usability returns only at zero.
- **AC-04 [M3, D2, V2, V3]:** Across playable levels, healing, damage, and blocking tiles have distinct authored appearances and placements. Landing on healing terrain raises HP up to its maximum; landing on damage terrain lowers HP; attempts to enter blocking terrain fail. Each triggered effect is visibly communicated.
- **AC-05 [M4, V1, V3]:** An adjacent attack reduces the target's displayed HP by the attacker's damage value. At least one configured combat interaction permits a damaged piece to remain alive. Reducing a non-king to zero removes it with an effect; reducing/capturing the enemy or player king immediately opens the correct victory or defeat screen.
- **AC-06 [M5]:** From a fresh campaign, a tester can traverse title screen → campaign map → unlocked level → battle → result. Retry restores the same level's initial state. Winning unlocks and permits entry to the next level; losing does not falsely complete it.
- **AC-07 [D1, A2]:** Inspection of game content and play confirms at least four functionally distinct piece types, each with different normal movement, ability, stats, tactical use, and a unique authored fantasy-warrior sprite and silhouette.
- **AC-08 [D2, D3]:** The campaign contains at least five selectable levels. Comparing early and late levels demonstrates changed terrain placement, introduction of new piece types, more complex terrain combinations, and increased opposition difficulty.
- **AC-09 [D4]:** At least one piece type is unavailable at campaign start, is awarded by completing a specified level, appears in a dedicated unlock reveal, and is included in the player's roster in a later level.
- **AC-10 [D5]:** In reproducible tactical states, an injured AI has a positive preference for reachable healing terrain, an AI with a beneficial available ability can choose it, an AI rejects needless lethal hazard exposure when a safer useful action exists, and an AI responds to an immediate threat against its king. AI actions remain legal and respect cooldowns.
- **AC-11 [V1]:** During battle, the objective and active side are continuously visible. Selecting a piece shows type, HP, ability, and cooldown in a themed, readable panel; these regions neither overlap one another nor prevent tile selection.
- **AC-12 [V2]:** A gameplay screenshot clearly distinguishes grid cells, all three terrain types, player versus enemy pieces, normal-move highlights, and ability-range highlights without relying on labels alone.
- **AC-13 [V3, A5]:** Observed play shows non-instant feedback for movement, combat, each ability family, healing, terrain damage, capture/removal, and turn changes, plus ambient rune or particle motion on the board.
- **AC-14 [A1, A3]:** Visual inspection confirms a coherent medieval-fantasy language across board, pieces, terrain, UI, and effects. Board cells use stone texture artwork and terrain uses authored rune/crack/vegetation overlays rather than a plain colored grid.
- **AC-15 [A4]:** Title, campaign, battle HUD, ability controls, cooldown display, unlock reveal, and result screen use authored backgrounds, fantasy chrome, icons, and styled states; no user-facing screen presents unstyled default Godot widgets as final UI.
