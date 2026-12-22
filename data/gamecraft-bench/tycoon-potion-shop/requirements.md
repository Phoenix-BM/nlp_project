# Overview

Potion Shop is a complete, playable Godot 4 management micro-game set in a cozy fantasy apothecary. The player opens the shop, brews recipe-based potions from finite ingredients, stocks and prices those potions, serves customers with visible ailments, and reinvests sales revenue in supplies, recipes, and permanent shop upgrades. The game must launch as a Godot project from `/workspace/game/` with no fatal errors.

The primary progression loop is: title screen → shop day → day-end summary → next day. Each day has morning brewing, afternoon selling, and evening restocking phases. Gold, reputation, inventories, known recipes, upgrades, and the number of days operated persist between days. Every seventh completed day ends with a styled weekly results screen before the next day begins.

## Game Purpose

The player must balance production, inventory, pricing, and customer satisfaction. Brewing consumes ingredients, popular stock can sell out, expensive prices improve profit per sale but discourage customers, and empty shelves or unmet needs damage reputation. The intended experience is a polished, readable vertical slice in which every major management choice produces immediate visual feedback and a measurable effect on later sales, traffic, or capacity.

# Functional Requirements

## 1. Screens, progression, and game state

- **FR-1.1 (M5):** The title screen shall identify the game as “Potion Shop” and provide an action that starts a new game and opens Day 1.
- **FR-1.2 (M5):** A shop day shall advance through three visibly identified phases in order: Morning/Brewing, Afternoon/Selling, and Evening/Restocking. The player shall have an explicit control to advance out of each phase.
- **FR-1.3 (M5):** Morning shall allow cauldron brewing and stock/pricing preparation; Afternoon shall run customer arrivals, browsing, purchases, and departures; Evening shall expose supplier, upgrade, and recipe-book purchasing. Features may remain inspectable outside their primary phase, but phase-specific transactions shall follow this schedule.
- **FR-1.4 (M5):** Completing Evening shall display a day-end summary containing at least the day number, sales revenue, supply/upgrade/book expenses, customers served, unhappy customers, and reputation change. Continuing shall preserve progression and start the next numbered day.
- **FR-1.5 (M5):** Completing each seventh day shall display a distinct, styled weekly results screen with the week number and aggregated statistics for that week, including revenue, expenses or profit, customers served, unhappy customers, and reputation change. The player can continue into the next day.
- **FR-1.6 (M5, V1):** The persistent game state shall include gold, reputation, current day, current phase/time, ingredient quantities, potion quantities, potion prices, recipe knowledge, purchased upgrades, and weekly statistics.
- **FR-1.7 (M5):** Reputation shall increase after satisfied purchases and decrease when customers leave because the required potion is unavailable, the offered potion is wrong, or its price is unacceptable. Reputation shall have an observable influence on later foot traffic: higher reputation produces more customer opportunities than lower reputation under otherwise equal conditions.
- **FR-1.8:** The game shall provide a clear way to begin again after a completed run or from the title screen; restarting shall reset all progression to the defined starting state.

## 2. Shop view and HUD

- **FR-2.1 (V2):** The main shop view shall simultaneously and clearly depict a cauldron, potion shelves, an ingredient cabinet, a customer counter/queue area, and any present customers. These interaction areas shall be spatially distinct and shall not obscure one another.
- **FR-2.2 (V1):** A readable, non-overlapping HUD shall continuously show gold, reputation, current day and phase/time, ingredient inventory, and potion/shelf inventory. Inventory may use expandable panels, but all categories must be reachable without leaving the shop day.
- **FR-2.3 (M1, M3):** The shelf interface shall identify every stocked potion, its quantity, and its current price, and shall provide controls to change that price before or during selling.
- **FR-2.4 (M2, D3):** Each active customer shall have a visible ailment icon or symptom indicator, plus enough visual feedback to distinguish arrival, browsing/queuing, purchase, and unhappy departure states.
- **FR-2.5 (V3):** State-changing actions shall immediately update the relevant quantities, gold, reputation, price labels, and summaries; no action may rely solely on hidden state.

## 3. Ingredients, recipes, and brewing

- **FR-3.1 (D2):** The game shall contain at least five ingredient types. Each shall have a unique name, an authored and recognizable sprite (for example a herb, crystal, or mushroom), a purchase cost, and use in at least one recipe.
- **FR-3.2 (D2, M4):** Ingredient supply tiers shall differ: at least one ingredient shall be common/cheap and at least one shall be rare/more expensive. Ingredient inventory shall be finite and displayed as integer quantities.
- **FR-3.3 (D1):** The game shall contain at least four potion types covering healing, curing, buffing, and antidote functions. Each type shall have a distinct name, authored vial sprite, ingredient recipe, base value, and matching customer demand/ailment.
- **FR-3.4 (M1):** Interacting with the cauldron shall open a brewing interface where the player selects ingredients from the cabinet and explicitly combines them. A combination attempt shall never create a potion without the required available ingredients.
- **FR-3.5 (M1):** Every known recipe shall display its exact required ingredient types and quantities. A successful known-recipe brew shall consume those quantities and add the resulting potion to shelf inventory.
- **FR-3.6:** Every brewed potion shall have a visible quality level. Quality shall be calculated from ingredient freshness and whether the correct procedure/recipe was followed, and it shall affect at least sale value or customer satisfaction. The brewing result shall state the resulting potion and quality.
- **FR-3.7 (V3, A5):** Combining ingredients shall trigger a visible cauldron brewing sequence (including bubbles or motion) followed by potion-creation feedback; the new potion shall visibly appear in shelf inventory.
- **FR-3.8 (D5):** Not all recipes shall be known at game start. The player shall be able to select and combine ingredients without choosing a known recipe. A valid undiscovered combination shall unlock its recipe and add its potion; an invalid combination shall consume the committed ingredients and provide clear failed-experiment feedback.
- **FR-3.9 (D5):** Evening recipe books shall unlock at least one otherwise unknown advanced recipe in exchange for gold. Both experimentation and book purchases shall visibly grow a persistent recipe collection.

## 4. Customers, demand, sales, and pricing

- **FR-4.1 (D3):** At least three customer archetypes shall exist, including representations of the described coughing knight, cursed merchant, and poisoned child. They shall use visibly different authored character art and differ in ailment/needed potion, budget, and patience.
- **FR-4.2 (M2):** During Afternoon, customers shall visibly enter, approach/browse the shelves or queue at the counter, evaluate stock and price, then visibly purchase or depart unhappy.
- **FR-4.3 (M2):** A customer who finds an in-stock potion matching their ailment and accepts its price shall buy one unit. The transaction shall remove one potion, add its sale price to gold, and apply satisfied-customer reputation feedback.
- **FR-4.4 (M2):** A customer who cannot obtain an acceptable matching potion because it is absent, sold out, wrong, or over budget shall leave without paying and apply unhappy-customer/review feedback that reduces reputation.
- **FR-4.5 (M3):** The player shall be able to assign different prices to different potion types. A higher price shall yield more gold per completed sale but reduce the probability or number of customers willing to buy; a lower price shall increase affordability and customer attraction/sales volume. Price effects must be observable within customer decisions and daily results.
- **FR-4.6 (M3):** Customer budget shall be evaluated against the matching potion’s current price. Customer patience shall govern how long they wait/browse before leaving, with at least two observably different patience levels across archetypes.
- **FR-4.7:** Customer demand shall cover all four potion functions over play. Demand selection may be weighted by archetype/day, but no required potion category may be permanently unreachable.
- **FR-4.8 (V3):** Successful purchases shall show visible positive feedback and the gold/stock change; rejected, mismatched, and out-of-stock visits shall show visible disappointment and the reputation consequence.

## 5. Economy, supplier, and upgrades

- **FR-5.1 (M4):** Brewing shall permanently deduct selected ingredients. The game shall not grant infinite ingredients or silently refill them between phases or days.
- **FR-5.2 (M4):** The Evening supplier menu shall list ingredients, per-unit or bundle costs, and quantities to be received. A completed purchase shall deduct gold and immediately add the stated inventory quantity with visible restock feedback.
- **FR-5.3 (M4):** A supplier purchase shall be disabled or rejected without state changes when the player lacks sufficient gold.
- **FR-5.4 (D4):** At least four purchasable upgrades shall exist: larger shelves, faster cauldron, ingredient garden, and better decor. At least three must be attainable during normal progression.
- **FR-5.5 (D4):** Each upgrade shall cost gold, persist after purchase, have distinct authored icon/art or a visible shop alteration, and provide an explicit mechanical benefit: larger shelves increase potion capacity; faster cauldron reduces brewing time; the ingredient garden supplies ingredients or reduces restock pressure; better decor improves customer attraction, patience, satisfaction, or reputation gain.
- **FR-5.6:** Purchases that exceed capacity, repeat a non-repeatable upgrade, or exceed available gold shall be prevented with a visible explanation and no partial deduction.
- **FR-5.7:** Empty shelf space shall constrain available sales and shall be visually apparent. Customers whose required stock is empty shall produce the unhappy outcome in FR-4.4.

## 6. Presentation, art, animation, and feedback

- **FR-6.1 (A1):** All shop, character, inventory, potion, ingredient, and interface art shall use one coherent cozy-magical apothecary style with warm, rich tones. The shipped presentation shall not resemble default Godot controls or a collection of unrelated styles.
- **FR-6.2 (A2, D1, D2):** Potions and ingredients shall use real authored illustrated or pixel-art sprites with different silhouettes/details, not plain geometric shapes, text-only representations, or color swaps as the sole distinction.
- **FR-6.3 (A3):** The shop shall use an authored interior/background featuring wooden surfaces or shelving, hanging herbs or equivalent apothecary clutter, atmospheric lighting, and a detailed illustrated cauldron; it shall not be a flat solid-color room.
- **FR-6.4 (A4):** UI controls shall be themed as part of the shop. Recipe cards shall use illustrated parchment frames, price labels shall resemble handwritten tags, and supplier/upgrade/menu surfaces shall use wooden-shelf or compatible magical-shop framing.
- **FR-6.5 (A5):** The shop shall remain visibly animated: the cauldron bubbles, shelf potions glow, customers walk and browse, ingredients sparkle, and at least one ambient effect such as floating magical particles or flickering candles is present.
- **FR-6.6 (V3):** Brewing, purchases, failed purchases, restocking, price changes, recipe unlocks, upgrade purchases, phase changes, and day/week completion shall each provide visible, contextual feedback that identifies the result.
- **FR-6.7:** Text and icons shall remain legible at the project’s intended window size. Important HUD regions, menus, customer indicators, and interaction targets shall not overlap or clip during ordinary play.

# Acceptance Criteria

- **AC-1 (BUILD):** Running `godot --headless --path /workspace/game --quit-after 5` exits with status 0 and reports no fatal error.
- **AC-2 (M1, D1, D2, V3):** From a new game, a tester can inspect a known recipe, select its listed ingredients, combine them at the animated cauldron, observe the ingredients decrease, and observe a visually distinct potion and quality result added to the shelf.
- **AC-3 (M2, D3):** During Afternoon, a visibly distinct customer arrives with an ailment indicator, browses/queues, buys an affordable matching stocked potion, decreases that stock by one, and increases gold; a customer with no acceptable match visibly leaves unhappy and reduces reputation.
- **AC-4 (M3):** A tester can change a potion’s displayed price and see the new label immediately. Across customer attempts, raising it increases revenue per successful sale while causing more budget rejections/fewer sales, and lowering it permits more customers to buy.
- **AC-5 (M4):** Repeated brewing can exhaust an ingredient. The tester can purchase that ingredient through the supplier for a displayed nonzero cost, observe gold decrease and inventory increase, and cannot complete the purchase without enough gold.
- **AC-6 (M5):** A tester can traverse title → Morning → Afternoon → Evening → day-end summary → next day without a dead end; reputation and economic state persist. Completing Day 7 shows a weekly results screen with aggregated shop statistics.
- **AC-7 (D1):** At least four usable potion types—healing, curing, buffing, and antidote—have different recipes, authored sprites, and corresponding customer needs.
- **AC-8 (D2):** At least five ingredients have different authored sprites and recipe uses, with visibly stated or economically evident common/cheap and rare/expensive tiers.
- **AC-9 (D3):** At least three customer archetypes have distinct appearances, ailments, budgets, and patience values; the coughing knight, cursed merchant, and poisoned child are recognizable in play.
- **AC-10 (D4):** The upgrade menu offers larger shelves, faster cauldron, ingredient garden, and better decor. Buying each deducts gold and produces its stated persistent capacity/efficiency/customer benefit and visible presentation change or distinct authored indicator.
- **AC-11 (D5):** At least one recipe begins locked and can be permanently unlocked by a valid experimental combination, while at least one advanced recipe can be unlocked by buying a recipe book; the known-recipe collection visibly updates.
- **AC-12 (V1, V2):** At the intended resolution, the shop areas and customers are all identifiable, while gold, reputation, day/phase, ingredients, and potion stock remain readable in separate non-overlapping HUD regions.
- **AC-13 (A1–A4):** Visual inspection confirms cohesive authored apothecary art: an illustrated interior and cauldron, recognizable potion/ingredient/customer sprites, and themed parchment, handwritten-tag, and wooden menu treatments. Default Godot styling and plain shapes are not the principal presentation.
- **AC-14 (A5, V3):** During a normal day, the tester can observe cauldron bubbles, glowing shelf potions, walking/browsing customers, ingredient sparkle, an ambient magical effect, and clear feedback for brewing, selling/failure, restocking, and repricing.
- **AC-15:** All required controls provide an observable response; invalid or unaffordable actions preserve existing state and explain why they failed; inventories never become negative and gold cannot be spent below zero.
