# Overview

Kingdom Cards is a complete, playable card-driven kingdom-management strategy micro-game built in Godot 4. A campaign takes place on an illustrated medieval map divided among the player and rival lords. On each turn, the player draws cards and chooses how to spend a limited number of plays among economic development, recruitment, warfare, and diplomacy. The campaign combines territory control, accumulating resources, permanent deck improvement, simultaneous rival activity, and clear victory or defeat conditions.

The game must provide the complete flow from title screen through campaign play to a styled result screen and replay. Its visual language must consistently resemble parchment-and-ink medieval cartography and royal decrees, with authored illustrations, themed interface assets, visible effects, and atmospheric motion rather than default Godot controls or plain geometric placeholders.

## Game Purpose

The player's goal is to take control of every territory on the campaign map before rival kingdoms take the player's final territory. Success requires balancing long-term economic development against immediate military defense and expansion. The deck begins deliberately bloated with weak cards; the player improves future hands by permanently trashing unwanted cards and earning stronger cards through construction and battle victories. Diplomacy provides temporary and potentially breakable alternatives to direct conflict.

# Functional Requirements

## 1. Application and Campaign Flow

- The game must launch into a themed title screen containing the game title and a control that starts a new campaign.
- Starting a campaign must initialize the map, factions, territory ownership, resources, structures, starting deck, first five-card hand, turn number, and rival state.
- A new campaign must begin with the player controlling a single castle territory. At least two distinct AI rival kingdoms must control visible territory elsewhere on the same map.
- The campaign must progress through repeated player turns consisting of draw/retain, up to three card plays, optional trash choices among unplayed cards, and an explicit end-turn action. Rival actions and production must then resolve, the map and HUD must update, and the next player turn must begin.
- The game must check the outcome after territory-changing actions and rival resolution. The player wins only when the player controls every map territory. The player loses when the player controls no territory.
- Victory or defeat must open a styled result screen that identifies the outcome, presents the campaign's territory-control history, and offers both a new campaign and a return to the title screen.
- Victory and defeat must both be reachable through normal play, and every control required to traverse title, campaign, result, replay, and title-return states must function. [M5]

## 2. Turn, Hand, and Deck Rules

- At the beginning of each turn, the player must have a five-card hand. Cards explicitly kept at the end of the prior turn occupy hand slots; the game draws enough cards from the deck to restore the hand to five.
- Cards must be drawn from the player's persistent campaign deck. When the available draw pile is exhausted, previously played cards that remain part of the deck must become available for later draws; permanently trashed cards must never return.
- The player may play no more than three cards in one turn. The interface must continuously show the number of plays used or remaining and must prevent a fourth play.
- A card is played by clicking it. If its cost can be paid and any required target is valid, the game must spend the cost, resolve the stated effect, give visible feedback, and remove the card from the current hand. Cards requiring a target must enter a clear target-selection state after being selected.
- If a card cannot legally resolve because of insufficient resources, an invalid target, a truce restriction, or another stated rule, the game must not consume the card, resource cost, or card play and must explain the reason visibly.
- At the end of the play phase, the player must be able to select any unplayed hand cards to trash. Confirmation permanently removes those cards from the campaign deck and visibly reduces the displayed deck size. Unplayed cards not trashed must be kept for the next turn.
- The current total deck size must remain visible during play and must reflect both permanent acquisitions and trashing. [M1, M4, V1, V3]

## 3. Cards and Resources

- The game must include four card categories: Build, Recruit, Attack, and Diplomacy. Each category must contain at least two distinct card designs with different costs and different mechanical effects.
- Every card in hand must visibly and legibly show its name, category, resource cost, effect, and distinct themed illustration/iconography. Category-specific frames, seals, colors, or ornamentation must distinguish the four categories while remaining part of one royal-decree art style.
- The player must have three accumulating resources: gold, food, and troops. Current totals must be visible at all times during campaign play. Card effects must be able to spend these resources, and payment must never reduce a resource below zero.
- Build cards must place a visible structure on a valid player-owned territory. The required structure types are farms, markets, and barracks: farms generate food, markets generate gold, and barracks generate troops.
- Each built structure must contribute its defined production on subsequent turn resolution. Production must accumulate in the player's resource totals and be visibly communicated. A structure may be placed only where the selected card and territory permit; invalid placement must be rejected without cost.
- Recruit cards must convert their stated resources into troops or otherwise add the stated troop amount to the player. Recruit variants must differ in both cost and troop effect.
- The starting deck must contain relatively weak cards and enough low-value or inefficient cards for trashing to be a meaningful improvement rather than a cosmetic action.
- Building specified structures and winning battles must award new cards. Each award must permanently add the awarded card to the campaign deck, visibly announce the acquisition, and update deck size. Awarded cards must be mechanically stronger than starting cards through greater effects, improved efficiency, or additional capabilities. [M2, D1, D4, V2]

## 4. Map and Territory State

- The campaign map must contain at least four territories connected in strategic positions that affect which territories can be attacked or expanded into. Each territory must have a distinct name and resource yield or strategic property; territories must not be interchangeable copies.
- The map must clearly display every territory's current owner using consistent faction colors and ownership emblems. It must also show rival positions, territory borders, structures, castles, and other relevant holdings without relying on color alone.
- Territory art must use authored illustrated terrain and medieval-cartography details. Castles, farms, markets, barracks, roads/borders, and terrain landmarks must be recognizable illustrated assets rather than flat colored regions or an undecorated grid.
- Ownership must be mutable. A successful attack transfers the targeted territory to the attacker, immediately changes its ownership indicators, and preserves or updates structures according to a single consistently applied game rule communicated by the interface.
- The game must record territory ownership over time, at minimum after each completed turn, so the result screen can show the campaign's territory history. [D2, V2, A3]

## 5. Combat and Attacks

- Attack cards must require a player-controlled source or other clearly indicated attacking position and a rival-owned target that is legally reachable under the map's adjacency rules.
- Playing an Attack card must spend the card's stated troop commitment and compare attacking strength against the target territory's visible defense, including any applicable card modifier.
- Combat must resolve to one of two observable outcomes: a successful assault transfers the territory to the player, while a failed assault leaves ownership unchanged and removes the committed or stated number of player troops. No outcome may leave both troop and territory state unchanged.
- The combat result must visibly report attacker strength, defender strength, troop losses, and whether the territory was captured. Territory capture must update the map's ownership art immediately after the resolution sequence.
- Winning a battle must be capable of granting a stronger permanent card as part of deck progression. [M3, D4, V3]

## 6. Diplomacy

- Diplomacy cards must target a specific rival and create a mechanical result rather than informational flavor only.
- The diplomacy set must support the following effects across its cards: a truce that prevents the participating factions from attacking one another for a displayed number of turns; a trade deal that exchanges explicitly stated resources with the target rival; and a betrayal that ends an existing agreement early and grants its stated advantage at its stated cost or diplomatic consequence.
- Active agreements, affected rival, and remaining duration must be visible in the campaign interface. The game must enforce truces for both the player and AI and decrement their durations consistently during turn resolution.
- A betrayal may be used only when its required agreement exists. Resolving it must visibly remove that agreement and apply the card's defined advantage. [D5]

## 7. Rival Kingdoms

- At least two AI rival kingdoms must be active throughout a campaign unless eliminated. Each must have a distinct faction identity, visible faction art/color/emblem, owned territories, resources or equivalent capacity, and a deck or card-driven action repertoire.
- Rivals must take turns as part of the same end-turn resolution window, creating the experience of simultaneous activity before control returns to the player.
- Rival turns must visibly show card-driven decisions that can produce resources, build structures, recruit troops, expand into available territory, attack hostile territory, and respect active diplomacy restrictions. Across normal campaign play, rivals must be capable of both growth and aggression rather than remaining static.
- Rival attacks must use the same comprehensible strength-versus-defense basis as player combat and must be able to capture territories from the player or another rival. Their territory, structures, and strength must visibly change over time.
- When multiple rival actions affect the same state, the game must resolve them in a stable, documented order and present each result before proceeding. [D3, M3]

## 8. HUD, Controls, and Feedback

- The campaign HUD must divide the screen into clear, non-overlapping regions for the illustrated map, the current hand, gold/food/troop totals with icons, total deck size, turn number, remaining card plays, active diplomatic agreements, action feedback, and the end-turn/trash controls.
- Cards must remain readable at the target game resolution. Hovering or selecting a card must highlight it and expose its full effect text without obscuring required targets or critical resource information.
- Every committed action must have visible cause-and-effect feedback: card play motion, resource total changes, structure placement, recruitment/troop changes, trash removal, card acquisition, combat resolution, and territory ownership changes.
- The game must use brief animation or tweened transitions for card plays, structure construction, combat, territory capture, trashing, and turn changes. These sequences must not prevent the player from understanding the resulting state.
- The map must include ambient life, including animated flags and chimney smoke, while preserving card and ownership readability.
- Menus and panels must use parchment backgrounds and medieval chrome; resource displays must use themed icons; turn controls and declarations of war must use wax-seal styling. No player-facing screen may appear as plain default Godot grey or depend on unstyled default widgets. [V1, V2, V3, A1, A4, A5]

## 9. Art and Presentation

- Cards, the map, territories, menus, HUD panels, icons, structures, effects, and result screen must share a coherent parchment-and-ink medieval palette, line treatment, materials, and typography.
- Cards must be rendered as illustrated royal decrees with authored frames, category treatments, icons, readable typography, and distinct artwork for different card designs. Text-only cards, plain rectangles, and recolored copies without distinct authored imagery are insufficient.
- The title and result screens must be visually finished parts of the same art direction, not debug overlays or bare navigation controls.
- Visual information must remain distinguishable when faction colors overlap terrain; borders, emblems, labels, and/or patterns must supplement color coding. [A1, A2, A3, A4]

## 10. Runtime and Robustness

- The project must run in Godot 4 from `/workspace/game/` and must launch headlessly without fatal errors using `godot --headless --path /workspace/game --quit-after 5`.
- All primary campaign actions must be achievable with visible on-screen pointer controls. The game must prevent duplicate action resolution while an animation, target selection, or rival resolution is still pending.
- Restarting from the result screen must create a clean campaign state with no resources, cards, agreements, structures, ownership, history, or turn counters leaking from the previous campaign.

# Acceptance Criteria

1. **[BUILD]** Running `godot --headless --path /workspace/game --quit-after 5` exits successfully without a fatal error.
2. **[M1]** Starting a campaign produces a five-card hand; clicking a legal card pays its cost, performs its Build, Recruit, Attack, or Diplomacy effect, and removes it from the hand; ending the turn refills retained cards to five from the persistent deck.
3. **[M2]** The player can place an illustrated farm, market, and barracks on the map, and later turn resolution visibly increases food, gold, and troops respectively; accumulated resources can be spent by cards.
4. **[M3]** A legal Attack card spends troops and visibly resolves against defense; success changes territory ownership and failure causes troop loss without capture.
5. **[M4]** Before ending a turn, the player can choose one or more unplayed cards to trash; confirmed cards disappear permanently from future draws and the visible deck size decreases accordingly.
6. **[M5]** The complete title-to-campaign-to-result loop works. Capturing all territories produces victory, losing the final player territory produces defeat, and the result screen can start a clean new game or return to title.
7. **[D1]** The playable card pool contains at least two mechanically distinct, differently illustrated cards in each of the Build, Recruit, Attack, and Diplomacy categories, with differing costs and effects within every category.
8. **[D2]** The map contains at least four visibly distinct, strategically connected territories with differing yields/properties and unambiguous current ownership.
9. **[D3]** At least two visually distinct AI rivals visibly take card-driven actions, grow their holdings or forces over time, and can attack and capture territory.
10. **[D4]** Constructing a qualifying structure or winning a battle visibly awards a stronger card, permanently increases deck size, and makes that card available in later draws.
11. **[D5]** Diplomacy can establish a timed, enforced truce; execute a defined resource trade; and betray an existing agreement for a defined advantage, with agreement state and duration visible.
12. **[V1]** During campaign play, the hand, gold, food, troops, deck size, turn number, and plays remaining are simultaneously readable in distinct, non-overlapping HUD regions.
13. **[V2]** A player can identify territory owners, rival positions, and built structures from the illustrated map and can read every card's type, cost, and effect.
14. **[V3]** Observing one turn makes card resolution, resource changes, construction, combat, trashing, and any capture apparent through on-screen animation and state updates rather than hidden calculations.
15. **[A1-A4]** All screens use a coherent authored parchment-and-ink medieval presentation: illustrated decree cards, illustrated cartographic terrain and structures, parchment panels, resource icons, faction emblems, and wax-seal controls; no core component is represented only by plain text, default widgets, flat grids, or untextured shapes.
16. **[A5]** Card play, combat, construction, capture, trash, and turn transitions animate, and the live map includes at least waving flags and chimney smoke as ambient motion.
17. A campaign never permits a fourth card play in a turn, a resource total below zero, an illegal target to consume a card or cost, a truce-prohibited attack, or a trashed card to re-enter the deck.
18. The result screen accurately identifies victory or defeat and displays territory-control history recorded across the completed campaign.
