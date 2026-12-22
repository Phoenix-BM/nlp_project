# Overview

Spell Tactics is a complete, polished, grid-based wizard-duel tactics micro-game for Godot 4. Two wizards begin on opposite sides of a destructible arena and alternate turns, using movement, mana, spell cards, and terrain interactions to reduce the opposing wizard to zero HP. The implementation must be playable end to end rather than presented as a scripted showcase or targeting mockup.

The game must use a cohesive arcane and dramatic presentation across menus, cards, HUD, arena, wizards, terrain, effects, and results. Glowing runes, magical energy, material-specific terrain, impacts, and tile destruction should make game state and consequences readable without relying on debug text or plain geometric placeholders.

## Game Purpose

The player must make tactical decisions about deck composition, positioning, mana expenditure, spell shape, line of sight, and changing terrain. Wizard position must materially change the legal or effective origin, direction, range, line of sight, or coverage of spells. Terrain damage and transformation must reshape later movement and targeting decisions so that the initially balanced duel can become an asymmetric spatial puzzle.

The complete player journey is: title screen, deck selection from unlocked cards, arena duel, victory or defeat when a wizard reaches zero HP, styled result screen, and either rematch or return to the title/menu flow. Winning a duel must unlock at least one usable spell card for later deck building.

# Functional Requirements

## Application and Game Flow

- The project must run in Godot 4 from `/workspace/game/` and launch without fatal errors.
- The title screen must provide a clear action that proceeds to deck selection.
- Deck selection must display a collection larger than the number of cards placed in the active deck. It must distinguish unlocked cards from locked cards, allow the player to choose an active deck from unlocked cards, and use that chosen deck as the source of the player's cards in the next duel.
- Starting a duel must select or present an arena layout, initialize the two wizards on opposite sides with full HP and full starting mana, populate the arena terrain, and create the player's initial usable hand.
- The game must contain at least two arena layouts. Their terrain placement must produce materially different routes, lines of sight, targets, or opportunities for spell/terrain interactions; a cosmetic reskin of the same tactical layout does not qualify.
- The duel must end immediately after resolution of an action that reduces either wizard to zero HP. No further normal turn may begin.
- The result screen must identify the winner and show, at minimum, damage dealt and spells cast for the completed duel. It must offer both Rematch and Return to Menu actions.
- Rematch must initialize a fresh duel with restored combat state. Return to Menu must leave the duel and restore the title/deck-selection flow.
- A player victory must unlock a previously locked spell card. The unlocked card must appear as unlocked in later deck selection and must be selectable into a deck that affects subsequent duels.

## Turn Structure and Resources

- Turns must alternate between the player wizard and the AI wizard, with the current side clearly indicated.
- At the beginning of each wizard's turn, that wizard must draw a spell card and gain mana, subject to the implementation's declared hand and mana limits. The HUD must visibly update when these changes occur.
- During its turn, a wizard may move a cumulative maximum of two legal grid tiles and may cast no more than one spell. The implementation may allow move then cast, casting without moving, moving fewer than two tiles, or ending the turn without casting.
- A legal move must remain within the arena, follow the arena's traversability rules, and not end on a blocking tile, pit, or the other wizard. Legal destinations must be visibly previewed before the player commits movement.
- Each spell must have a visible mana cost. A successful cast must deduct exactly that cost from the caster's visible mana.
- A cast is legal only when the selected card is in the caster's hand, the caster has enough mana, the target and direction satisfy that spell's range and shape, and terrain/line-of-sight constraints are satisfied. A legal cast consumes or otherwise removes the played card from the hand according to one consistent card lifecycle.
- Attempts to cast without enough mana or at an illegal target must not spend mana, consume the card, or resolve spell effects. They must produce immediate visible invalid-action feedback.
- After a cast or an explicit End Turn action, control must pass to the opposing wizard and the turn display must update.

## Spell Cards and Targeting

- The playable collection must contain at least five spells. They must differ in element, mana cost, targeting pattern, mechanical effect, and tactical role; differences limited to name, color, or damage value do not qualify.
- The spell set must include the following source-described behaviors:
  - **Fireball:** projects a 3-by-1 line from the caster in a chosen legal direction, damages an opposing wizard in affected cells, and burns forest terrain in its affected cells.
  - **Ice Wall:** creates persistent blocking terrain in its displayed target pattern. When its effect includes water, the affected water must freeze into a mechanically distinct traversable or blocking state as defined and communicated by the game.
  - **Lightning Bolt:** travels from the caster/initial target and can chain through eligible metal tiles, visibly identifying the chain path and applying its defined effects to reached targets.
- At least two spells must mechanically transform or destroy terrain. Qualifying examples include forest becoming burned/destroyed terrain, water becoming frozen terrain, or a spell removing a blocking tile. A label or color-only state change with unchanged gameplay does not qualify.
- Before confirming a cast, the arena must show the selected spell's exact affected cells and distinguish legal from illegal targeting. The set of affected cells must be computed from the casting wizard's current position.
- Collectively, playable spells must include line, cone, and area targeting patterns. Pattern geometry, range, damage, terrain interactions, mana cost, and any blocking/line-of-sight rule must be stated on the card or exposed through concise in-game details.
- Spell resolution must apply effects only to cells in the confirmed pattern, including wizard damage and terrain effects. The display and simulation must agree about which cells are affected.
- Persistent constructs and transformed terrain, including ice walls and frozen water, must remain in effect for their defined duration. If temporary, the remaining duration and expiration must be deterministic and visible.

## Terrain and Arena Rules

- Every arena must be a readable grid containing stone, forest, water, metal, and empty pits. At least four of these terrain types must be mechanically distinct as well as visually distinct.
- Terrain rules must be consistent and discoverable through visuals and/or concise UI details. At minimum:
  - Forest must support the fire interaction and, before and after burning, must differ in a later movement, blocking, cover, or targeting property.
  - Water must support freezing and frozen water must change later traversal, blocking, or targeting compared with normal water.
  - Metal must enable or extend lightning chaining in a way unavailable on non-metal tiles.
  - Empty pits must be non-traversable and must visibly read as absent/destroyed floor.
  - Stone must provide a stable baseline floor or obstacle behavior distinct from at least one other terrain category.
- Destroyed and transformed terrain must update both its authored visual state and its collision/pathfinding/targeting data during the same resolution. Subsequent turns must use the new state.
- Terrain changes must be capable of opening or closing routes, lines of sight, spell coverage, cover, or chain paths. They may not be cosmetic-only.
- Wizards, terrain, legal movement cells, selected targeting shapes, transformed cells, and destroyed cells must remain visually distinguishable at normal play scale.

## Combat and AI

- A spell that includes the opposing wizard in its resolved affected cells must apply its defined damage and update that wizard's visible HP. HP must not fall below zero for display or win checking.
- The AI must use the same turn economy as the player: it draws cards, gains and spends mana, moves no more than two legal tiles, casts no more than one affordable legal spell, and obeys spell range, shape, terrain, and line-of-sight rules.
- On its turn, the AI must evaluate actual board state rather than follow a fixed script or choose actions purely at random. Its decisions must consider at least reachable positions, danger from the player, potential wizard damage, and a terrain interaction or terrain-dependent spell opportunity.
- The AI must visibly move and cast so the player can follow its decision and the resulting mana, HP, and terrain changes.
- AI actions must be robust when no useful move, target, affordable spell, or path exists: the AI must select another legal action or end its turn without stalling the game.

## HUD, Controls, and Feedback

- During a duel, a themed HUD must simultaneously show both wizards' HP bars, the active wizard's visible mana, whose turn it is, the player's spell hand, every displayed card's mana cost, and an unmistakable selected-card state. Elements must not overlap the arena controls or one another at the supported window size.
- Cards must use themed frames, spell/element artwork or icons, cost indicators, and readable rules summaries. Menus, deck selection, HUD, and results must use consistent arcane UI chrome, typography, icons, and framing rather than default Godot controls or plain text on rectangles.
- Wizards must be represented with authored sprites or illustrated/pixel-art forms that distinguish player and opponent. Letters, rectangles, or basic shapes alone are not acceptable representations.
- Terrain and its intact, transformed, damaged, and destroyed states must use authored textures with material detail. Uniform color-only grid squares are not acceptable.
- Player input must support selecting a wizard movement destination, selecting a hand card, previewing a target shape, confirming a legal cast, cancelling a pending selection, and ending the turn. Click/tap targets must correspond to the visible cells and UI controls.
- Movement must animate between cells. Casting must use spell-specific anticipation/projectile or propagation effects and an impact effect. HP and mana changes must animate or visibly transition, while damage must create a reaction on the affected wizard.
- Terrain transformation/destruction must use a material-appropriate animation such as burning, freezing, cracking, shattering, or particles, and must settle into a readable persistent state.
- Turn transitions must have a deliberate banner, animation, or equivalent visual treatment. Ambient magical motion or effects must keep the arena visually alive without obscuring grid state.
- Invalid movement and casts must receive immediate visual feedback at the attempted cell/card and must leave state unchanged. Victory and defeat must receive distinct visual feedback before or as the result screen appears.

## State Integrity and Boundary Conditions

- Input must be ignored or constrained while movement, casting, damage, terrain resolution, AI actions, or the transition to results is in progress, preventing duplicate casts, extra movement, or overlapping turns.
- Target previews and legal-move highlights must refresh after every movement or terrain change and must clear when a selection is cancelled, a spell resolves, or the turn changes.
- A wizard may not move or target beyond grid bounds. Spell propagation must stop, skip, or otherwise handle pits and blockers according to the spell's displayed rules without indexing nonexistent cells.
- A spell affecting multiple entities or terrain cells must resolve each affected cell at most once unless its rules explicitly communicate repeated hits. Victory checking must occur after the complete atomic spell resolution so simultaneous effects have deterministic results.
- Starting a new duel, rematching, or returning to the menu must clear transient previews, animations, previous statistics, AI state, and modified terrain so state cannot leak between matches.

# Acceptance Criteria

- **BUILD — Launch:** Running `godot --headless --path /workspace/game --quit-after 5` exits successfully with no fatal error.
- **M1 — Playable casting:** In a live player turn, the player can move the wizard, select a card, preview and confirm a legal line/cone/area target, spend the visible mana cost, and observe the spell resolve. An illegal cast preserves mana and the card.
- **M2 — Mechanical terrain spells:** In one or more duels, at least two spells cause terrain changes that alter subsequent legal movement, blocking, line of sight, targeting, or chaining; fire/forest and ice/water are directly demonstrable.
- **M3 — Spatial parity:** Casting the same directional or ranged spell from two different wizard positions produces different origin/coverage or legality, and the AI visibly repositions and casts under the same constraints.
- **M4 — Persistent arena change:** After terrain is destroyed or transformed, a later turn's movement or spell preview visibly uses the new tactical state rather than the original state.
- **M5 — Complete loop:** A player can traverse title, deck selection, alternating-turn duel, both possible HP defeat outcomes, result statistics, rematch, and return-to-menu navigation without a dead end.
- **D1 — Spell depth:** The usable collection exposes at least five spells with demonstrably different element, cost, pattern, effect, and tactical use, including line, cone, and area patterns.
- **D2 — Terrain depth:** Stone, forest, water, metal, and pits are visibly identifiable, and at least four terrain categories produce different gameplay behavior.
- **D3 — Tactical AI:** Across observable turns, the AI draws, spends mana, makes legal moves and casts, attacks advantageous targets, avoids danger when useful, and exploits or responds to terrain rather than executing a fixed/random-only sequence.
- **D4 — Deck progression:** The player selects a subset from a larger unlocked collection; the chosen cards appear in the duel; winning unlocks a formerly locked card; and that card can be selected and cast in a later duel.
- **D5 — Arena variety:** At least two playable layouts have different terrain arrangements that change reachable paths, valid targeting, or useful spell choices.
- **V1 — Complete HUD:** During play, both HP bars, mana, current turn, hand, card costs, and selected-card state are all readable simultaneously without overlap and are presented as themed UI rather than debug counters.
- **V2 — Board readability:** A player can distinguish all terrain, both wizards, legal movement, the complete target shape, and transformed/destroyed states through visual treatment rather than cell labels alone.
- **V3 — Action feedback:** Movement, casting, mana spending/gain, HP loss, terrain changes, rejected actions, victory, and defeat each produce visible, state-consistent feedback.
- **A1 — Cohesive direction:** Title, deck builder, arena, cards, effects, HUD, and results share a deliberate arcane-duel palette, motifs, and rendering style.
- **A2 — Authored combatants/effects:** Wizards and spells use authored sprite/illustration/pixel artwork, animation, and particles or comparable effects; basic shapes, letters, and placeholder icons do not constitute final art.
- **A3 — Authored terrain:** Terrain materials and their damage/transformation states have textured visual detail and are not uniform color-only tiles.
- **A4 — Themed interface:** Cards and all screens use consistent custom frames, icons, fonts, and controls, with no exposed default-control or rectangle-and-text presentation.
- **A5 — Motion and polish:** Movement, spell wind-up/travel/impact, terrain change, damage reaction, turn transition, and ambient magic each have deliberate animation or effects, and no core action is represented solely by a single-frame swap.
