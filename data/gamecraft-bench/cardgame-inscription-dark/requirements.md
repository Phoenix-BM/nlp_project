# Overview

Cardgame Inscription Dark is a complete, shippable Godot 4 micro-game set in an unsettling candlelit cabin. It combines lane-based card combat, creature sacrifice, automatic sigil abilities, a damage-balance win condition, and a branching overworld run in which the player's deck changes between battles.

The game shall be implemented as a connected experience rather than a collection of disconnected demonstrations. A player must be able to begin at the title screen, navigate the map, fight escalating opponents, use deck-modification events, reach a final boss, and arrive at a win or loss outcome without restarting the application.

## Game Purpose

The game shall make sacrificing weak creatures to summon stronger ones the central tactical decision. The intended tension comes from exchanging current board presence for future power, then combining creature statistics and passive sigils to move a physical damage scale five points against the opponent. The visual and audio presentation shall sustain a dark cabin-horror atmosphere through parchment cards, illustrated props, a wooden tabletop, a shadowed opponent, candlelight, dust, and smooth animated feedback.

# Functional Requirements

## 1. Application and Run Flow

- The project shall run in Godot 4 from `/workspace/game/` and launch without fatal errors using `godot --headless --path /workspace/game --quit-after 5`.
- The initial state shall be the title screen. Activating the Begin card shall start a run and transition to the overworld map.
- The connected run flow shall be: Title Screen -> Start Run -> Map Navigation -> Battle or Event -> Reward/Deck Change -> Map Navigation -> later encounters -> Final Boss -> Win or Loss.
- After completing a non-final node, the game shall return the player to the current run's map with the node marked complete and the next connected choices available.
- Deck changes made by rewards, totems, campfires, and traders shall persist for the remainder of the run and be reflected in subsequent battles.
- A battle loss shall end the run in a loss state. Defeating the final boss shall end the run in a win state. Each outcome shall be clearly announced and offer a way to return to the title screen or begin another run.

## 2. Title Screen

- The title screen shall depict a dim wooden table or dark cabin scene using textured or illustrated art rather than the default Godot background, an untextured solid fill, or default controls.
- The game name, **Cardgame Inscription Dark**, shall appear in rough, scratched, or hand-rendered lettering.
- A visibly card-shaped **Begin** control shall be clickable and shall provide hover/press feedback before transitioning into the run.
- A candle shall visibly flicker, and ambient dust motes shall move through the scene.

## 3. Card Model and Content

- The game shall contain at least 15 distinct creature-card definitions.
- Every creature card shall have a unique name, distinct authored creature illustration, attack value, health value, blood cost from 0 through 3 inclusive, and zero or more sigils.
- The card pool shall contain multiple stat, cost, and sigil combinations; it shall not consist of cards with identical statistics differentiated only by a label or color swap.
- Cards shall use a consistent parchment, hand-drawn visual design. Attack, current/max health, blood cost, and all assigned sigil icons shall be readable when the card is in the player's hand or on the battlefield at 1280x720. A focused or hovered card may expose an enlarged detail view when necessary for readability.
- The player's draw pile, hand, battlefield creatures, and persistent run deck shall be maintained as distinct game state. Death normally removes a creature from the battlefield; sigils may override the destination.
- Free cards with blood cost 0 shall be available and playable without a sacrifice so they can serve as sacrifice fodder.

## 4. Battlefield and Turn Interaction

- A battle shall show four aligned lanes. Each lane shall have one opponent slot facing one player slot.
- The battle view shall simultaneously communicate the four lanes, occupied cards, player's hand, opponent presence, damage scale and its current state, and the currently relevant card details at 1280x720.
- The player shall be able to select a card from hand and select an empty player-side lane as its destination.
- A zero-cost card shall enter the selected empty lane directly.
- A card with blood cost 1–3 shall not enter play unless the player first selects that many valid friendly creatures already on the battlefield for sacrifice. The interface shall identify how many sacrifices are required, how many have been selected, and which creatures are selected.
- The sacrifice selection shall allow confirmation only when the exact cost is met. Cancelling shall restore the pre-selection state without killing creatures or removing the card from hand.
- On confirmation, all selected creatures shall die with a visible multi-frame sacrifice/death effect before the costly card enters the chosen empty lane. Sigil-based death behavior shall still resolve.
- The game shall reject attempts to play into an occupied friendly slot, to pay with opponent creatures, or to summon a costly card when too few eligible friendly creatures exist. The rejected action shall leave game state unchanged and give visible feedback.
- Combat shall resolve in a deterministic lane order that is visually followable. A normal attacker damages the opposing creature in its lane; if no valid blocker is present, it deals its attack value directly to that opposing side through the damage scale.
- Damage to a creature shall reduce its current health. A creature at zero or less health shall die after applicable damage and sigil effects resolve.
- Attacks shall use motion or strike animation, damage shall show a hit reaction and numeric or equivalent readable feedback, and deaths shall be animated. Combat state shall not silently or instantaneously jump between outcomes.

## 5. Sigils

- Sigils shall be passive abilities that trigger automatically when their stated attack, damage, death, or turn condition occurs.
- Each sigil shall have a unique illustrated icon visible on every card bearing it. When a sigil triggers, its icon shall visibly flash, pulse, or animate before or during the effect.
- The following eight mechanically distinct sigils are required:
  - **Airborne:** the attacker bypasses a normal opposing creature and deals its attack damage directly to the opponent's side. An opposing Mighty Leap creature blocks it normally.
  - **Bifurcated Strike:** during its attack, the creature strikes both valid adjacent opposing lanes instead of only the lane directly ahead. At an outer lane, it strikes the single existing adjacent lane. Each target receives the creature's attack damage.
  - **Mighty Leap:** the creature can block an Airborne attacker in its lane, causing that attack to damage the blocker rather than the scale.
  - **Stinky:** while this creature remains in play, enemy creatures in the immediately adjacent lanes have their effective attack reduced by 1, to a minimum of 0. The modifier is removed when adjacency ends or the Stinky creature leaves play.
  - **Unkillable:** when this creature dies, its card returns to its owner's hand after leaving the battlefield instead of being discarded.
  - **Fledgling:** after the creature has survived one turn in play, it evolves once into a visibly identified stronger form with improved combat capability; it shall not evolve repeatedly.
  - **Touch of Death:** any creature that receives positive combat damage from this creature dies after the hit, regardless of remaining health.
  - **Many Lives:** the creature prevents its next three deaths. Each prevented death consumes one extra life, retains or restores the creature in its lane in a usable state, and visibly communicates the remaining extra lives; the fourth lethal event kills it normally.
- Multiple applicable sigils shall be able to coexist on a card, including sigils added at totem events. Their results shall be composed rather than arbitrarily suppressing all but one ability.
- Interactions shall follow the explicit exceptions above: Mighty Leap counters Airborne; Touch of Death only applies when positive damage reaches a creature; attack cannot fall below zero; and death-triggered Unkillable resolves when a death is not prevented by Many Lives.

## 6. Damage Scale, Victory, and Defeat

- Battle victory shall be determined by an illustrated physical balance scale, not by destroying every opposing card.
- The game shall track cumulative direct damage received by each side and display the net difference on the scale. Creature-to-creature damage shall not move the scale.
- Each direct hit shall add its damage to the receiving side. Damage received by opposite sides shall offset in the scale's net position.
- When either side has received at least 5 more cumulative direct damage than the other, that side shall immediately lose the battle and the other side shall win.
- After every direct-damage event, the scale shall smoothly animate toward the damaged side. Its direction and proximity to the five-point loss threshold shall be immediately apparent from the illustrated scale and accompanying markers or values.
- A hit, scale motion, and threshold result shall resolve in a readable sequence so the player can identify which attack changed the balance and ended the battle.

## 7. Opponents and Encounter Progression

- A run shall include at least three visually and mechanically distinct opponent encounters, including a final boss.
- Encounters shall use different opponent decks and strategies. Later opponents shall field stronger stat/cost profiles and more powerful sigil combinations than earlier opponents.
- The final boss shall have a unique encounter mechanic not used in regular battles, shall be visually identifiable as the boss, and shall still use the five-point damage-scale rule as the ultimate victory condition.
- During battles, the opponent shall be represented as a shadowy cabin figure with glowing eyes and shall play creatures into its four battlefield slots according to its encounter strategy.

## 8. Overworld Map

- Between encounters, the game shall show a themed overworld map made of connected nodes and visible path lines.
- The map shall branch. At every fork presented as a route decision, at least two connected next-node options shall be selectable; the route shall not reduce to one linear sequence.
- Nodes shall use distinct authored icons and appearances for all four types: card battle, totem pole, campfire, and trader. The player shall be able to distinguish node type before selecting it.
- Only currently reachable nodes shall accept selection. Completed nodes and unavailable paths shall be visibly differentiated.
- Selecting a reachable node shall animate travel or transition into that node's battle/event rather than using a hard cut.
- The map layout shall permit the player to encounter every node type during a run without restarting, while still requiring route choices at forks.

## 9. Rewards and Deck-Modification Events

- Completing battles shall lead to a visible reward or progression step before the next map choice; when a card reward is offered, the selected card shall be added to the persistent run deck.
- A **Totem Pole** event shall show the player's eligible cards and available sigils, let the player select one card and one sigil, and permanently add that sigil to the selected card. The modified card shall display the new icon and use the new effect in later battles.
- A **Campfire** event shall let the player select two distinct cards from the run deck and confirm a merge. The result shall be one card whose combat statistics combine those of the selected cards, and the two source cards shall no longer remain as separate deck entries. The result and its retained sigils shall be previewed before confirmation.
- A **Trader** event shall display illustrated card offers and support purchasing cards into the run deck. It shall also provide a sell interaction that removes a selected owned card in exchange for the same visible trade resource used for purchases. Unaffordable purchases and selling the last required playable card, if disallowed by the implementation, shall be disabled and explained visibly.
- Each event shall show a confirmation/result state and shall not modify the deck until the player confirms the choice.
- Event visuals shall be meaningfully distinct illustrated scenes or props, not the same panel with only its heading changed.

## 10. Presentation, Feedback, and Atmosphere

- The entire game shall use one coherent dark, muted visual language based on browns, deep greens, parchment neutrals, shadow, and candlelight yellows. Bright colors may be used only as restrained feedback accents.
- Core presentation assets shall be authored illustrations, textures, or pixel art: creature portraits, parchment card frames, wooden battlefield, scale prop, sigil symbols, opponent, map, and node icons. Default Godot widgets, plain text cards, untextured geometry, and solid-color placeholder panels shall not be the finished presentation.
- Card placement, sacrifice, attacks, hit reactions, deaths, scale tipping, sigil activations, map travel, and screen changes shall each use smooth multi-frame tween or sprite animation. No listed state change shall be communicated only by a single-frame snap or hard cut.
- Ambient candle flicker and drifting dust motes shall remain visible where appropriate without obscuring card statistics or controls.
- All interactive elements shall provide visible hover/focus and activation feedback. The currently selected hand card, sacrifice targets, lane target, map node, and event selection shall remain visually identifiable until resolved or cancelled.
- Essential combat events shall be understandable from visual cues: attack origin and target, damage amount, sigil activation, sacrifice/death, scale direction, and battle outcome.

# Acceptance Criteria

1. **Build (BUILD):** Running `godot --headless --path /workspace/game --quit-after 5` exits successfully with no fatal error, and the project opens on the authored title screen.
2. **Core summon mechanic (M1):** In a four-lane battle, a tester can play a 0-cost card directly, cannot play a 2-blood card without payment, can select and visibly sacrifice exactly two friendly field creatures, and then sees the 2-blood card enter an empty lane. Every examined card exposes attack, health, cost 0–3, art, and any sigil icons.
3. **Sigils (M2):** The card pool exposes all eight named sigils with eight distinct illustrated icons. Controlled combat situations demonstrate each unique effect, visible trigger feedback, Mighty Leap countering Airborne, and at least one card carrying multiple compatible sigils.
4. **Scale rule (M3):** Direct damage visibly and smoothly tips the illustrated scale toward the damaged side; opposing damage offsets the net position; creature damage does not move it; and the side reaching a net deficit of 5 loses even if creatures remain on both boards.
5. **Card depth (D1):** A content audit finds at least 15 uniquely named creature cards with distinct authored creature art and varied stat, cost, and sigil combinations.
6. **Map depth (D2):** The overworld visibly branches with at least two choices at every route fork, includes distinct battle, totem, campfire, and trader node artwork, and allows all four node types to be reached within one run.
7. **Encounter depth (D3):** One uninterrupted run demonstrates at least three distinct encounters including a final boss; decks and difficulty escalate, and the boss visibly uses a mechanic absent from regular battles.
8. **Persistent modification (D4):** A tester can add a sigil at a totem, merge two cards into one combined card at a campfire, purchase and sell cards at a trader, and observe every confirmed change persist in the deck and later battle.
9. **Battle readability (V1):** At 1280x720, the four lanes, placed cards, hand, attack, health, sigils, illustrated scale, tilt direction, current balance, and distance to the five-point threshold are simultaneously readable or available through an obvious focus detail.
10. **Combat feedback (V2):** Attacks move toward their targets, hits visibly react and communicate damage, sigil icons activate, sacrifices visibly kill selected creatures, and every direct hit animates the scale. A viewer can follow the action order without relying on hidden state.
11. **Complete loop (V3):** Without restarting, a tester can traverse Title -> Begin -> Map -> Battle -> Reward/Event -> Map -> later Battle/Event -> Boss -> Win, while losing any battle reaches the loss state and offers a restart route.
12. **Title presentation (A1):** The title shows the rough-lettered game name, an interactive Begin card, a textured dim table/cabin background, and candle/dust ambience; clicking Begin visibly transitions to the map.
13. **Art coherence (A2):** Cards, battlefield, map, opponent, events, and UI consistently use the dark cabin/parchment style with no default-grey screen, unrelated asset style, or conspicuous placeholder element.
14. **Authored assets (A3):** Inspection confirms illustrated creature portraits, parchment card frames, a textured wood table, an illustrated balance scale, themed map-node icons, and distinct illustrated sigil symbols rather than plain labels or programmatic stand-ins.
15. **Animation polish (A4):** Card placement, sacrifice, attack, hit, scale movement, sigil trigger, map travel, and screen transitions all play over multiple frames, while candle and dust effects provide continuous ambient motion and no required transition is a hard cut.
