# Overview

This specification defines a complete Godot 4 casino-noir poker roguelike micro-game. The player builds poker hands from an eight-card draw, accumulates score against escalating blinds, buys run-altering items between rounds, and combines Jokers and enhanced playing cards to create increasingly powerful scoring chains. A run consists of a Small Blind, a Big Blind, and a Boss Blind, followed by either victory or defeat and a run summary.

The implementation shall be a connected, playable vertical slice rather than a disconnected demonstration. It shall launch into a title screen, allow every required game state to be reached through visible controls, and run at 1280×720 without clipped, overlapping, or unreadable core information.

## Game Purpose

The game shall create the fantasy of turning ordinary poker hands into extreme scores through understandable combinations of poker values, card enhancements, and rule-changing Jokers. The player must make meaningful choices about which cards to play or discard, which shop items to buy, and how to adapt to announced Boss Blind restrictions. A successful run defeats all three blinds; failure to reach any blind target before the available hands are exhausted ends the run.

# Functional Requirements

## 1. Application flow and run states

- **FR-1.1 — Startup:** Launching the project shall display the Title Screen rather than entering gameplay directly.
- **FR-1.2 — Title Screen:** The Title Screen shall show the game title, an interactive **New Run** button, and an interactive **Stats** button. New Run shall initialize all run state and transition into the Small Blind. Stats shall open a readable statistics view and provide a way back to the Title Screen.
- **FR-1.3 — Connected loop:** A run shall follow this reachable sequence without restarting the application: Title Screen → Small Blind → Shop → Big Blind → Shop → Boss Blind → victory or defeat → Run Summary → Title Screen or New Run.
- **FR-1.4 — Run initialization:** Starting a new run shall reset score, money, deck state, owned Jokers, enhancements, vouchers, consumables, blind progression, hands, and discards to their configured starting values.
- **FR-1.5 — Blind completion:** A blind is defeated as soon as the accumulated round score meets or exceeds its target. The game shall award money, show a completion result, and advance to the next Shop or, after the Boss Blind, to a victory Run Summary.
- **FR-1.6 — Run failure:** If the player uses the final available hand and remains below the blind target, the run shall end immediately in defeat and transition to the Run Summary.
- **FR-1.7 — Run Summary:** The summary shall identify victory or defeat and display at least the final blind reached, total run score, best single-hand score, money earned, and poker hands played. It shall offer **New Run** and **Title Screen** actions.
- **FR-1.8 — Persistent stats:** Completed runs shall update the Stats view with at least runs played, runs won, highest run score, and highest single-hand score. Persistence across application launches is required.

## 2. Deck, deal, selection, and discard

- **FR-2.1 — Standard deck:** The run shall use a standard 52-card deck containing ranks 2 through Ace in clubs, diamonds, hearts, and spades. A playing card shall have exactly one rank and one suit, except where a purchased booster explicitly adds another card to the run deck.
- **FR-2.2 — Draw behavior:** Cards shall be drawn without replacement from the current run deck. When the draw pile cannot refill the hand, previously played and discarded cards shall be shuffled into a new draw pile; cards currently in hand shall never be duplicated by this process.
- **FR-2.3 — Hand size:** At the start of a blind, and after each play or discard when enough cards remain, the player's hand shall contain eight cards.
- **FR-2.4 — Selection:** Clicking or activating a face-up playing card shall toggle its selected state. The player may select one through five cards; attempting to select a sixth shall leave the existing selection unchanged and provide visible feedback. Selected cards shall be visibly raised, outlined, or otherwise highlighted without obscuring their rank, suit, or enhancement.
- **FR-2.5 — Play Hand:** **Play Hand** shall be enabled only while one through five cards are selected. Activating it shall remove the selected cards from the hand, evaluate and score them, consume one remaining hand, refill the hand to eight cards, and clear selection after the scoring sequence. Activating the action with no selection shall not consume a hand or change score.
- **FR-2.6 — Discard:** When discards are available, the player may select one through five cards and activate **Discard** to remove those cards, consume one remaining discard, draw the same number of replacements, and clear selection. Discarding shall not consume a hand or award score. Activating Discard with no selection shall do nothing and consume no discard.
- **FR-2.7 — Limited resources:** Every blind shall start with multiple playable hands and a finite number of discards. The exact starting counts may be data-configured, but the normal Small and Big Blinds shall provide at least two hands and at least one discard. Remaining counts shall always be visible during play.

## 3. Poker-hand evaluation

- **FR-3.1 — Hand categories:** Played cards shall be evaluated using standard poker rank and suit relationships. The recognized categories, from highest to lowest, shall be Royal Flush, Straight Flush, Four of a Kind, Full House, Flush, Straight, Three of a Kind, Two Pair, Pair, and High Card.
- **FR-3.2 — Variable selections:** Five-card categories shall require five played cards. Rank-group categories may be recognized from selections of fewer than five cards when the required group is present; otherwise the result is High Card. Ace may be high in 10-J-Q-K-A or low in A-2-3-4-5, but straights shall not wrap around.
- **FR-3.3 — Best applicable category:** If a selection satisfies multiple categories, the highest category in FR-3.1 shall be used unless a Joker explicitly changes category resolution.
- **FR-3.4 — Result feedback:** Each submitted hand shall visibly display its resolved poker-hand name before or during scoring. The evaluation shall also identify which played cards contributed to the category so category-dependent modifiers can be applied consistently.

## 4. Scoring and sequential feedback

- **FR-4.1 — Base scoring table:** Every category in FR-3.1 shall have a data-defined base chip value and base multiplier. Pair shall default to **10 chips ×2**, and Flush shall default to **35 chips ×4**; all other categories shall have distinct configured values appropriate to their relative strength.
- **FR-4.2 — Calculation model:** A played hand's score shall begin with its category's base chips and multiplier. Card enhancements and Joker effects shall then modify chips, multiplier, hand category, or final score according to their descriptions. The awarded hand score shall be the final chips multiplied by the final multiplier, including any explicit final-score multipliers.
- **FR-4.3 — Deterministic order:** Scoring shall resolve in a visible, deterministic order: hand category and base values → played-card enhancement effects → owned Jokers from left to right → final hand score → addition to round score. Reordering owned Jokers is not required, but the displayed slot order shall match trigger order.
- **FR-4.4 — Scoring cascade:** Scoring shall not resolve as a single instantaneous update. The interface shall present base chips and multiplier first, then trigger each applicable enhancement and Joker one at a time, update the running chips, multiplier, and/or total after each step, and finally add the completed hand score to the round score.
- **FR-4.5 — Readability of calculation:** Every step shall name or visually identify its source and show its numeric effect. Multiplier changes shall receive visual emphasis through scale and color animation; chips shall visibly accumulate; the running total shall update during the sequence.
- **FR-4.6 — Trigger presentation:** The currently resolving card or Joker shall animate and be highlighted. Scoring shall include authored visual effects such as particles, flashes, trails, or stamped numeric callouts, while preserving legibility.
- **FR-4.7 — Input lock:** Play Hand and Discard shall be unavailable while a scoring cascade, deal, blind announcement, or screen transition is in progress, preventing duplicate submissions or state corruption.

## 5. Blinds and progression

- **FR-5.1 — Blind order:** Blind progression shall be Small Blind, Big Blind, then Boss Blind. Each blind shall show its name and target before gameplay begins.
- **FR-5.2 — Escalation:** Target scores shall strictly increase from Small Blind to Big Blind to Boss Blind. Targets shall be balanced so an unmodified legal hand can make progress while Joker and enhancement combinations materially improve success.
- **FR-5.3 — Play-screen comparison:** Current accumulated round score and blind target shall be shown together throughout the blind, including whether the target has been reached.
- **FR-5.4 — Boss selection:** Each run shall select or otherwise present one of at least three implemented Boss Blind conditions. The condition's name, illustration, and exact gameplay effect shall be announced before the Boss Blind begins and remain inspectable during the round.
- **FR-5.5 — Required Boss conditions:** At least the following three distinct, functional conditions shall exist:
  - **Veiled Clubs:** club cards in the player's hand are face-down, hiding rank and suit from the player while remaining selectable and retaining their true identity for evaluation.
  - **The Drought:** the Boss Blind starts with zero discards and the Discard action is visibly disabled.
  - **Opening Tax:** the first played hand has its final score reduced by 50%, clearly shown as a scoring step; later hands score normally.
- **FR-5.6 — Boss reward:** Defeating the Boss Blind shall grant or reveal a Joker reward before the victory summary, subject to the five-slot capacity rule. If all slots are occupied, the player shall be able to decline the reward or replace one owned Joker.

## 6. Jokers

- **FR-6.1 — Capacity and display:** The player may own at most five Jokers. The play screen shall show five Joker slots, distinguish occupied and empty slots, and expose each owned Joker's name and exact effect through readable tooltip or focus text.
- **FR-6.2 — Content quantity:** At least eight distinct collectible Jokers shall be implemented. Every Joker shall have a unique name, unique illustrated artwork, and a mechanically accurate description.
- **FR-6.3 — Rule-changing variety:** The Joker set shall contain effects across multiple operation types, including additive chips, additive multiplier, multiplicative multiplier, suit-dependent scoring, rank- or category-dependent scoring, and at least one hand-category transformation. Examples consistent with the vision include tripling the value contributed by hearts and treating a Pair as a Full House; if implemented, their descriptions and scoring behavior shall match exactly.
- **FR-6.4 — Functional triggers:** A Joker shall trigger only when its stated condition is satisfied. Its visible trigger in the scoring cascade and its numeric or category effect shall agree with its description.
- **FR-6.5 — Synergy:** The available Joker set and resolution order shall permit at least one combination of two or more Jokers where one effect increases a value that a later multiplicative effect multiplies, producing greater-than-additive and potentially exponential score growth.
- **FR-6.6 — Acquisition:** Jokers shall be purchasable in Shops and earnable from the Boss Blind. A purchase or reward shall immediately populate an empty slot unless replacement handling is required.
- **FR-6.7 — Full capacity:** The game shall prevent acquiring a sixth Joker without first replacing or selling/declining one. It shall explain that all five slots are occupied rather than silently charging money or deleting a Joker.

## 7. Card enhancements

- **FR-7.1 — Enhancement types:** At least three enhancement types shall exist: **Foil**, **Holographic**, and **Polychrome**. Each type shall have a distinct, data-defined scoring bonus and a description that states when and how the bonus applies.
- **FR-7.2 — Required visual distinction:** Foil shall use an animated metallic shimmer, Holographic shall use an animated rainbow/iridescent treatment, and Polychrome shall use a multicolor glow or aura. Each treatment shall remain visibly distinct from normal cards and from the other enhancement types without hiding rank or suit.
- **FR-7.3 — Application:** Buying a card enhancement shall let the player apply it to a specific eligible playing card in the run deck. The chosen card shall retain the enhancement for the remainder of that run.
- **FR-7.4 — Scoring:** When an enhanced card is included in a played hand and meets its enhancement's stated trigger, its bonus shall appear as its own step in the scoring cascade and alter the final hand score.

## 8. Shop, economy, vouchers, boosters, and consumables

- **FR-8.1 — Shop timing:** A Shop shall appear after the Small Blind and after the Big Blind. The player shall be able to inspect inventory, make zero or more purchases, and explicitly continue to the next blind.
- **FR-8.2 — Currency:** Money earned from defeated blinds shall persist throughout the run. The current balance shall be visible in gameplay and the Shop. A successful purchase shall subtract the displayed price exactly once.
- **FR-8.3 — Inventory categories:** Each Shop shall offer priced inventory drawn from at least four categories: Jokers, card enhancements, vouchers, and booster packs. The interface shall visually identify each item's category, name, art, description, and price. Consumable items may be offered separately or inside boosters.
- **FR-8.4 — Purchase validation:** An item may be purchased only when the player has enough money and any capacity or target requirement can be satisfied. Invalid purchases shall not change money or inventory and shall provide a readable reason.
- **FR-8.5 — Vouchers:** Vouchers shall provide permanent upgrades for the current run, such as an extra hand, extra discard, Shop discount, or increased reward. Their effect shall be applied on purchase and reflected in relevant counters or prices.
- **FR-8.6 — Booster packs:** Purchasing a booster pack shall open a themed reveal where the player can inspect new playing-card choices and add at least one selected card to the run deck. Added cards may include an enhancement; the chosen result shall affect subsequent draws.
- **FR-8.7 — Consumables:** At least one consumable item shall be obtainable through the Shop or a booster. It shall state a one-use effect, expose a usable control at a legal time, apply that effect once, and then leave the inventory.
- **FR-8.8 — Sold items:** A purchased one-off Shop item shall be marked sold or removed and shall not be chargeable a second time in the same Shop visit.
- **FR-8.9 — Shop presentation:** Joker, enhancement, voucher, booster, and consumable offerings shall use category-specific authored illustrations or icons rather than relying only on text or color swaps. The Shop shall have a casino-themed illustrated backdrop and a visible transition in and out.

## 9. Interface and information design

- **FR-9.1 — Required play HUD:** At 1280×720 the play screen shall simultaneously and legibly show the eight-card hand area, selected cards, current round score and blind target, hands remaining, discards remaining, five Joker slots, active Boss condition when applicable, and money.
- **FR-9.2 — Controls:** Play Hand and Discard shall be clearly labeled and visibly communicate enabled, disabled, hover/focus, and pressed states. All Title, Stats, Shop, replacement, summary, and continue actions shall provide equivalent visible state feedback.
- **FR-9.3 — Tooltips:** Hovering or keyboard/controller-focusing a Joker, Shop item, enhancement, voucher, booster, consumable, or Boss condition shall show its name and exact gameplay effect without covering essential controls.
- **FR-9.4 — Error feedback:** Illegal actions—including selecting more than five cards, unaffordable purchases, full Joker capacity, unavailable discards, and actions during animation—shall receive visible feedback and shall not consume resources.
- **FR-9.5 — Input accessibility:** Every essential action shall be operable with mouse. Buttons and selectable cards shall also expose focus states for keyboard or controller navigation.

## 10. Visual direction, authored assets, and animation

- **FR-10.1 — Casino-noir identity:** All screens shall use a coherent casino-noir visual language based on green felt, gold accents, deep reds, dark wood or shadowed backgrounds, and consistent typography. No screen shall use the plain Godot background, default control styling, or an undecorated solid-color presentation.
- **FR-10.2 — Title art:** The title shall appear in a themed or custom gold embossed treatment over an illustrated or textured casino-felt/noir background. Authored card-shuffling imagery shall animate in the background.
- **FR-10.3 — Playing-card art:** Playing cards shall have authored faces with clearly recognizable ranks and suit symbols, illustrated backs, and consistent borders. Face cards shall have visual treatment beyond plain text labels.
- **FR-10.4 — Unique Joker art:** Each of the minimum eight Jokers shall use genuinely different illustrated content, not only a shared drawing with text, tint, or geometric color variation.
- **FR-10.5 — Styled UI:** HUD panels, buttons, counters, Shop panels, announcements, tooltips, and summary panels shall use custom textures, borders, icons, and themed fonts. They shall not appear as raw default Godot widgets.
- **FR-10.6 — Authored effects:** Scoring and Joker triggers shall use authored particle sprites or illustrated effect textures. Enhancement effects shall use visible textures, shaders, sprite animation, or a combination rather than plain static fills.
- **FR-10.7 — Motion continuity:** Card dealing, card selection, hand submission, scoring steps, Joker triggers, Shop entry/exit, blind announcements, and all screen changes shall animate over multiple frames. Screen changes shall use fades, slides, or both; no listed transition shall be a hard cut.
- **FR-10.8 — Deal and submission motion:** Dealt cards shall enter in sequence with position and/or rotation movement. Selected cards shall smoothly move to and from their highlighted state. Submitted and discarded cards shall animate out before replacements animate in.
- **FR-10.9 — Layout stability:** Animations, long item descriptions, large scores, and enhancement effects shall not cause core HUD elements to overlap or leave the 1280×720 viewport.

## 11. Technical and state integrity

- **FR-11.1 — Engine and location:** The game shall be implemented as a Godot 4 project at `/workspace/game/` in the evaluation environment.
- **FR-11.2 — Launch stability:** The project shall launch headlessly using `godot --headless --path /workspace/game --quit-after 5`, exit with code 0, and produce no fatal errors.
- **FR-11.3 — Single-action safety:** Rapid or repeated input shall not score a hand twice, buy an item twice, consume extra resources, or bypass a transition.
- **FR-11.4 — State persistence within a run:** Money, owned Jokers, run-deck changes, enhanced cards, vouchers, and consumables shall survive all blind and Shop transitions until the run ends.
- **FR-11.5 — Recoverable navigation:** Returning from Stats, finishing a summary, declining a reward, leaving a booster, or making no Shop purchase shall always leave a visible route to the next valid game state.

# Acceptance Criteria

## Core mechanics

- **AC-M1 (FR-2.1–FR-3.4):** Starting a blind visibly deals eight distinct cards. The evaluator correctly labels representative selections for High Card, Pair, Two Pair, Three of a Kind, Straight (including ace-low), Flush, Full House, Four of a Kind, Straight Flush, and Royal Flush. One to five cards can be selected, selection is visibly highlighted, a sixth cannot be added, and a legal discard redraws cards while reducing the discard counter by exactly one.
- **AC-M2 (FR-4.1–FR-4.7):** Playing a known Pair begins from 10 chips ×2, while a known Flush begins from 35 chips ×4. The game visibly presents base values, each applicable enhancement, and each applicable Joker in deterministic sequence; numeric values update at every step before the final hand score is added to the round score.
- **AC-M3 (FR-1.5–FR-1.6, FR-5.1–FR-5.6):** Targets strictly escalate through Small, Big, and Boss Blinds. Each blind permits multiple hands. Exhausting hands below target reaches defeat and Run Summary; reaching target advances correctly. A Boss condition is announced before play and demonstrably changes the corresponding gameplay rule.

## Content depth

- **AC-D1 (FR-6.1–FR-6.7):** The content catalog contains at least eight functionally distinct, individually illustrated Jokers. Their descriptions match observed triggers, no more than five can be owned, and at least one multi-Joker setup produces a multiplicative synergy visible in the scoring cascade.
- **AC-D2 (FR-8.1–FR-8.9):** A player can enter each between-round Shop, inspect priced offerings from Jokers, enhancements, vouchers, and boosters, spend earned money, and see the purchase reflected in both balance and persistent run state. At least one functional consumable is obtainable. Insufficient funds and full capacity do not charge the player.
- **AC-D3 (FR-5.4–FR-5.5):** Veiled Clubs hides club identities, The Drought removes/disables discards, and Opening Tax visibly halves only the first hand's final score. Each has distinct authored presentation, is announced before its Boss round, and remains inspectable.
- **AC-D4 (FR-7.1–FR-7.4):** Foil, Holographic, and Polychrome cards are distinguishable from normal cards and each other while rank and suit remain readable. Playing each enhanced card displays and applies its stated scoring bonus as a separate animated step.

## Functional visuals

- **AC-V1 (FR-9.1–FR-9.5):** At 1280×720, the dealt cards, selected state, score/target comparison, remaining hands and discards, Joker slots and effects, Boss condition when present, and money are all visible, readable, themed, and non-overlapping.
- **AC-V2 (FR-4.3–FR-4.6):** A hand with multiple modifiers produces a followable animation: chips accumulate, multipliers receive scale/color emphasis, source art triggers one at a time, and the running numeric result changes before the final total settles.
- **AC-V3 (FR-1.1–FR-1.8, FR-8.1):** From a fresh launch, a tester can traverse Title → New Run → play and clear Small Blind → Shop → clear Big Blind → Shop → announced Boss Blind → victory summary, and can separately trigger defeat and return to Title or start another run without restarting the application.

## Presentation and art

- **AC-A1 (FR-10.1–FR-10.2):** The first screen uses a textured/illustrated casino-noir setting, animated card-shuffling imagery, and a themed gold game title. New Run is visibly interactive and enters the Small Blind. The screen is neither Godot grey nor an undecorated solid fill.
- **AC-A2 (FR-8.9, FR-10.1–FR-10.6):** Playing cards, Jokers, Shop inventory, panels, typography, and effects consistently use green, gold, deep-red casino-noir art direction, with no default UI controls or visibly incompatible placeholder style.
- **AC-A3 (FR-10.3–FR-10.6):** Playing cards show illustrated faces, ranks, and suit symbols; all eight Jokers have unique art; the Shop has a themed backdrop and category-specific item imagery; UI uses custom fonts and styled panels; scoring uses authored particle imagery.
- **AC-A4 (FR-10.7–FR-10.9):** Dealing, selecting, submitting, modifier resolution, Joker triggers, Shop transitions, blind announcements, and screen changes all progress over multiple rendered frames. Fades or slides connect screens, and none of the listed moments snaps or hard-cuts to its final state.

## Reliability and completion

- **AC-R1 (FR-11.1–FR-11.2):** The Godot 4 project exists at `/workspace/game/` and passes `godot --headless --path /workspace/game --quit-after 5` with exit code 0 and no fatal errors.
- **AC-R2 (FR-11.3–FR-11.5):** Repeated clicks during scoring, purchasing, and transitions cannot duplicate outcomes. All purchased upgrades and deck changes remain active through later rounds, and every modal or secondary screen has a functioning route forward or back.
