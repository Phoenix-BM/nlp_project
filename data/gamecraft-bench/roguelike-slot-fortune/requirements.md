# Overview

Slot Fortune is a complete, polished slot-machine roguelike for Godot 4. A run alternates between randomized 3-by-5 slot spins and symbol-pool curation. Landed symbols earn coins and interact with orthogonally or diagonally adjacent symbols; the player uses the shop to build compounding combinations while preparing for rent every five spins. Rent rises after every successful payment. A run ends when the player cannot pay the amount due.

The game shall run as a continuous experience at 1280x720, from title screen through gameplay and results, without requiring an application restart. The implementation shall use a cohesive casino/luck presentation and authored illustrated or pixel-art assets rather than text, flat color blocks, primitive shapes, or unstyled Godot controls as the primary representation of symbols, the slot machine, or UI.

## Game Purpose

The player must curate a randomized pool of symbols to create reliable, increasingly valuable adjacency combinations, earn and spend coins, and survive as many escalating five-spin rent cycles as possible. Short-term shop spending must compete with the need to retain enough coins for the next rent payment. Runs should support multiple viable builds and produce different choices because shop inventory and reel outcomes are randomized.

# Functional Requirements

## 1. Screens and Run Flow

- **FR-1.1 — Title screen:** On launch, display the name **Slot Fortune**, a stylized slot machine with glowing illustrated symbols, and a clearly styled control that starts a new run. Gameplay shall not begin until that control is activated. [V1, A1]
- **FR-1.2 — New run:** Starting a run shall initialize the starting coin balance, first rent amount, five spins until rent, statistics, and a reel pool containing a small selection of basic symbols including Coin, Cherry, and Gem. All initialized values shall be visible or discoverable in the gameplay HUD. [M4, M5, V2, V3]
- **FR-1.3 — State sequence:** Each turn shall proceed through `ready to spin -> reel animation -> left-to-right activation and payout -> shop -> rent check when due -> ready to spin`, or to game over after a failed rent check. Input that would skip, duplicate, or reorder a state shall be disabled while that state is resolving. [V2]
- **FR-1.4 — Continued play:** Closing the shop after a non-rent turn, or completing a successful rent payment after a rent turn, shall return to the next spin in the same run with the current pool, balance, rent progression, and statistics preserved. [V2, M5]
- **FR-1.5 — Results and restart:** A failed rent check shall open a styled game-over screen. It shall offer a control to start a fresh run and a control to return to the title screen. [D5, V2, A3]

## 2. Slot Grid and Spin Resolution

- **FR-2.1 — Grid:** Gameplay shall display five reels with three visible rows each, for exactly 15 visible symbol cells in a clearly framed 3-by-5 grid. [M1, V4, A2]
- **FR-2.2 — Random landing:** Activating Spin shall animate the reels before populating all 15 cells with randomly selected entries from the player's current symbol pool. A pool entry represents one possible symbol occurrence, so adding or removing an entry changes that symbol's chance of appearing. [M1, M3]
- **FR-2.3 — Spin lock:** A spin shall be allowed only in the ready-to-spin state and shall resolve exactly once. The player cannot spin while reels, payouts, the shop, rent resolution, or game over are active. [V2]
- **FR-2.4 — Activation order:** After all reels stop, landed symbols shall activate one cell at a time from the leftmost column to the rightmost column; cells within a column shall use a fixed top-to-bottom order. Effects shall resolve immediately in that order so an earlier destroy or transform effect changes what later cells can activate. [M1, M2]
- **FR-2.5 — Adjacency:** “Adjacent” shall mean any of the up to eight cells sharing an edge or corner with the source cell. Effects shall never wrap across opposite grid edges. [M2]
- **FR-2.6 — Base and combination payout:** Each symbol that remains present when its activation is reached shall award its base coin value, modified by applicable matching and special-symbol effects. Adjacent matching symbols shall provide a defined additional payout or multiplier. Each earned amount shall be credited once and added to both the current-spin total and persistent coin balance. [M1, M5]
- **FR-2.7 — Interaction types:** The symbol set shall implement at least these three mechanically distinct interactions: (a) **multiply**, such as Cat multiplying adjacent Milk or a fruit booster doubling adjacent fruit; (b) **destroy/consume**, such as Furnace consuming adjacent Ore and granting a bonus; and (c) **transform**, in which a symbol changes an adjacent symbol into a different defined symbol before that neighbor activates. Thief shall also steal value from adjacent symbols and credit the resulting value to its own payout. [M2]
- **FR-2.8 — Deterministic effect definitions:** Every symbol's detail text shall state its base value, eligible targets, multiplier or flat value, and whether targets are modified, consumed, or transformed. When several eligible neighbors exist, the effect shall apply to all eligible neighbors unless the detail text explicitly states a fixed target count and deterministic selection order. [M2, V3]
- **FR-2.9 — Interaction feedback:** During activation, the active symbol shall pulse or highlight. An interaction shall visibly connect or highlight its source and target cells. Destroyed symbols shall disappear with an effect, transformed symbols shall visibly change icon, and awarded coins shall cascade or travel toward the coin counter with particle feedback. [V4, A4]
- **FR-2.10 — Payout reporting:** The HUD shall show a running total for the current spin. Every activation shall show an attributed amount at its grid cell, and the completed-spin view shall provide a readable breakdown associating payouts and bonuses with their source symbols or combinations. [M5, V3]

## 3. Symbol Content, Rarity, and Builds

- **FR-3.1 — Content quantity:** Provide at least 15 mechanically distinct symbol types distributed across Common, Rare, and Legendary tiers. Every type shall have a defined name, rarity, base value, shop cost, illustrated icon, and effect description. [D1]
- **FR-3.2 — Visual distinction:** Each symbol type shall use a genuinely distinct authored icon with a recognizable silhouette and color treatment. Rarity shall have consistent visual styling that does not replace the unique icon. Symbols shall not rely on text labels or color swaps of one shape for identification. [D1, V4, A2]
- **FR-3.3 — Tier power:** Rare and Legendary symbols shall offer higher base value, broader targeting, stronger multipliers, or more unusual interactions than the basic Common set. Legendary symbols shall remain uncommon shop outcomes even after they become eligible. [D1, D3]
- **FR-3.4 — Build paths:** The available symbols shall support at least three distinct, deliberately buildable synergy paths. These shall include: a Cat/Milk multiplier path; an Ore/Furnace consume path; and a fruit path in which a booster multiplies adjacent fruit such as Cherry. Additional symbols, including Gem, Coin, Thief, and transformation symbols, may bridge or form other strategies. [D2]
- **FR-3.5 — Compounding potential:** Each required build path shall contain at least two complementary symbol types and shall be capable of producing a payout materially greater than the same landed symbols' unmodified base-value sum when arranged adjacently. Repeated compatible modifiers may compound only according to the displayed effect definitions. [D2]
- **FR-3.6 — Pool visibility:** During gameplay the complete current symbol pool shall be inspectable, including duplicate entries, each symbol's rarity, and its effect. The display shall update immediately after an addition or removal. [M3, V3]

## 4. Shop and Pool Curation

- **FR-4.1 — Shop timing:** After every completed spin and payout, show a themed shop before the next spin or rent resolution. [M3, V2]
- **FR-4.2 — Offers:** Each shop visit shall present exactly three randomly selected symbol offers. Each offer shall show a unique icon, name, rarity, effect summary, and coin price. The inventory shall be rerolled for each visit and shall not use one fixed trio throughout a run. [M3, D3, A3]
- **FR-4.3 — Purchases:** Selecting an affordable offer shall deduct its displayed price once and add one corresponding entry to the reel pool. An unaffordable offer shall be visibly disabled and shall not change balance or pool. Purchased offers cannot be purchased again during the same visit unless multiple copies were explicitly generated as separate offers. [M3, M5]
- **FR-4.4 — Removal:** Every shop shall provide a remove-symbol action with its coin fee visible before confirmation. It shall open the current pool, allow one removable entry to be selected, require explicit confirmation, deduct the fee once, and remove exactly that entry. The action shall be disabled when the fee is unaffordable or when removal would leave no pool entries. [M3, M5]
- **FR-4.5 — Shop completion:** The player may leave the shop without buying or removing anything. After leaving, the shop shall not be reopened for that spin. [V2]
- **FR-4.6 — Rarity progression:** Common symbols shall dominate early shop visits. Rare symbols shall become more likely as completed rent cycles increase, and Legendary symbols shall become eligible only in later cycles. The current cycle's rarity probabilities or equivalent tier-availability information shall be visible in the shop, making the progression understandable. [D3]

## 5. Economy, Rent, and Difficulty

- **FR-5.1 — Persistent balance:** The coin balance shall persist for the entire run. Spin payouts increase it; symbol purchases, removal fees, and successful rent payments decrease it. No transaction may reduce it below zero. [M5]
- **FR-5.2 — Always-visible pressure:** Throughout active gameplay, the HUD shall continuously display current coin balance, current rent amount, and the integer number of spins remaining until rent. [M4, V3]
- **FR-5.3 — Schedule:** Rent shall be due after every fifth completed spin. The countdown shall begin at 5, decrement once after each resolved spin, and reach 0 on the due spin. Shop resolution for that spin occurs before the rent check, allowing purchases but exposing the player to the displayed rent obligation. [M4, V2]
- **FR-5.4 — Successful payment:** If balance is at least the amount due after the due spin's shop closes, deduct the full rent, play a prominent payment animation and sound/visual acknowledgment, increment completed rent cycles, increase the next rent by the defined escalation schedule, and reset the countdown to 5. [M4, D4, A4]
- **FR-5.5 — Failure:** If balance is below the amount due at the rent check, do not permit debt or partial payment; end the run and show the results screen. [M4, D5]
- **FR-5.6 — Predictable escalation:** The first cycle shall be forgiving enough to be payable from the starting pool under ordinary play, while later amounts shall require effective combinations. The current and next rent amounts, or a short schedule containing them, shall be visible before spending decisions. The formula or table shall be fixed during a run and every successful cycle shall strictly increase rent. [D4]

## 6. Statistics and Game Over

- **FR-6.1 — Tracked statistics:** From run start, track completed spins, highest payout achieved in one spin (“Peak Coins”), cumulative gross coins earned before spending, completed rent cycles, and the highest-value named interaction or symbol combination (“Best Symbol Combo”). [D5]
- **FR-6.2 — Best combo tie:** A combo record shall include its displayed name or participating symbol types and its attributed coin value. A strictly higher value replaces the record; ties retain the first achieved record. [D5]
- **FR-6.3 — Results:** Game over shall display all five tracked results: spins survived, Peak Coins, total coins earned, rent cycles completed, and Best Symbol Combo with its value. [D5]

## 7. Presentation, Accessibility, and Runtime

- **FR-7.1 — Art direction:** Title, slot cabinet, grid, symbol art, HUD, shop, payout panel, rent presentation, and results screen shall share a vibrant casino/luck palette, consistent typography, borders, lighting, and icon language. Placeholder art and visibly mismatched asset styles are not acceptable. [A1]
- **FR-7.2 — Styled UI:** Coin and rent displays, buttons, panels, tooltips, offer cards, payout breakdown, and results shall use themed skins and interaction states rather than raw default Godot controls. [A3]
- **FR-7.3 — Readability:** At 1280x720, all required HUD values, the entire 3-by-5 grid, main controls, shop offers, and results shall fit on screen without clipping or overlap. Text shall remain legible, icons shall be distinguishable, and enabled, disabled, hover, and selected controls shall have visibly different states. [V3, V4]
- **FR-7.4 — Motion:** Reel movement shall visibly interpolate before stopping rather than snapping; stops shall be readable as separate reel events. Activation pulses, payout cascades/particles, interaction connectors, transforms/destruction, and rent payment shall finish without blocking progression indefinitely. [M1, A4]
- **FR-7.5 — Runtime:** The delivered Godot 4 project shall launch successfully with `godot --headless --path /workspace/game --quit-after 5`, exit with code 0, and emit no fatal errors. [BUILD]

# Acceptance Criteria

- **AC-1 — Launch and title:** Given a fresh launch, the project passes the specified headless command. In an interactive launch, a styled title screen—not the gameplay grid—shows the Slot Fortune name, an illustrated glowing slot machine, and a working start control. [BUILD, V1]
- **AC-2 — Complete uninterrupted loop:** Starting a run initializes Coin, Cherry, and Gem entries and reaches a 3-by-5 grid. A tester can spin, watch all reels animate and stop, observe ordered payouts, enter and leave the shop, and return to the next spin without restarting. [M1, V2]
- **AC-3 — Random reel and pool weighting:** Across repeated spins, landed layouts vary. Adding one symbol entry makes it eligible in later landings; removing that entry removes precisely one copy and it no longer contributes that copy's selection weight. [M1, M3]
- **AC-4 — Interaction coverage:** Using normal play or a reproducible test setup, demonstrate one multiply interaction, one destroy/consume interaction, and one transform interaction. In each case the source and target are visibly connected/highlighted, resolution follows left-to-right/top-to-bottom order, and the payout breakdown reflects the effect exactly. [M2, V4, A4]
- **AC-5 — Economy accounting:** For a completed spin, the sum of displayed attributed payouts equals the spin total and increases the persistent balance by that amount. A purchase, removal, and rent payment each subtract exactly their displayed costs; an unaffordable action changes nothing. [M5]
- **AC-6 — Shop:** Every post-spin shop contains three described and priced offers plus a fee-based removal action. Offers vary across visits. Buying adds exactly one pool entry, confirmed removal deletes exactly one selected entry, skipping is allowed, and the visible pool immediately reflects changes. [M3, D3]
- **AC-7 — Content audit:** The symbol catalog contains at least 15 types across all three rarity tiers, each with distinct authored artwork, base value, price, and effect definition. Rare/Legendary mechanics are demonstrably stronger or more distinctive than the basic Common set. [D1, A2]
- **AC-8 — Strategic paths:** Cat/Milk, Ore/Furnace, and fruit/booster builds can each be assembled through the shop and each produces adjacency payouts above unmodified base totals. No single one of these paths is the only implemented synergy. [D2]
- **AC-9 — Rarity progression:** Early-cycle shop observations are Common-heavy and contain no prematurely eligible Legendary offers. After advancing rent cycles, Rare odds increase and Legendary offers become possible; the UI communicates this progression. [D3]
- **AC-10 — Rent success:** The HUD shows rent, next rent or escalation schedule, and spins remaining at all times. The counter reaches zero after exactly five spins. With sufficient balance, the shop closes into a dramatic full payment, balance decreases correctly, rent strictly increases, completed cycles increment, and the countdown resets to 5. [M4, D4, A4]
- **AC-11 — Rent failure and results:** At a due rent check with insufficient coins, the run ends without debt. The styled results screen correctly shows spins survived, Peak Coins, total gross coins earned, completed rent cycles, and the named/value-bearing Best Symbol Combo, and its restart/title controls work. [D5, V2, A3]
- **AC-12 — Visual quality at target size:** At 1280x720, no required content overlaps or clips; all symbol types remain identifiable by illustrated icon; the slot frame, UI, shops, and results share one casino/luck treatment; and primary presentation does not consist of raw shapes, plain labels, or default widgets. [V3, V4, A1, A2, A3]
- **AC-13 — Feedback completeness:** A full turn visibly demonstrates smooth reel motion, sequential reel stops, symbol activation pulses, per-cell payout labels, coin cascade/particle feedback, and interaction connectors. State-changing animations complete and leave the correct next input enabled. [A4]
