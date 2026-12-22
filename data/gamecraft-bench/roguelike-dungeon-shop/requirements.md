# Overview

Dungeon Shop is a complete, playable shopkeeper roguelike vertical slice for Godot 4. A run alternates between managing a fantasy item shop, exploring a procedural side-scrolling dungeon for stock, and purchasing upgrades. The central decision is item pricing: the player must balance sale probability against profit while responding to customers with different budgets and preferences. Thieves create an active shop-defense challenge, and dungeon combat makes unsold inventory relevant outside the shop.

The game shall present a continuous multi-day run with persistent gold, inventory, upgrades, and run statistics. A run ends when the player reaches the displayed target gold amount or becomes bankrupt by having neither gold nor stock. The game shall be polished enough to function as a shippable micro-game rather than a disconnected mechanics prototype.

## Game Purpose

The player shall build a thriving dungeon shop by acquiring loot, stocking and pricing merchandise, completing profitable sales, preventing theft, and investing gold in improvements. Success requires learning the relationship among an item's value, its asking price, customer budgets, and customer preferences while also performing effectively in the dungeon. The intended experience combines economic decisions, real-time shop defense, simple side-scrolling combat, progression across multiple days, and a clearly communicated win-or-loss outcome.

# Functional Requirements

## 1. Application and Run Flow

- **FR-1.1:** The project shall run in Godot 4 and launch successfully both normally and with `godot --headless --path /workspace/game --quit-after 5`, without fatal errors.
- **FR-1.2:** On launch, the game shall show a styled title screen rather than entering gameplay immediately.
- **FR-1.3:** The title screen shall depict a cozy fantasy shop interior with a sword and other merchandise on display and shall provide an explicit control to start a run.
- **FR-1.4:** Starting a run shall initialize Day 1 with basic starter inventory, an initial gold balance, zeroed run statistics, and no inherited state from a prior completed run.
- **FR-1.5:** A nonterminal day shall follow this connected sequence without restarting the application: shop phase, dungeon phase, between-day upgrade screen, then the next shop day.
- **FR-1.6:** Gold, inventory, purchased upgrades, current day, and cumulative run statistics shall persist across phase transitions.
- **FR-1.7:** The current phase and the controls needed to proceed or act in that phase shall be visually clear.

## 2. Shop Stocking and Pricing

- **FR-2.1:** The shop phase shall display the player's inventory and one or more shelf display positions.
- **FR-2.2:** The player shall be able to drag an inventory item onto an available shelf position. A successful drop shall remove the item from unstaged inventory and visibly place it on that shelf; an invalid drop shall leave the item in its prior location.
- **FR-2.3:** Shelf capacity shall be enforced. The player shall not be able to place an item into an occupied position or exceed the capacity provided by current upgrades.
- **FR-2.4:** The player shall be able to select a displayed item and set its asking price using a styled slider or equivalent numeric input.
- **FR-2.5:** The selected item's asking price shall be visible while editing and remain visible or readily inspectable while customers browse.
- **FR-2.6:** Price input shall have an explicit valid minimum and maximum, shall not allow negative prices, and shall update the item's stored asking price deterministically.
- **FR-2.7:** Every item instance shall have at least an item type, quality tier, base value, customer appeal data, and current asking price.
- **FR-2.8:** The game shall contain at least eight mechanically distinct item types across fantasy categories such as swords, shields, potions, armor, rings, and scrolls. Types shall differ in base value and/or appeal to customer preferences rather than being label-only duplicates.
- **FR-2.9:** Items shall have visible quality tiers. Quality shall affect value and/or customer appeal, and higher-quality dungeon loot shall provide a meaningful economic advantage.

## 3. Customers and Sales

- **FR-3.1:** During an active shop phase, adventurer customers shall enter, walk to merchandise, browse, evaluate an item, and then buy it or leave without buying it.
- **FR-3.2:** Each non-thief customer shall visibly expose a budget indicator and an item preference indicator before or while evaluating merchandise.
- **FR-3.3:** The game shall provide at least four distinct customer types: bargain hunters, collectors, warriors, and mages. Each type shall have different budget tendencies, item preferences, and purchasing behavior.
- **FR-3.4:** Customer types shall be visually distinguishable through authored character art, and their behaviors shall be mechanically distinguishable rather than differing only in appearance or text.
- **FR-3.5:** Customer purchasing decisions shall depend on asking price relative to the customer's visible budget and on the customer's preference for the evaluated item. They shall not be random independently of those values.
- **FR-3.6:** If an asking price exceeds what a customer is willing or able to pay, that customer shall visibly scoff or otherwise reject the offer and exit without transferring gold or removing the item.
- **FR-3.7:** Lower asking prices shall increase purchase likelihood and/or shorten purchase time, but shall yield less profit per sale. Prices near the customer's willingness to pay shall provide the intended balance between sale probability and profit.
- **FR-3.8:** On a successful purchase, the sold item shall be removed from the shelf and inventory, the asking price shall be added to the persistent gold balance, and total profit and best-single-sale statistics shall be updated.
- **FR-3.9:** A purchase shall provide immediate audiovisual or animated feedback, including a visible coin effect or equivalent themed sale feedback.
- **FR-3.10:** The distribution of customer types, budgets, or quality of clientele shall change as days advance; applicable decoration upgrades shall improve the chance of attracting better customers.

## 4. Thieves and Shop Defense

- **FR-4.1:** Some shop visitors shall be thieves who visibly take a displayed item and run toward the exit.
- **FR-4.2:** A theft in progress shall be clearly distinguishable from ordinary browsing through urgent movement and visual feedback.
- **FR-4.3:** The player shall be able to respond by clicking the thief or a chase control to initiate a chase/tackle attempt.
- **FR-4.4:** The player shall also be able to activate an available pre-placed trap. Trap availability and placement shall derive from purchased security upgrades.
- **FR-4.5:** Successfully tackling or trapping a thief before the thief reaches the exit shall count the thief as caught and shall prevent permanent loss of the stolen item.
- **FR-4.6:** If the thief reaches the exit uncaught, the stolen item shall be permanently removed from the player's inventory without payment.
- **FR-4.7:** Trap activation shall have visible animated feedback, and a successful catch shall have distinct feedback from a successful escape.
- **FR-4.8:** The cumulative thieves-caught statistic shall persist for the run and increase exactly once per successfully stopped thief.

## 5. Dungeon Exploration and Combat

- **FR-5.1:** After the shop phase, the player shall be able to enter a side-scrolling dungeon phase in order to acquire inventory for subsequent shop days.
- **FR-5.2:** The dungeon layout, encounter arrangement, or room sequence shall be procedurally generated for each visit; repeated visits shall not always present one fixed level.
- **FR-5.3:** The player shall have side-scrolling movement and a simple combat action capable of damaging and defeating enemies.
- **FR-5.4:** Dungeon combat shall use whatever applicable unsold inventory the player has on hand as equipment, consumables, or combat resources, making shop retention and sales decisions relevant to dungeon performance.
- **FR-5.5:** The dungeon shall include player health, damage from enemies or hazards, and a clear condition that ends the current dungeon expedition without necessarily ending the entire run.
- **FR-5.6:** The dungeon shall contain at least three mechanically or behaviorally distinct enemy types, each represented by distinct authored sprites or illustrated assets.
- **FR-5.7:** Defeated enemies, explored rooms, or dungeon pickups shall yield collectible loot with varying item types and visible quality tiers.
- **FR-5.8:** Loot collected during the dungeon shall be transferred into persistent shop inventory when the expedition ends.
- **FR-5.9:** Better dungeon performance, measured by progress, enemies defeated, and/or floors cleared, shall yield more loot and/or higher-quality loot than poor performance.
- **FR-5.10:** Dungeon difficulty shall increase on later days through stronger or more numerous enemies, harder layouts, or equivalent observable scaling.
- **FR-5.11:** The game shall track cumulative dungeon floors cleared throughout the run.
- **FR-5.12:** Movement, attacks, hits, enemy defeats, and loot collection shall have visible animation or effects; combat state changes shall not occur only as silent instantaneous value changes.

## 6. Between-Day Upgrades

- **FR-6.1:** After a dungeon expedition in a nonterminal run, the game shall show a dedicated, styled upgrade screen before the next day begins.
- **FR-6.2:** Each upgrade offer shall visibly show its name, cost, current ownership or level, and gameplay effect.
- **FR-6.3:** The game shall offer at least four mechanically distinct upgrade types: display cases, security measures, larger floor space, and decorations.
- **FR-6.4:** Display-case upgrades shall increase the number of items that can be displayed for sale.
- **FR-6.5:** Security upgrades shall add or improve usable theft defenses such as traps or alarms.
- **FR-6.6:** Floor-space upgrades shall visibly enlarge or extend the usable shop area and increase shop capacity or customer throughput.
- **FR-6.7:** Decoration upgrades shall visibly improve the shop and increase the likelihood of attracting customers with higher budgets or stronger demand for valuable items.
- **FR-6.8:** An upgrade purchase shall succeed only when the player has at least its stated cost. A successful purchase shall deduct that cost exactly once and apply the effect persistently; an unaffordable purchase shall leave state unchanged and show clear feedback.
- **FR-6.9:** The player shall be able to leave the upgrade screen and begin the next day without purchasing an upgrade.

## 7. Victory, Bankruptcy, and Results

- **FR-7.1:** The game shall display a fixed target gold amount for the current run.
- **FR-7.2:** The run shall end in victory as soon as the persistent gold balance reaches or exceeds the target gold amount.
- **FR-7.3:** The run shall end in bankruptcy when the player has no gold and no stock remaining, including both displayed and unstaged inventory, and therefore cannot continue trading or restocking through available means.
- **FR-7.4:** Victory and bankruptcy shall lead to visually distinct result presentations that explicitly identify the outcome.
- **FR-7.5:** Every result screen shall show days survived, total profit, thieves caught, best single sale, and dungeon floors cleared.
- **FR-7.6:** Result values shall reflect the completed run: days survived shall count reached/completed shop days consistently; total profit shall accumulate proceeds from successful sales; best single sale shall be the highest individual sale price; and the remaining counters shall follow their definitions above.
- **FR-7.7:** The results screen shall provide a clear way to start a fresh run or return to the title screen.

## 8. HUD, Visual Presentation, and Feedback

- **FR-8.1:** At 1280×720, the complete active interface shall fit on screen without clipping essential controls or information.
- **FR-8.2:** During the shop phase, the HUD shall clearly show current day, gold balance, target gold, player inventory, displayed item prices, and each active customer's budget and preference.
- **FR-8.3:** During the dungeon phase, the HUD shall clearly show player health and loot collected during the current expedition.
- **FR-8.4:** Items, customers, prices, shelves, doors/exits, traps, and interactive controls shall be visually distinguishable from one another and from the background at 1280×720.
- **FR-8.5:** The title, shop, dungeon, customer art, item art, HUD, upgrade screen, and results screens shall share a coherent fantasy shopkeeper art direction and warm palette.
- **FR-8.6:** Items shall use distinct authored illustrated or pixel-art sprites; customer and enemy types shall use distinct character sprites; and shop and dungeon environments shall use authored sprite, tile, or illustrated assets.
- **FR-8.7:** Programmatic shapes, solid-color fills, text labels, and default Godot widgets shall not serve as the primary visual representation of items, characters, environments, or core UI.
- **FR-8.8:** Price controls, gold displays, customer panels, inventory, upgrade offers, phase controls, and results panels shall use consistent themed UI chrome rather than raw default Godot styling.
- **FR-8.9:** Customers shall visibly animate while walking and browsing; thieves shall animate with greater urgency while escaping; purchases, traps, and dungeon combat shall provide readable visual effects.
- **FR-8.10:** Important state changes—including rejected prices, completed sales, failed purchases, caught thieves, escaped thieves, damage, loot pickup, upgrade purchase, victory, and bankruptcy—shall provide immediate visible feedback.

## 9. State Integrity and Boundary Behavior

- **FR-9.1:** A single item instance shall never simultaneously occupy unstaged inventory, a shelf, a customer's possession, and dungeon loot; transfers shall remove it from its prior state before adding it to its new state.
- **FR-9.2:** Gold shall never become negative. Any action whose cost exceeds available gold shall be rejected without partial application.
- **FR-9.3:** A sold or successfully stolen item shall not be available for a second sale, use, or theft.
- **FR-9.4:** Shop interactions shall be disabled or safely ignored once their phase ends, and dungeon inputs shall not mutate shop state except through defined inventory/equipment and loot transfers.
- **FR-9.5:** Terminal conditions shall take precedence over starting another phase. Once victory or bankruptcy is reached, the game shall show the corresponding results screen and shall not advance to another day.
- **FR-9.6:** If no item is displayed or no customer can make a purchase, the player shall retain a clear method of ending or advancing the shop phase so the game cannot become stuck.

# Acceptance Criteria

- **AC-1 (BUILD; FR-1.1):** Running `godot --headless --path /workspace/game --quit-after 5` exits with code 0 and reports no fatal error.
- **AC-2 (V1; FR-1.2–FR-1.4, FR-8.5–FR-8.8):** Launching the game shows a styled cozy fantasy-shop title scene with a displayed sword and a working start control; starting creates Day 1 with starter stock.
- **AC-3 (V2; FR-1.5–FR-1.7):** In one uninterrupted run, a tester can progress from title to shop, dungeon, upgrade screen, and the next shop day, with day and persistent state retained.
- **AC-4 (M1; FR-2.1–FR-2.7):** A tester can drag inventory onto valid shelves, cannot exceed capacity, can set an asking price through a styled control, and observes customers use that price when deciding whether to buy.
- **AC-5 (M2; FR-3.1–FR-3.7):** Customers visibly show budgets and preferences; an unaffordable/overpriced offer produces a visible rejection and exit, while a sufficiently attractive price produces a sale. Lower pricing improves sale speed or likelihood but produces less profit.
- **AC-6 (M3; FR-4.1–FR-4.8):** A thief can take an item and run. Clicking to chase/tackle or activating an available trap can stop the thief and preserve the item; allowing the thief to exit permanently removes it. Catch feedback and the thieves-caught counter are observable.
- **AC-7 (M4; FR-5.1–FR-5.12):** The player can traverse and fight in a procedurally varied side-scrolling dungeon, collect loot, and see that loot in shop inventory afterward. Greater dungeon progress produces better quantity or quality of stock.
- **AC-8 (M5; FR-7.1–FR-7.7):** Reaching the displayed gold target produces a victory result, while reaching zero gold with zero stock produces a distinct bankruptcy result. Gold remains consistent across shop and dungeon transitions.
- **AC-9 (D1; FR-2.7–FR-2.9, FR-8.6):** At least eight item types are available. They have differing values/appeal, visible quality tiers, and genuinely distinct authored sprites rather than only text or color variations.
- **AC-10 (D2; FR-3.2–FR-3.4, FR-3.10):** Bargain hunter, collector, warrior, and mage customers can each be encountered and demonstrate differing budgets, preferences, behavior, and authored character art; the customer mix changes on later days.
- **AC-11 (D3; FR-6.1–FR-6.9):** Between days, the tester can inspect and purchase display-case, security, floor-space, and decoration upgrades. Each has a distinct visible and mechanical effect, persists into following days, and correctly enforces its gold cost.
- **AC-12 (D4; FR-5.2, FR-5.6–FR-5.10):** Multiple dungeon visits demonstrate procedural variation, at least three distinct enemy types, varied-quality loot, and an observable increase in difficulty on later days.
- **AC-13 (D5; FR-7.4–FR-7.7):** At either terminal outcome, the results screen accurately shows days survived, total profit, thieves caught, best single sale, and dungeon floors cleared.
- **AC-14 (V3; FR-8.2–FR-8.3):** Shop gameplay simultaneously exposes gold, prices, inventory, customer budgets, and preferences; dungeon gameplay exposes health and expedition loot.
- **AC-15 (V4; FR-8.1, FR-8.4):** At 1280×720, all required gameplay information is readable and items, customers, shelving, traps, prices, and the shop layout remain clearly distinguishable without essential content being clipped.
- **AC-16 (A1–A3; FR-8.5–FR-8.8):** All screens use a consistent warm fantasy-shop visual language, distinct authored item/character/environment assets, and styled HUD and controls. Default widgets, plain labels, and untextured geometric shapes do not dominate the presentation.
- **AC-17 (A4; FR-3.9, FR-4.2, FR-4.7, FR-5.12, FR-8.9–FR-8.10):** Walking/browsing, coin-sale feedback, urgent thief escape, trap activation, and combat are visibly animated, and all major success/failure events provide immediate readable feedback.
- **AC-18 (FR-9.1–FR-9.6):** Repeated sales, thefts, unaffordable purchases, invalid shelf drops, empty-shop progression, and phase transitions do not duplicate items, create negative gold, accept stale inputs, bypass terminal results, or leave the game unable to progress.
