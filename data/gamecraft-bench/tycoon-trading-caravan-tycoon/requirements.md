# Overview

**Product:** *Tycoon: Trading Caravan*  
**Engine and target:** Godot 4, implemented as a complete, launchable micro-game at `/workspace/game/`. The project must launch successfully with `godot --headless --path /workspace/game --quit-after 5`, exit with code 0, and produce no fatal errors.

The game is a route-planning and market-trading tycoon in which the player commands a merchant caravan. The player studies town prices, buys cargo, chooses between routes with different costs and hazards, experiences state-changing events in transit, sells at the destination, and reinvests earnings in caravan upgrades. Markets evolve as time passes, while unlocks expand the trading network and available opportunities.

The experience must be presented as a polished parchment-and-ink merchant strategy game rather than as a spreadsheet, bare graph, prototype, or collection of default controls. All primary game systems must form one uninterrupted, repeatable loop from title screen through either success or bankruptcy.

## Game Purpose

The player's goal is to grow a lone wagon into a profitable trading operation and reach the displayed profit milestone before debt and failed contracts cause bankruptcy. The central decision is a calculated gamble: match cargo bought cheaply to a town where it is valuable, then select a route whose time, expense, and danger fit the expected return and the caravan's capabilities.

The intended play experience is:

- inspect an authored geographic map and compare town markets;
- load a limited cargo hold while balancing cost, value, weight, perishability, and risk;
- compare genuinely different paths to a selected destination;
- commit to travel and watch the caravan progress while events change money, cargo, time, or risk;
- trade and upgrade after arrival, then repeat with shifting markets and newly unlocked content;
- reach a clearly communicated success or bankruptcy result without needing to restart the application.

# Functional Requirements

## 1. Game States and Continuous Loop

- **FR-1.1 — Title state:** On launch, display a themed title screen identifying *Tycoon: Trading Caravan* and an obvious control that starts a new run.
- **FR-1.2 — New-run state:** Starting a run initializes the caravan at a visible starting town with starting money, an empty or explicitly shown initial cargo hold, a capacity limit, game time, the profit target, and any active contracts shown in the ledger/HUD.
- **FR-1.3 — Town phase:** While at a town, the player can inspect and use the local market, inspect upgrades and contracts, study the map, select an available destination and route, and commit to departure.
- **FR-1.4 — Travel phase:** Committing to a route leaves the town phase, advances the caravan visibly along that selected route, resolves travel cost and elapsed time, presents any travel events before arrival, and then places the caravan at the selected destination.
- **FR-1.5 — Repeatable loop:** Arrival opens the destination's town phase with its actual local prices and updated player state. The player can sell, buy, upgrade, and depart again without resetting the run.
- **FR-1.6 — Success:** When the run's displayed profit milestone is reached, show a success result screen that summarizes the outcome and provides an obvious way to return to the title screen or begin another run without restarting the application.
- **FR-1.7 — Bankruptcy:** Define and display the bankruptcy threshold in the game. Reaching it through debt and/or failed contracts shows a bankruptcy result screen with an outcome summary and the same clear navigation options as the success screen.
- **FR-1.8 — Transition safety:** Controls unavailable in the current state must be hidden or disabled. Every state must offer an obvious valid next action; the player must never become trapped between market, route planning, travel, arrival, or result states.

## 2. Map and Route Planning

- **FR-2.1 — Trade network:** Provide at least four named towns. Each town must occupy a distinct, readable location on the map and have a visually distinct authored marker, crest, or town illustration.
- **FR-2.2 — Geographic presentation:** The map must depict terrain and roads as a place, using authored visual assets such as illustrated terrain, town art, road textures, landmarks, or equivalent details. It must not be only a table, bare graph, generic dots, or untextured geometric shapes.
- **FR-2.3 — Current position:** A distinct caravan marker must always identify the caravan's current town or its current position during travel.
- **FR-2.4 — Destinations:** From a town, clearly identify which towns can currently be reached. Locked towns or routes must be visibly distinguished from available ones and, when selected or inspected, communicate their unlock condition.
- **FR-2.5 — Route comparison:** Before departure, let the player choose a destination and compare at least two path options for applicable journeys. Each displayed route option must identify its distance or travel time, monetary/feed/toll cost, hazard level, and any relevant special condition or expected-profit information.
- **FR-2.6 — Consequential routes:** Alternative paths must differ mechanically. At least one comparison must present a safer route that costs more or takes longer and a shorter/faster route with greater hazard exposure. The chosen path must control its charged cost, elapsed time, movement path, and eligible or weighted travel events.
- **FR-2.7 — Selection feedback:** Selecting a destination and route must highlight the corresponding town and path on the map. Committing must require a deliberate departure action and use the currently highlighted path.
- **FR-2.8 — Readability:** At 1280×720, town locations, roads, the caravan, selectable destinations, route highlights, and route statistics must remain visible and non-overlapping enough to interpret at a glance.

## 3. Markets, Goods, and Cargo

- **FR-3.1 — Goods catalogue:** Provide at least five tradeable goods. Goods must have distinct names, authored icons or illustrated tokens with recognizable silhouettes, and meaningful differences in price spread, capacity/weight consumption, perishability, or exposure to travel risk.
- **FR-3.2 — Distinct town economies:** Each of at least four towns must use a meaningfully different price profile. The profiles must create discoverable arbitrage opportunities rather than assigning identical or purely decorative values.
- **FR-3.3 — Market board:** The current town's market must display, for each accessible good, its icon, name, current buy price, current sell price or the clearly labeled transaction price, town demand/scarcity, quantity carried, and capacity/weight cost where relevant.
- **FR-3.4 — Economic HUD:** The town phase must visibly show current money, cargo contents and quantities, occupied and total capacity, current town, game time, the profit target/progress, and active contract status.
- **FR-3.5 — Buying:** A valid purchase immediately deducts the shown total price from money and adds the corresponding quantity to cargo, consuming capacity. The display must update immediately and provide visual transaction feedback.
- **FR-3.6 — Purchase boundaries:** Prevent a purchase when the player lacks money, capacity, access to the good, or a required upgrade. The control must be disabled or the failed attempt must explain the specific reason, and invalid transactions must not change state.
- **FR-3.7 — Selling:** A valid sale immediately removes the chosen cargo quantity and adds money using the current town's displayed sale value. The cargo, capacity, money, and profit displays must update immediately with visual transaction feedback.
- **FR-3.8 — Sale boundaries:** The player cannot sell more units than are carried. Goods unavailable for purchase locally may still be sold if the town buys them, as indicated by the market board.
- **FR-3.9 — Dynamic markets:** Transaction prices must change over game time or between visits due to an implemented demand, scarcity, seasonal, event, or player-action system. The changed numeric values must be used by subsequent purchases and sales, and the UI must identify the current condition or price trend so the change can inform decisions.
- **FR-3.10 — Perishables:** At least one good must be perishable. Travel time and/or relevant events must be able to reduce its quantity or value unless cold-storage protection applies, with the loss and cause shown to the player.

## 4. Travel and Events

- **FR-4.1 — Visible progression:** After departure, animate the caravan along the selected road or provide a clearly animated route-progress presentation. Show destination and remaining/progressing travel time while in transit.
- **FR-4.2 — Pre-arrival resolution:** Travel events must be presented and their consequences applied and shown before arrival at the destination. The player must be able to acknowledge or resolve an event without losing visibility of the affected state.
- **FR-4.3 — Event variety:** Implement at least four mechanically distinct event types selected from bandits, storms/weather, toll gates, breakdowns, merchant encounters, spoilage, or shortcuts.
- **FR-4.4 — Distinct consequences:** The event set must include different effects across cargo, money, time, and/or route risk. Renamed events with the same effect do not count as distinct. Examples consistent with the intended design include cargo theft, a time delay, a coin payment, cargo spoilage, a side trade, or a risky time-saving shortcut.
- **FR-4.5 — Route influence:** Event likelihood or eligibility must depend on the committed route's hazard profile or stated special conditions; route choice must therefore alter travel outcomes.
- **FR-4.6 — Event visibility:** Each event must use a themed, visually distinct illustrated card or popup that states what happened, shows its consequence numerically, and causes the relevant HUD, cargo, clock, risk, or map display to update visibly.
- **FR-4.7 — Player decisions:** Where an event offers a choice, show the available actions and their known immediate costs or risks before selection, accept exactly one resolution, and prevent travel from continuing until it is resolved.
- **FR-4.8 — Arrival consistency:** On arrival, all route charges, elapsed time, event effects, spoilage, and mitigations must remain reflected in persistent run state.

## 5. Upgrades and Progression

- **FR-5.1 — Upgrade purchasing:** In a town, provide a themed upgrade interface showing each improvement's icon, name, price, gameplay effect, ownership state, and any prerequisite. A purchase deducts its price once and persists for the rest of the run.
- **FR-5.2 — Observable effects:** Include upgrades that produce observable changes in at least three of these areas: increased cargo capacity (for example extra carts), reduced hazard loss/chance (guards), protection or access for perishables (cold storage), advance hazard information (scouts), access to restricted markets/routes (permits), or reduced travel cost/time (better animals).
- **FR-5.3 — Capacity upgrades:** A purchased capacity improvement must increase the numeric capacity limit and permit cargo loads that were previously rejected.
- **FR-5.4 — Risk upgrades:** Guards, scouts, or equivalent upgrades must visibly prevent, reduce, or reveal a hazard outcome; merely changing descriptive text is insufficient.
- **FR-5.5 — Cold storage:** Cold storage must unlock at least one perishable trading opportunity or visibly prevent/reduce spoilage, and the protected state must be indicated in the cargo or event UI.
- **FR-5.6 — Upgrade boundaries:** Prevent purchases that are unaffordable, already owned where non-repeatable, or missing prerequisites. Explain the relevant condition without changing money or ownership.
- **FR-5.7 — Content unlocks:** Progression must reveal previously unavailable content as the caravan grows. Implement at least one newly appearing town and at least one additional substantive unlock such as a higher-value contract, riskier route, premium good, or advanced upgrade.
- **FR-5.8 — Unlock communication:** Show locked content and its condition where practical, announce when it becomes available, and add it to the relevant map, market, contract, or upgrade interface with visually distinct authored art.

## 6. Contracts, Profit, and Failure Pressure

- **FR-6.1 — Contracts:** Support active delivery or trading contracts and show each one's destination, required cargo or objective, reward, and deadline/failure condition. If no contract is active, the ledger must explicitly say so.
- **FR-6.2 — Contract resolution:** Completing a contract before its deadline grants the displayed reward; missing or failing it applies the displayed penalty. Both outcomes update money/profit and contract status visibly.
- **FR-6.3 — Escalation:** At least one higher-value contract must unlock through progression rather than being available at the beginning.
- **FR-6.4 — Profit tracking:** Track progress toward the success milestone using a stable, displayed definition such as net profit relative to starting capital. Purchases, sales, travel costs, event losses/gains, upgrades, and contract rewards/penalties must affect the appropriate financial totals consistently.
- **FR-6.5 — Debt pressure:** Costs and contract penalties may drive money into debt if the game allows it. The current debt and bankruptcy threshold must be visible, giving the player a chance to understand impending failure.

## 7. Visual and Interaction Presentation

- **FR-7.1 — Art direction:** Use one coherent parchment-and-ink merchant/caravan visual language across the map, towns, wagon, goods, roads, event cards, upgrades, HUD, title, and result screens, with a unified palette and consistent rendering style.
- **FR-7.2 — Authored assets:** Primary game objects and system variants must use real authored raster, vector, or pixel-art assets. Programmatic shapes, solid-color fills, raw geometry, text labels, and default Godot widgets must not serve as the sole representation of towns, routes, cargo, upgrades, events, or major panels.
- **FR-7.3 — Styled UI:** Use framed or textured panels, icon-backed readouts, themed buttons and selection states, and a custom or intentionally styled readable font for numeric displays. No primary interactive screen may expose obviously default Godot control styling.
- **FR-7.4 — Visual hierarchy:** At 1280×720, preserve readable labels and numbers, clear grouping, sufficient contrast, and separation among map, ledger/HUD, market, route choices, and overlays. Event overlays must not permanently obscure state needed to understand their consequences.
- **FR-7.5 — Action feedback:** Buying and selling must have a visible flourish in addition to number changes; route selection must animate or emphasize the path; travel must animate; events must enter and/or leave with a card/popup transition; success, failure, and unlocks must receive distinct feedback.
- **FR-7.6 — Ambient life:** Include multiple subtle ambient animations on the map, such as drifting clouds, swaying vegetation, flickering town lights/torches, dust, flags, or moving water, while keeping route and market information readable.
- **FR-7.7 — Distinct silhouettes:** Town markers/crests, goods, upgrade pieces, and event illustrations must be visually differentiable by more than a text label or simple color swap.
- **FR-7.8 — Input clarity:** Every actionable control must have a visible label or recognizable icon with state feedback for hover/focus, selection, disabled state, and activation. Required actions must not depend on undocumented keys or hidden click regions.

# Acceptance Criteria

## Build and End-to-End Flow

- **AC-BUILD:** Running `godot --headless --path /workspace/game --quit-after 5` exits with status 0 and no fatal errors.
- **AC-M5/V4:** From a fresh launch, a tester can use visible controls to go from title → town market → route selection → travel/event → destination market, sell cargo, and begin another trip. The tester can independently reach the displayed success condition and bankruptcy condition, and each result screen offers working navigation without an application restart. No transition is a dead end. Covers FR-1.1–FR-1.8.

## Core Mechanics

- **AC-M1:** In a town, the tester can see money, goods prices, demand, carried quantities, and remaining capacity. Buying an affordable, fitting unit decreases money and increases cargo/capacity use by the shown amounts; selling it at a destination does the reverse using that destination's displayed price. Invalid transactions make no state change and explain why. The mechanic is presented with authored goods art and themed UI. Covers FR-3.1–FR-3.8 and FR-7.2–FR-7.4.
- **AC-M2:** The tester can select a destination, compare routes with visible differences, highlight one, and commit to it. A safer/longer or costlier route and a faster/riskier route produce their stated differences in charge, time, movement path, and event exposure. Covers FR-2.4–FR-2.8.
- **AC-M3:** During transit, a themed event appears before arrival, clearly changes at least one of cargo, money, time, or risk, and immediately updates the corresponding visible state. Covers FR-4.1–FR-4.8.
- **AC-M4:** The tester can purchase persistent upgrades and directly demonstrate their effects—for example, a new cart raises the shown capacity and guards reduce a bandit consequence. Covers FR-5.1–FR-5.6.

## Content Depth

- **AC-D1:** At least four visually distinct towns can be visited or unlocked, and inspection of their actual transaction values shows meaningfully different price profiles with at least one profitable buy-low/sell-high opportunity. Covers FR-2.1 and FR-3.2.
- **AC-D2:** At least five goods appear with distinct authored icons and at least two mechanically relevant differences among price spread, capacity/weight, perishability, and risk. These differences affect purchase/loading or route decisions. Covers FR-3.1 and FR-3.10.
- **AC-D3:** After sufficient travel/time or a stated market trigger, at least one displayed price changes; the new value is used by the next transaction and its market condition/trend is visible. Covers FR-3.9.
- **AC-D4:** At least one town plus one higher-value contract, riskier route, premium good, or advanced upgrade is unavailable initially and becomes usable after its stated progression condition. The unlock is announced and represented with distinct authored art. Covers FR-5.7–FR-5.8 and FR-6.3.
- **AC-D5:** Across repeated trips, the tester can observe at least four distinctly illustrated event types with different mechanical outcomes, collectively affecting different state dimensions rather than applying the same renamed penalty. Covers FR-4.3–FR-4.6.

## Functional Visuals

- **AC-V1:** At 1280×720, the tester can identify the current caravan position, available towns, connected roads, selected route, and each route's costs without hidden or overlapping critical information. Covers FR-2.3–FR-2.8 and FR-7.4.
- **AC-V2:** At 1280×720, the tester can make buy/sell decisions using clearly labeled current prices, money, cargo, remaining capacity, and town demand without guessing. Covers FR-3.3–FR-3.4 and FR-7.3–FR-7.4.
- **AC-V3:** Buying/selling updates the HUD and animates feedback; selecting a route visibly highlights it; travel shows animated progress; and event outcomes visibly update affected state rather than appearing only in a text log. Covers FR-2.7, FR-3.5, FR-3.7, FR-4.1, FR-4.6, and FR-7.5.

## Presentation and Art

- **AC-A1:** All primary screens use a consistent parchment-and-ink merchant style; the map, wagon, cargo, routes, event cards, and panels read as parts of the same authored trade game and do not rely on placeholder rectangles. Covers FR-7.1–FR-7.3.
- **AC-A2:** The map includes authored geographic/terrain treatment, roads with visual character, distinct town markers or crests, and recognizable place details; it does not read as generic dots and lines. Covers FR-2.1–FR-2.2.
- **AC-A3:** Spices, timber, cloth, or the implemented equivalent goods, plus upgrades, use distinct recognizable illustrated silhouettes and can be distinguished without reading their labels. Covers FR-3.1 and FR-7.7.
- **AC-A4:** HUD and interaction panels use textured/framed styling, themed controls, icon-backed readouts, and styled numeric typography throughout; no primary panel remains in default Godot styling. Covers FR-7.3–FR-7.4.
- **AC-A5:** The tester observes caravan route animation, market transaction flourish, animated event presentation, and multiple ambient map effects during normal play. Covers FR-7.5–FR-7.6.
