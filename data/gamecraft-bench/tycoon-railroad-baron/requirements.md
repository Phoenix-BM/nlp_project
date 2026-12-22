# Overview

Railroad Baron is a complete, playable railroad empire tycoon micro-game for Godot 4. The game presents an industrial-era frontier map where the player invests limited capital in rail infrastructure and trains, serves city cargo demand, and competes with an AI railroad over a fixed span of in-game years. Success depends on choosing profitable connections, accounting for terrain construction costs, matching cargo supply to demand, and balancing expansion against debt and operating income.

The game must provide a polished vertical-slice experience rather than a mechanics prototype. Its title screen, map, simulation, HUD, feedback, and result screen must share a coherent steam-and-iron visual identity using authored illustrated or pixel-art assets, warm earthy colors, brass-and-wood interface treatments, and readable animation.

## Game Purpose

The player's goal is to finish the set game duration with a higher net worth than the AI competitor. The player builds tracks between cities, purchases and assigns trains, earns revenue by delivering cargo, upgrades the network, and may use interest-bearing debt to accelerate expansion. The central tradeoff is that construction and rolling stock require immediate spending, while route revenue arrives only after trains complete deliveries. Bankruptcy causes an immediate loss; otherwise, final net worth determines the ranking when the last year ends.

# Functional Requirements

## 1. Application Flow and Game States

- **FR-1.1 Title screen:** On launch, the game shall show a styled title screen identifying the game as **Railroad Baron** and providing a control to start a new map.
- **FR-1.2 New game:** Starting a new map shall initialize the terrain, at least six cities, the player and AI networks, city goods profiles, starting money, debt, the simulation clock, and the fixed end year, then transition to the playable map.
- **FR-1.3 Active game:** During play, time shall advance and drive train movement, deliveries, AI expansion, revenue, interest, and progression through the displayed years.
- **FR-1.4 Bankruptcy:** The game shall detect when the player can no longer meet the game's solvency condition. It shall stop active play and open a result state that clearly identifies bankruptcy and a player loss. The solvency rule and any grace period shall be shown in the interface before it can end the game.
- **FR-1.5 Timed ending:** If bankruptcy does not occur, the game shall end automatically after the displayed final year. Final net worth shall determine the winner and ranking; ties shall be represented explicitly rather than arbitrarily reported as a win or loss.
- **FR-1.6 Results:** The styled result screen shall show the outcome, player and competitor final net worth and ranking, a visual summary of both final networks, and revenue history across the completed game. It shall provide a way to begin another new map and a way to return to the title screen.

## 2. Map, Terrain, and Cities

- **FR-2.1 Map scale:** The playable top-down map shall contain enough separation and route alternatives among at least six cities to make direct versus indirect connections and terrain avoidance meaningful decisions.
- **FR-2.2 Terrain:** The map shall contain at least plains, hills, mountains, and rivers. Each type shall have a distinct textured tile or illustrated appearance: green plains, brown hills, grey mountains, and blue rivers.
- **FR-2.3 Construction effects:** Track construction cost shall be calculated from the terrain crossed. Plains shall be cheapest, hills shall cost more than plains, mountains shall require a clearly identified high-cost tunnel treatment, and river crossings shall require a clearly identified bridge cost and bridge visual.
- **FR-2.4 Cities:** Every city shall have a visible name, an illustrated settlement/industry marker, and map-readable goods icons. City artwork shall indicate buildings or local industry rather than being an unlabeled geometric marker.
- **FR-2.5 Goods profiles:** Each city shall produce at least one cargo type and consume or demand at least one cargo type. Profiles shall vary between cities so that not all cities produce or consume the same goods.
- **FR-2.6 Cargo set:** The game shall include at least lumber, grain, ore, and manufactured goods. Each cargo type shall have a distinct authored icon or illustration.
- **FR-2.7 Demand visibility:** A player shall be able to inspect a city's current production and demand directly from the map without needing to infer it from delivery payouts. Demand information shall remain legible and shall not obscure track-placement controls.

## 3. Track Construction and Upgrades

- **FR-3.1 Route selection:** The player shall lay track by selecting two cities on the map. Only a valid city-to-city proposal may be confirmed.
- **FR-3.2 Preview:** Before confirmation, the proposed path shall be visibly previewed and the interface shall show its total price, including terrain, bridge, and tunnel contributions. The player shall be able to cancel without spending money.
- **FR-3.3 Purchase:** Confirming an affordable proposal shall immediately deduct its full cost from the permanently visible money total and add a persistent, visible track connection to the map.
- **FR-3.4 Invalid construction:** The game shall reject unaffordable or otherwise invalid proposals, make no money or network change, and state the reason visibly.
- **FR-3.5 Network ownership:** Player track and competitor track shall use unmistakably different visual treatments while remaining consistent with the railroad art style. Shared geography and overlapping routes shall not make ownership ambiguous.
- **FR-3.6 Track upgrades:** The player shall be able to purchase an upgrade for an owned connection. The interface shall show the upgrade cost and speed benefit before confirmation; confirmation shall deduct the cost and visibly change the upgraded track. Trains using it shall complete travel faster than on its prior level.
- **FR-3.7 Construction feedback:** Confirmed construction shall play a visible construction effect and immediately reveal the completed rails, with distinct bridge or tunnel artwork where applicable.

## 4. Trains, Routes, and Cargo Delivery

- **FR-4.1 Train roster:** At least two purchasable train types shall be available. They shall have different purchase costs, speeds, and cargo capacities, with the faster or more capable choice requiring a meaningful higher investment.
- **FR-4.2 Train artwork:** Each train type shall use a distinct authored locomotive appearance with visible wheels and one or more cargo cars; trains shall not be represented solely by colored shapes or labels.
- **FR-4.3 Purchase rules:** The train purchase interface shall show cost, speed, and capacity before purchase. A purchase shall deduct its upfront cost; an unaffordable purchase shall be rejected without changing money or inventory.
- **FR-4.4 Assignment:** A purchased train shall be assignable only to a route whose endpoints are connected by the player's track network. The assigned origin, destination, carried cargo, and train type shall be visible in a route or ledger panel.
- **FR-4.5 Automatic service:** An assigned train shall move automatically and visibly along its route, load available produced cargo at an endpoint up to its capacity, and unload when it reaches the destination. It shall continue operating without a click for every trip unless the player reassigns or stops it.
- **FR-4.6 Capacity and speed:** Cargo aboard a train shall never exceed its stated capacity. Train type and track upgrade speed shall materially affect trip time; on the same route, a faster train or upgraded track shall yield more delivery opportunities over the same period.
- **FR-4.7 Delivery value:** Delivery revenue shall depend on route distance, the cargo type's value, and destination demand. A demanded cargo delivery shall pay more than an otherwise equivalent delivery of unwanted or surplus cargo.
- **FR-4.8 Delivery resolution:** Revenue shall be credited only when cargo arrives and is unloaded, not when a train is bought or departs. Each delivery shall update money and revenue totals and produce a readable revenue popup at or near the destination.
- **FR-4.9 Activity:** Moving trains shall include visible steam animation. Cities shall show ambient industrial activity such as smoke or small movement, so the active map does not appear static.

## 5. Economy, Debt, and Information

- **FR-5.1 Economy:** Track construction, track upgrades, and train purchases shall be immediate expenses. Cargo deliveries shall provide incremental revenue over simulation time.
- **FR-5.2 Persistent HUD:** During active play, non-overlapping themed HUD regions shall continuously display current money, current year/time and final year, number of active trains, and a revenue summary.
- **FR-5.3 Revenue summary:** The revenue presentation shall distinguish at least recent or current-period revenue from cumulative revenue so route income can be evaluated while playing. Revenue history required by the result screen shall be recorded as time advances.
- **FR-5.4 Borrowing:** The player shall have a visible action to take on debt. Before confirmation, it shall state the amount received, applicable interest rate or charge, and repayment effect.
- **FR-5.5 Interest:** Outstanding debt shall accrue compound interest at a defined, displayed interval. The HUD shall show outstanding debt and the next or current interest consequence; net worth calculations shall treat debt as a liability.
- **FR-5.6 Net worth:** The game shall calculate player and competitor net worth consistently from their cash and owned economic assets, less liabilities. The calculation or its included categories shall be accessible to the player, and the same rule shall be used for final ranking.

## 6. Competitor AI

- **FR-6.1 Active competitor:** The AI competitor shall begin with its own economy and shall autonomously construct visible track connections during the active game; it may not remain permanently idle.
- **FR-6.2 AI network:** The AI shall expand a persistent network, deploy trains, and make deliveries that affect its money and final net worth. Its moving trains and owned tracks shall be visually distinguishable from the player's.
- **FR-6.3 Demand competition:** When the AI connects and serves a cargo route first, subsequent player service of the same demand shall receive split or reduced demand value. The affected demand and reduced payout condition shall be visible before or while the player serves it.
- **FR-6.4 Alternatives:** AI competition shall not disable all player progress. The map and demand profiles shall retain alternative connections or cargo opportunities that the player can pursue.

## 7. Presentation, Feedback, and Controls

- **FR-7.1 Art direction:** Terrain, cities, tracks, trains, UI, and effects shall use a consistent illustrated or pixel-art industrial-era language centered on steam, iron, warm earth tones, brass, and wood. Default Godot controls, flat untextured regions, and placeholder geometric graphics shall not be used as the final presentation.
- **FR-7.2 Interface styling:** Money shall use coin-themed styling; route and train management shall resemble an industrial ledger; menus and panels shall use brass-and-wood frames or backgrounds. Text and icons shall remain readable against these treatments.
- **FR-7.3 Map readability:** The camera framing and UI shall allow the player to distinguish all terrain categories, city names and goods, player and AI tracks, and moving trains. HUD and panels shall not cover essential map targets.
- **FR-7.4 Action feedback:** Selection, valid and invalid track proposals, purchases, assignments, deliveries, debt changes, insufficient funds, demand competition, and end-state transitions shall each produce immediate visible feedback.
- **FR-7.5 Atmosphere:** The live map shall include ambient motion such as weather or a day/night treatment in addition to train steam and city activity. Atmospheric effects shall not hide route ownership, city demand, or track previews.
- **FR-7.6 Input safety:** Every purchase or construction action with a material cost shall show that cost before confirmation. Cancellation shall never deduct money or mutate the network.

## 8. Technical and Stability Requirements

- **FR-8.1 Engine and location:** The implementation shall be a Godot 4 project rooted at `/workspace/game/` in its evaluation environment.
- **FR-8.2 Launch:** The project shall launch under `godot --headless --path /workspace/game --quit-after 5`, exit with status code 0, and emit no fatal errors.
- **FR-8.3 Playability:** All states and controls required for the title-to-results loop shall be reachable in a normal play session without developer tools, manual file edits, or restarting the process.

# Acceptance Criteria

- **AC-M1 — Track laying:** From a new game, selecting two cities previews a route and its terrain-dependent cost. Confirming it deducts that amount and displays track, including bridge and tunnel treatments where crossed. Plains, hills, mountains, and rivers demonstrably contribute different costs. Covers FR-2.2–FR-2.3 and FR-3.1–FR-3.4.
- **AC-M2 — Train operation:** The player can purchase a train, assign it to connected cities, observe it travel along the rails, load and unload cargo, and see money increase only upon delivery. Covers FR-4.1–FR-4.8.
- **AC-M3 — Cargo demand:** Lumber, grain, ore, and manufactured goods have distinct icons and differing production/consumption profiles across cities. Map-visible demand predicts payout, and a demanded delivery pays more than an equivalent unwanted delivery. Covers FR-2.5–FR-2.7 and FR-4.7.
- **AC-M4 — Economy and bankruptcy:** Money remains visible during play. Construction and purchases reduce it immediately, deliveries increase it over time, and reaching the disclosed insolvency condition ends the game as a bankruptcy loss. Covers FR-1.4, FR-3.3–FR-3.4, FR-4.3, and FR-5.1–FR-5.2.
- **AC-M5 — Complete loop:** A tester can progress from title screen to a new map, build and manage a railroad while time advances, reach the fixed final year, and view a result screen containing outcome, net-worth ranking, both network summaries, and revenue history. Covers FR-1.1–FR-1.6.
- **AC-D1 — Terrain depth:** The map visibly contains authored plains, hill, mountain, and river terrain assets, with at least three distinct construction price levels plus identifiable bridge and tunnel costs. Covers FR-2.2–FR-2.3.
- **AC-D2 — Cargo depth:** At least four visually distinct cargo types exist, and inspecting the cities confirms that their production and consumption profiles are not identical. Covers FR-2.5–FR-2.7.
- **AC-D3 — Train depth:** At least two visually distinct locomotive types expose unequal price, speed, and capacity values. Over equal simulation time on the same route, the faster train or upgraded infrastructure permits more completed trips. Covers FR-3.6 and FR-4.1–FR-4.6.
- **AC-D4 — AI competition:** During a normal game the AI visibly builds track, runs trains, and earns value. When it serves a demand first, the map or route UI marks the competition and the player's matching service pays a reduced or split value. Covers FR-6.1–FR-6.4.
- **AC-D5 — City network:** A new map has at least six named, illustrated cities with varied goods profiles and enough spacing and terrain variation to offer multiple plausible route choices. Covers FR-2.1 and FR-2.4–FR-2.6.
- **AC-V1 — HUD:** Money, year/time, final year, active-train count, and revenue summary remain readable in distinct HUD regions, while city demand is readable on the map. Covers FR-2.7, FR-5.2–FR-5.3, and FR-7.3.
- **AC-V2 — Map clarity:** In a populated game state, terrain, named cities and goods icons, laid rails, moving trains, and ownership of player versus AI networks are simultaneously identifiable. Covers FR-2.2–FR-2.4, FR-3.5, FR-4.5, and FR-6.2.
- **AC-V3 — Visible feedback:** Track preview shows cost before confirmation; construction reveals rails and an effect; trains visibly move; deliveries create revenue popups; and rejected actions state why without changing game state. Covers FR-3.2, FR-3.4, FR-3.7, FR-4.5, FR-4.8, and FR-7.4–FR-7.6.
- **AC-A1 — Coherent art:** A visual review finds one consistent warm industrial-era art direction across terrain, settlements, rolling stock, rails, effects, and interface, with no final-use default Godot styling or placeholder geometry. Covers FR-7.1.
- **AC-A2 — Train art:** Trains are authored illustrated or pixel-art locomotives with visible wheels and cargo cars, and each available type has a distinct silhouette or detailing. Covers FR-4.2.
- **AC-A3 — World art:** The map uses textured authored terrain and illustrated cities with buildings or industry; it is not composed only of flat-color regions and labels. Covers FR-2.2 and FR-2.4.
- **AC-A4 — UI art:** The HUD, menus, route panels, and result screen use readable coin, ledger, brass, and wood styling rather than unstyled engine widgets. Covers FR-1.6 and FR-7.2.
- **AC-A5 — Animation and atmosphere:** During play, trains move and emit steam, track placement shows construction, cities exhibit activity, and at least one weather or day/night ambient effect is visible without impairing gameplay readability. Covers FR-3.7, FR-4.9, and FR-7.5.
- **AC-E1 — Debt:** Borrowing increases available cash and recorded debt; leaving debt outstanding across the displayed interest interval compounds the liability, and final net worth reflects it. Covers FR-5.4–FR-5.6.
- **AC-E2 — Build gate:** Running `godot --headless --path /workspace/game --quit-after 5` completes with exit code 0 and no fatal errors. Covers FR-8.1–FR-8.2.
