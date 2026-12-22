# Overview

Cardgame Gwent War shall be a complete, playable Godot 4 micro-game built at `/workspace/game/`. It shall combine row-based card combat, resource conservation across a best-of-three match, faction-specific deck construction, and a campaign of increasingly difficult AI opponents. The game shall provide a connected flow from the title screen through deck or faction selection, battle, match results, and either campaign progression or return to the title screen.

The presentation shall use a coherent medieval-fantasy war-table style. Cards, boards, banners, panels, effects, and controls shall use authored illustrated or pixel-art assets, textured surfaces, parchment tones, rich faction colors, and themed typography/widgets rather than default Godot styling, plain solid-color screens, or placeholder geometric shapes.

## Game Purpose

The player's objective is to win two rounds before the opponent. During each round, the player and an AI opponent alternate between playing one card and passing. Unit strength is accumulated across melee, ranged, and siege rows. Because played cards are expended and later rounds remain, the player must decide whether to commit more cards, pass with a lead, or concede a round to preserve resources. Faction selection, deck composition, special abilities, and opponent strategy shall make this decision materially different between matches.

# Functional Requirements

## 1. Application and Navigation

- The project shall launch successfully in Godot 4 and shall open on the Title Screen rather than directly entering battle.
- The Title Screen shall display the game name in iron-forged or otherwise medieval-themed lettering, an illustrated medieval war-table or battlefield background, faction banners at the sides, and interactive **Campaign**, **Quick Match**, and **Deck Builder** buttons.
- **Campaign** shall open the campaign world map/progression screen. **Quick Match** shall start a flow in which the player selects a faction and deck before battle. **Deck Builder** shall open the deck-building screen.
- Every secondary screen shall provide a working route forward or back. The complete playable route shall be Title Screen -> faction/deck selection -> battle -> match result -> campaign progression or Title Screen, without requiring an application restart.
- Screen changes shall use multi-frame fades or slides; no required navigation transition shall be a hard cut.

## 2. Factions and Card Content

- The game shall provide at least three playable factions: **Northern Realms**, **Monsters**, and **Elves**.
- Each faction shall have its own card pool, strategic emphasis, and faction ability. These differences shall affect gameplay and not be labels or cosmetic-only variants.
- Each faction shall have a distinct illustrated banner, palette, and card-border design. Visual distinction shall include authored asset differences rather than color swaps alone.
- Each faction shall contain at least 15 unique faction cards, for a minimum of 45 unique faction cards across the three factions. Faction pools shall not be shared duplicates.
- The game may additionally provide neutral cards usable alongside faction cards.
- Every card shall visibly show a unique name, illustrated character or subject art, numeric strength, permitted row (melee, ranged, or siege), faction/neutral identity, and special-ability information when applicable.
- Within each faction's pool, cards shall vary in strength, row assignment, and abilities so that faction and deck choices affect strategy.
- The player shall select a faction before starting a Quick Match and shall use a valid deck belonging to that faction.

## 3. Deck Builder

- The Deck Builder shall show the selected faction, all currently available cards for that faction, available neutral cards, and the cards currently included in the deck.
- The player shall be able to add and remove individual cards and choose the contents of the deck; the deck shall not be automatically fixed.
- The available-card view shall support filtering and sorting. Filters shall allow the player to narrow cards by at least row and ability or faction/neutral identity; sorting shall support at least strength and name.
- The screen shall continuously display the current deck-card count and the required count of 25.
- A deck shall be valid only when it contains exactly 25 cards drawn from the chosen faction plus eligible neutral cards. The game shall prevent saving or using a deck with fewer or more than 25 cards and shall explain the invalid count visibly.
- Card entries in both the collection and selected-deck views shall retain readable art, name, strength, row, and ability information.
- Newly earned campaign cards shall become visible and selectable in the player's collection and, when eligible for the selected faction, usable in later deck construction.

## 4. Battle Screen and Information

- The battle board shall contain six horizontal combat rows: the opponent's melee, ranged, and siege rows in the upper half, mirrored by the player's melee, ranged, and siege rows in the lower half.
- Each row shall have a persistent readable row label, an illustrated/textured row surface, placed cards, and a current row-strength total.
- The screen shall show the player's overall strength, the opponent's overall strength, the player's hand, the opponent's remaining hand size without revealing hidden card faces, both players' pass state, a round tracker showing wins for each side, the current round, and an interactive **Pass** button.
- All battle elements shall be readable and non-overlapping at 1280x720. Card strength, row totals, overall totals, turn ownership, and pass state shall be visually distinguishable without relying on debug output.
- Row and overall totals shall update immediately after every card play, removal, resurrection, weather change, horn effect, and round reset. Changes to displayed totals shall be animated over multiple frames.

## 5. Turns, Card Placement, and Scoring

- At the start of a match, both sides shall receive playable hands from their selected decks. Cards spent in one round shall not automatically return to the hand in later rounds; therefore, earlier commitments reduce later-round resources unless a defined card ability changes that state.
- The player and AI shall alternate turns. On a normal active turn, the acting side shall perform exactly one action: play one card or pass.
- The player shall be able to select a card by clicking it and place it by clicking its legal row, or drag the card from hand to its legal row. Illegal rows shall reject the placement without consuming the card or ending the turn and shall provide visible feedback.
- A normal unit card shall enter its designated row on its owner's side. Its effective strength shall be included in that row total and in the owner's overall total.
- After a legal play and its ability resolution, the turn shall transfer to the other side unless that side has already passed. If one side has passed, the unpassed side may continue taking successive play-or-pass turns while the passed side takes no further actions that round.
- Card placement shall animate from the hand to its destination over multiple frames and shall visibly settle into the row before or during ability resolution.
- When both sides have passed, the round shall end. The side with the greater overall strength shall win that round; equal totals shall produce a tied round and shall be represented explicitly in the round tracker. A match shall end as soon as one side has accumulated two round wins. The implementation shall handle a tie without deadlocking the best-of-three flow.
- Round-end processing shall present an animated announcement identifying win, loss, or tie, update the tracker, move expended played cards to their owners' discard piles, clear round-scoped effects and board rows, and then begin the next round if the match is not over.
- The match result screen shall identify the winner and provide working actions to continue campaign progression when applicable or return to the Title Screen.

## 6. Passing and AI Decisions

- **Pass** shall be available on any player turn before the player has passed. Activating it shall visibly mark the player as passed and permanently lock the player's current board strength and actions for the remainder of that round.
- Passing shall use an animation or visual effect over multiple frames, and the battle UI shall continue showing the passed side's locked total.
- The AI shall decide on each eligible turn whether to play one card or pass. Its decision shall consider at least current score difference, cards remaining, the opponent's pass state, and the value of preserving cards for later rounds.
- If the player has passed, the AI shall be able either to pass/concede the round or expend further cards to overtake the locked player total. It shall not be forced to play every remaining card.
- AI turns shall visibly show the selected card moving to its destination and its ability resolving; AI state changes shall not occur only as invisible calculations.

## 7. Special Abilities

The game shall implement all five ability types below. Ability resolution shall change game state as specified and shall have a distinct, readable, multi-frame visual effect so the player can identify both the ability and its result.

- **Spy:** The Spy card shall be placed visibly on the opponent's appropriate row, contribute its strength to that opponent, and draw two cards from the Spy user's deck into the user's hand. Its animation shall cross to the opposing side and separately show the two drawn cards entering the hand.
- **Medic:** The Medic shall allow its owner to select an eligible unit from that owner's discard pile and return that card to play in its designated row. If no eligible card exists, the Medic remains playable but performs no resurrection. The chosen card shall visibly rise or travel from the discard pile to the row.
- **Weather:** A Weather card/effect shall target a combat-row type and reduce the effective strength of every affected card in that row type to 1 while the effect is active. The affected row or rows shall gain a persistent weather overlay and updated totals; the overlay shall animate into view.
- **Commander's Horn:** The Horn shall target one row on its user's side and double that row's effective total while active. The affected row shall show a persistent horn marker or aura, and the doubling and total change shall animate visibly.
- **Decoy:** Decoy shall target an eligible card already played on the user's side, return that card to the user's hand, and occupy or otherwise resolve at the vacated board position according to its card definition. The exchanged card shall visibly travel back to the hand and the Decoy shall have an effect visually distinct from Spy, Medic, Weather, and Horn.
- When multiple modifiers apply, each card's effective strength shall first be set to 1 by applicable Weather and then row doubling shall be applied by Commander's Horn. The displayed row total shall equal the sum of effective card strengths after these effects.
- Targeted abilities shall allow only legal targets. If a target is required and none exists, the UI shall either prevent selecting that card or resolve the explicitly stated no-target behavior without corrupting turn or card state.

## 8. Campaign

- Campaign mode shall present an illustrated world map or progression screen containing at least five identifiable AI opponents.
- Opponents shall unlock in a defined progression. The map shall clearly distinguish completed, currently available, and locked encounters and show the player's progress.
- The five or more opponents shall increase in difficulty and use distinct deck strategies, such as different factions, row preferences, ability usage, aggressiveness, passing thresholds, or resource-conservation behavior. Difficulty shall change actual AI or deck behavior rather than only an on-screen label.
- Selecting an unlocked opponent shall enter the faction/deck-selection flow and then start a match against that opponent.
- Winning a campaign match shall mark the encounter complete, unlock the next encounter when one exists, and award at least one named new card to the player's collection. A reward presentation shall show the earned card art and details before returning to the updated map.
- Losing shall not grant the win reward or completion state and shall allow the player to retry or return to the campaign map.
- Campaign progress and earned collection cards shall remain available throughout the current application session when navigating between the map, Deck Builder, matches, and Title Screen.

## 9. Visual Feedback and Presentation

- All visible cards, faction banners, board surfaces, weather overlays, and major UI panels shall use authored illustrated, pixel-art, or textured assets in one consistent medieval-fantasy visual language.
- Cards shall use faction-specific authored border designs; the board shall be textured and carry row labels; banners shall be illustrated; buttons and panels shall use styled medieval widgets and readable themed fonts.
- Card art shall remain distinguishable between unique cards. Text and values shall maintain sufficient contrast against art and textures at 1280x720.
- Card hover/selection, legal and illegal placement targets, active turn, pass state, ability targeting, campaign locks, and button activation shall each provide visible state feedback.
- Card placement, each of the five abilities, weather appearance, score changes, pass actions, round announcements, and screen transitions shall use smooth multi-frame tweens or sprite animations. None of these required events shall change entirely in a single frame.

# Acceptance Criteria

- **BUILD:** Running `godot --headless --path /workspace/game --quit-after 5` exits with code 0 and produces no fatal error.
- **M1 — Row combat:** In a playable match, turns alternate; clicking/dragging a card into its permitted melee, ranged, or siege row removes exactly that card from hand, visibly places it, adds its strength to the row and overall totals, and transfers the turn. Illegal placement does not consume the card. At mutual pass, the higher total determines the round winner.
- **M2 — Passing and match structure:** The player can pass on any player turn. A passed player takes no further round actions and retains the displayed locked score. The round ends only after both sides pass, the tracker records the outcome, and the first side to two round wins wins the match. The game handles tied totals without becoming stuck.
- **M3 — Abilities:** A test match or available card set demonstrates Spy, Medic, Weather, Commander's Horn, and Decoy with their specified state changes. Each has a visually distinct effect; Spy crosses sides and draws two, Medic animates a discard resurrection, Weather changes row appearance and sets affected cards to strength 1, Horn visibly doubles a row, and Decoy visibly returns a played card to hand.
- **D1 — Factions:** Before Quick Match, the player can choose Northern Realms, Monsters, or Elves. Inspection and play show different faction card pools, gameplay strategies/faction abilities, illustrated banners, and authored card-border styles.
- **D2 — Card depth:** Content data and the card-selection UI expose at least 15 unique illustrated cards for each of the three factions and at least 45 faction cards total. Every displayed card has a readable name, art, strength, row, and ability information where applicable, with meaningful value/row/ability variation.
- **D3 — Deck construction:** The Deck Builder permits manual add/remove choices, filtering, and sorting across faction and neutral cards. It displays the live count and prevents saving or entering a match until the selected deck contains exactly 25 eligible cards.
- **D4 — Campaign:** The world map displays at least five progressive opponents with distinguishable strategies and increasing actual difficulty. Winning marks progress, unlocks the appropriate next encounter, presents a named card reward, and makes that card available in the collection.
- **V1 — Battle readability:** At 1280x720, all six labeled rows, placed cards, six row totals, both overall totals, player hand, opponent hand count, current turn/pass state, round tracker, current round, and Pass button are simultaneously readable and do not overlap. Totals visibly update after every scoring change.
- **V2 — Ability communication:** Without consulting logs, a player can identify Weather from its persistent row overlay, Spy from movement to the enemy side, Medic from discard-to-row movement, Horn from its row marker/aura and doubled score, and Decoy from the card returning to hand.
- **V3 — Connected loop:** Starting from a fresh launch, the player can navigate Title Screen -> faction/deck selection -> Match -> Match Result -> campaign progression or Title Screen and can reach Campaign, Quick Match, and Deck Builder without restarting.
- **A1 — Title presentation:** Launch shows the themed game name, illustrated non-default background, faction banners, and functional Campaign, Quick Match, and Deck Builder controls; it does not show a plain gray or solid-color default screen.
- **A2 — Coherent art:** Cards, board, banners, panels, controls, and effects consistently use the medieval-fantasy palette and authored visual language, with no obvious placeholder or incompatible visual style.
- **A3 — Authored game surfaces:** Cards have illustrated art, readable stats, and faction-specific authored borders; the board is textured and labeled; banners are illustrated; and UI panels/buttons are custom styled rather than default Godot widgets.
- **A4 — Animation polish:** Observing normal play confirms multi-frame animation for card placement, all ability activations, weather overlay entry, score changes, pass feedback, round-end announcements, and screen fades/slides; none of these required moments is an instantaneous snap or hard cut.
