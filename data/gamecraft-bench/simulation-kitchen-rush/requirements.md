# Overview

Kitchen Rush is a complete 2D time-pressure cooking simulation built in Godot 4. The game presents a polished restaurant-kitchen vertical slice in which the player handles several timed customer orders at once, moves ingredients through recipe-specific station sequences, prevents food from burning, and serves completed dishes. Successful service earns coins and speed-based tips. Between shifts, the player spends those earnings on meaningful upgrades and unlocks before advancing through a campaign of at least ten increasingly demanding shifts.

The playable flow shall remain within one running application: restaurant storefront title screen, shift start, kitchen gameplay, shift summary, upgrade shop, and the next shift or a retry. The finished project shall be located at `/workspace/game/` and shall launch under Godot 4 without fatal errors.

## Game Purpose

The game shall create tension through simultaneous mental tracking and prioritization. The player must decide which order and station needs attention next while order deadlines, preparation timers, cooking timers, and burn risk compete for attention. Added capacity and unlocked recipes shall increase both the player's capabilities and the complexity of later service.

The experience shall communicate all actionable state visually: what each customer ordered, which ordered recipe steps remain, what each station contains and is doing, when food is nearly overcooked, what was gained or lost, and how the player's shift performance affected progression.

# Functional Requirements

## Application states and flow

- Normal startup shall display a styled title screen containing the name **Kitchen Rush**, restaurant storefront imagery, and a clearly identifiable Start control.
- Activating Start shall enter the first shift without restarting or relaunching the application.
- Each shift shall have a defined gameplay period in which orders arrive and can be completed or fail. At the end of that period, gameplay shall transition to a shift summary.
- The shift summary shall provide both Retry and Continue controls. Retry shall replay the applicable shift. Continue shall lead to the between-shift shop and then permit progression to the next shift.
- Title, kitchen, summary, shop, and subsequent-shift transitions shall preserve a coherent visual presentation and shall not expose broken, blank, or default-engine screens.

## Kitchen layout and stations

- The kitchen shall spatially present a pantry, serving window, and at least these six distinct work areas: chopping board, stove, fryer, oven, plating area, and serving window.
- The chopping board, stove, fryer, oven, and plating area shall have distinct authored artwork and distinct functional roles rather than being renamed copies of one interaction.
- Clicking a station shall select or interact with it. Ingredients shall be draggable from the pantry to a compatible station.
- Placement shall be visibly acknowledged by showing the ingredient or its current prepared form at the destination station.
- A station that is processing food shall visibly show its current state and a timer or progress indicator. Timed station processes shall advance independently so several foods can be in progress simultaneously.
- Station behavior shall reflect its role: the chopping board performs chopping preparation; the stove grills or cooks; the fryer fries and supports capacity improvement; the oven bakes; the plating area assembles and plates prepared components; and the serving window submits a plated dish against an active order.
- Incompatible ingredients, invalid recipe-step order, or unavailable station capacity shall not silently advance a recipe. The game shall retain the prior valid state and provide visible rejection feedback.

## Ingredients, recipes, and preparation

- The game shall contain at least eight distinct recipes. Recipes shall differ through ingredient combinations, station sequences, or both; they shall not differ by name alone.
- Recipes shall unlock progressively rather than all being available as order possibilities at the beginning.
- Every serveable recipe shall require multiple ordered steps across different work areas. The implemented set shall exercise chopping, cooking, assembling, plating, and serving across its recipes.
- A simple early recipe shall include lettuce that must be chopped, plated, and served in that order.
- A burger shall require chopping/preparing relevant components, grilling, assembling a bun with toppings, plating, and serving in the specified order.
- A preparation action shall advance only the matching ingredient or dish through the next valid step of its recipe. Skipping or reordering required steps shall not produce a valid completed dish.
- Ingredients, their prepared forms, and finished dishes shall remain visually distinguishable so the player can recognize recipe state without relying only on text labels.

## Orders and time pressure

- Active orders shall appear in a dedicated top-of-screen HUD region as restaurant-styled order tickets or recipe cards.
- Each active order shall identify the requested recipe, communicate its required ingredients or preparation sequence, and show an individually updating countdown timer.
- Multiple orders shall be able to remain active simultaneously, up to the current shift's configured concurrency.
- If an order's timer reaches zero before the correct dish is served, that order shall be removed or marked failed, the failed-order count shall increase, and visible negative feedback shall communicate the loss.
- A dish submitted at the serving window shall be checked against active orders. A correct dish shall complete its matching order. An incorrect dish or a dish that does not match any active order shall not complete an order and shall cause a visible reputation-loss consequence.
- Customer expectations shall become stricter in later shifts, including reduced tolerance through shorter deadlines and/or stronger performance requirements.

## Cooking, overcooking, and waste

- Cooking stations shall distinguish a processing interval, a ready interval, and an overcooked/burned state.
- After cooking completes, food shall remain collectible for a limited ready interval. If left unattended beyond that interval, it shall burn.
- Burning shall make the food unusable, waste the involved ingredient or dish, and require the player to restart that preparation from valid ingredients.
- A burned item shall produce conspicuous smoke and/or fire feedback at its station. The visual warning shall persist long enough for the player to associate it with the affected station and item.
- Cooking-related animation shall include appropriate activity across the kitchen, including chopping motion, cooking bubbles or equivalent active-cooking motion, flickering fire, rising steam/smoke, and plating assembly.

## Scoring, economy, and consequences

- Completing an order shall award coins and may award a tip. The tip amount shall be based on service speed, with faster completion yielding a greater tip than slower completion of an otherwise equivalent order.
- Order completion shall trigger visible success feedback, including a celebration animation and a visible tip/coin flash when a tip is earned.
- The current shift's earned coins shall update visibly in the gameplay HUD.
- Order timeout, burned food, and incorrect service shall have distinct visible consequences. At minimum, timeouts count as failed orders, burns waste ingredients, and wrong service reduces reputation.
- Coins shall persist through the shift summary into the between-shift shop and shall be spendable on progression options.
- Purchases shall verify affordability, deduct the displayed price exactly once, remain owned after leaving the shop, and produce an observable gameplay or progression change. An unaffordable purchase shall not alter coins or ownership and shall give visible feedback.

## Shop, upgrades, and progression

- The between-shift shop shall offer at least five purchasable options in total, spanning all three categories: station improvements, new recipe unlocks, and kitchen expansions.
- Station improvements shall include a faster stove and a larger fryer. The faster stove shall measurably reduce stove processing time; the larger fryer shall measurably increase simultaneous fryer capacity.
- New-recipe purchases shall add distinct recipes to the pool of recipes that later orders may request.
- Kitchen expansions shall visibly increase or alter usable kitchen capacity or layout; they shall not be cosmetic listings with no gameplay effect.
- Shop entries shall show what is being purchased, its price, whether it is available or owned, and the functional effect of the purchase.
- The campaign shall contain at least ten playable shifts. Across the campaign, difficulty shall escalate using all of the following: more simultaneous orders, more complex or newly unlocked recipes, shorter order timers, and higher customer expectations.
- Difficulty shall not escalate solely by increasing the raw number of orders. Early shifts shall introduce simple sequences, while later shifts shall require more varied ingredients, stations, and concurrent preparation.

## Shift completion and summary

- When a shift ends, its summary shall display: orders completed, orders failed, tips earned, star rating, and total coins.
- The star rating shall be derived consistently from shift performance and shall not be a random value. Better completion/failure and service results shall not produce a worse rating than inferior results under the same shift conditions.
- Summary values shall match the completed shift's recorded outcomes and economy changes.
- Retry shall reset transient kitchen state, active orders, station processes, and that attempt's statistics while retaining the progression state intended for the start of the retried shift; it shall not duplicate earned rewards from the abandoned/completed attempt.

## HUD, feedback, and presentation

- During gameplay, active orders and their timers, station contents/process states, and current coins shall occupy readable, non-overlapping regions at the target window size.
- The player shall be able to determine what to prepare, how much order time remains, which station processes are active or ready, and whether a station is burning from the visible interface.
- All primary game elements—including title screen, kitchen, stations, pantry ingredients, prepared dishes, order tickets, HUD, summary, and shop—shall follow one coherent restaurant-themed palette and illustration or pixel-art style.
- Cooking stations, ingredients, prepared dishes, equipment, and order tickets shall use authored sprites or illustrated assets with materially distinct designs. Primary gameplay elements shall not be represented solely by untextured geometric shapes, solid-color rectangles, text labels, or raw Godot controls.
- UI panels and controls shall be themed as restaurant elements such as chalkboard menus, recipe cards, or styled order tickets. Interactive controls shall remain visually identifiable in normal, hover/focus, pressed, disabled, available, and owned states as applicable.
- Animation shall make simultaneous activity legible and shall include chopping, active cooking, fire, steam/smoke, plating assembly, and order-completion celebration. Effects shall not obscure order timers or required controls.

## Boundary and consistency rules

- A single ingredient or dish instance shall not occupy two stations or satisfy two orders simultaneously.
- A completed order shall award its coins and tip once only and shall be removed from the active-order set.
- A timed-out order shall not later be completable or award rewards.
- A burned item shall not be usable for assembly, plating, or service.
- Station capacity shall never be exceeded; capacity upgrades shall take effect predictably for subsequent placements.
- The game shall remain playable when several station and order timers update concurrently, with each timer affecting only its associated order or item.

# Acceptance Criteria

- **BUILD — Launchability:** Running `godot --headless --path /workspace/game --quit-after 5` exits with code 0 and reports no fatal errors.
- **M1 — Interactive timed stations:** In a playable shift, the player can drag an ingredient from the pantry, place it through a station interaction, initiate processing, see the ingredient on the station, and observe a visible timer/progress indicator in an authored visual context.
- **M2 — Timed orders and failure:** At least one order ticket visibly names/shows its recipe and counts down. Allowing it to expire removes or fails it, increments the failed count, and displays negative feedback.
- **M3 — Ordered multi-station recipe:** A recipe cannot be validly served until its required chop/cook/assemble/plate sequence has been performed in order across the applicable work areas; attempting to skip a step does not complete it.
- **M4 — Burning:** Leaving cooked food past its ready interval changes it to unusable burned waste and visibly produces smoke and/or fire, while other timers continue running.
- **M5 — Earn-and-spend economy:** Completing the same type of order faster can yield a larger tip; coins visibly increase, carry into the shop, and can be spent on an option that creates an observable effect.
- **D1 — Station breadth:** The kitchen visibly contains at least the chopping board, stove, fryer, oven, and plating area, each with distinct authored art and role-specific behavior.
- **D2 — Recipe breadth:** At least eight named, visually distinguishable recipes exist, use genuinely different ingredient/station sequences, and enter the possible-order pool progressively.
- **D3 — Upgrade breadth:** The shop exposes at least five functional options across station upgrades, recipe unlocks, and expansions, including a demonstrably faster stove and larger-capacity fryer.
- **D4 — Campaign depth:** At least ten shifts can be progressed through, and comparison of early and late shift configurations demonstrates increased concurrency, recipe complexity/variety, shorter timers, and stricter expectations.
- **D5 — Shift summary:** A finished shift opens a styled summary showing completed orders, failed orders, tips, star rating, and total coins, with working Retry and Continue controls.
- **V1 — Title screen:** Normal startup presents styled Kitchen Rush branding, restaurant storefront imagery, and a working Start control rather than entering gameplay directly.
- **V2 — Complete flow:** Without restarting the executable, the player can traverse title, shift gameplay, summary, shop, and a following shift; each transition renders a complete themed screen.
- **V3 — Readable HUD:** At the target window size, order recipes/timers, station states, and coins are simultaneously readable, do not overlap, and provide enough information to choose the next action.
- **V4 — Action feedback:** A play session visibly demonstrates ingredient placement, cooking progress, burn smoke/fire, order-success animation, and a tip/coin flash.
- **A1 — Coherent art direction:** Title, kitchen, food, stations, orders, HUD, summary, and shop share a consistent restaurant palette and authored illustration or pixel-art style, with no mismatched placeholder treatment dominating the presentation.
- **A2 — Authored game art:** Stations, ingredients, prepared food, equipment, and tickets have distinct real sprite/illustrated assets and are not primarily unstyled rectangles, programmatic shapes, color swaps, or text-only stand-ins.
- **A3 — Kitchen animation:** Gameplay visibly includes multiple appropriate animation types: chopping motion, active cooking/bubbles, flickering fire, rising steam or smoke, plating assembly, and order-completion celebration.
- **A4 — Themed UI:** HUD panels, tickets, menus, summary, shop, and controls consistently use restaurant-themed widgets and authored visual assets rather than raw default Godot Label/Button presentation.
