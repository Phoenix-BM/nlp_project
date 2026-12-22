# Overview

Potion Craft is a complete, polished Godot 4 micro-game in which the player runs an alchemist's shop across a finite sequence of days. Each run begins with a newly generated, partially concealed alchemy map. The player accepts customer orders, explores that map by steering a brewing cursor through ingredient zones, discovers potion recipes, bottles potions, and delivers matching potions for gold and reputation. Gold can be reinvested in exploration, brewing tools, and ingredients. Increasing reputation unlocks rarer ingredients and more difficult customers; reaching zero reputation ends the run early. A completed or failed run concludes with an evaluation derived from the player's actual performance.

The game shall run as a self-contained project at `/workspace/game/` under Godot 4 and shall support the complete title-to-results flow without requiring the application to restart.

## Game Purpose

The game shall provide a replayable navigation-and-discovery puzzle rather than a menu-only crafting simulation. Its central challenge is learning a procedurally rearranged ingredient space, discovering routes that produce requested potion types, and balancing immediate order fulfillment against purchases that improve later brewing. Each new run shall require renewed exploration while rewarding the player for recording and reliably reproducing recipes discovered during that run.

# Functional Requirements

## 1. Presentation and Title Screen

- The initial screen shall display the title **Potion Craft**, a clear control for starting a run, and authored imagery of bubbling cauldrons and potion bottles. Starting a run shall open the shop on Day 1. [V1]
- The title screen, shop, brewing map, customers, and all interface chrome shall share a coherent medieval-alchemy art direction and warm palette. Primary presentation shall use authored illustrated or pixel-art assets rather than default Godot controls, flat untextured geometry, or programmatic shapes as substitutes for game art. [A1]
- Potion bottles shall have visually distinct authored designs, ingredient zones shall use distinct ingredient illustrations, and customers shall be represented by distinct character sprites rather than dots, plain shapes, or text alone. [A2]
- The layout shall be designed for 1280x720. At that resolution, ingredient zones, recipe targets, the brewing cursor and its trail, explored versus concealed map regions, customer portraits and orders, and potion types shall remain readable and visually distinguishable. [V4]

## 2. Run, Day, and Screen Flow

- A run shall proceed through the connected sequence: title screen, shop day, customer/order selection, alchemy brewing, bottling, delivery resolution, subsequent orders and days, and final evaluation. Transitions shall preserve all current run state and shall not require restarting the game. [V2]
- Day 1 shall open with exactly three visible customer orders. Each subsequent day shall supply a new set of customers and orders appropriate to that day's difficulty.
- The run shall have a defined final day. Finishing that day shall open the final evaluation. Reaching zero reputation at any earlier point shall immediately end the run and open the same evaluation in an early-closure state. [M4, D5]
- The game shall track, at minimum, current day, current reputation, cumulative reputation earned, spendable gold, cumulative gold earned, discovered recipes, fulfilled orders, failed orders, inventory/restock state, purchased tool upgrades, and the current run's procedural map.

## 3. Procedural Alchemy Map and Exploration

- At the start of every run, the game shall procedurally generate a new two-dimensional alchemy-map layout. Ingredient zones and recipe-zone locations shall vary so that recipe paths cannot be assumed from a previous run; two newly generated runs shall not produce identical complete layouts. [D4]
- Brewing shall begin with the cursor at the map center. The player shall have direct controls that move the cursor outward through the two-dimensional map and shall be able to bottle the current brew. [M1]
- The map shall contain connected navigable paths and at least five distinct ingredient-zone types. Every ingredient type shall have its own authored visual identity and a defined effect on the active brew. Crossing or passing through a zone shall add that zone's property to the brew. [M1, D1, A2]
- The ordered path and ingredient zones traversed shall determine the resulting brew and which recipe zone can be successfully reached; changing the route shall be capable of changing the potion outcome. [M1]
- The map shall begin partially concealed. Cursor exploration shall reveal nearby map content, and a map-reveal purchase shall uncover additional concealed content. Unexplored regions shall not expose their ingredient or recipe information prematurely. [D1, D3, M5]
- During brewing, the map shall visibly communicate the cursor's current position, its traveled path, navigable connections, revealed ingredient zones, concealed areas, and revealed recipe targets. The active customer order and current reputation shall remain visible on this screen. [V3]
- Cursor movement shall leave a visible trail so the player can read the route taken. [A4]

## 4. Brewing, Bottling, and Recipe Discovery

- The game shall include at least five distinct, discoverable potion types. The set shall include healing, fire resistance, and invisibility, plus at least two additional named types. Each type shall have a unique order icon and visually distinct bottle design. [M2, A2]
- Recipe zones shall occupy discoverable locations on the alchemy map. A recipe shall not be listed as known at run start; the player must reveal and reach its recipe zone through experimentation. [D3]
- Bottling while the cursor has successfully reached a recipe zone with a qualifying traversed path shall create the specific potion assigned to that zone. Bottling elsewhere or with a nonqualifying path shall not silently grant a discovered recipe or a valid named potion.
- The first successful creation of a potion type shall mark its recipe as discovered and add a useful route reference to the recipe book. The reference shall identify the potion and the ingredient/path information needed to reproduce it on the current run's layout. [D3]
- The recipe book shall be accessible during the run, shall list discovered recipes only, and shall update immediately after a discovery. Undiscovered entries may be shown only as unknown silhouettes or locked entries and shall not reveal their routes or recipe-zone locations. [D3]
- A previously discovered recipe shall be reproducible by following its recorded route and bottling at its recipe zone, subject to required ingredient inventory.
- Bottling shall provide a visible bubbling/filling animation and clear success, discovery, or invalid-brew feedback. [A4]

## 5. Customers, Orders, and Delivery

- Every customer panel shall show an authored character sprite and an icon for the desired potion type. The order shall unambiguously identify which potion must be delivered. [M3, A2]
- Customers shall span at least three difficulty tiers. Early customers shall request simple/common potions; intermediate customers shall introduce less common recipes; late customers shall request rare or complex recipes that require the higher-tier ingredients or more demanding routes unlocked through progression. Difficulty and variety shall increase across days. [D2]
- Delivering a potion whose type matches the selected customer's order shall fulfill the order, increase spendable and cumulative gold, increase current and cumulative reputation, increment fulfilled orders, and remove or resolve that order. [M3, M4]
- Delivering a nonmatching potion, explicitly rejecting an order, or allowing an order to expire or be ignored at its resolution point shall fail the order, reduce current reputation, increment failed orders, and resolve that order. The game shall not permit indefinite avoidance of all penalties by leaving an order unresolved. [M3, M4]
- Customers shall visibly react differently to fulfilled and failed orders. Gold and reputation changes shall be shown at the moment of resolution, and reputation changes shall include animated visual feedback rather than changing silently. [A4]

## 6. Reputation, Progression, and Failure

- Current reputation shall be continuously visible through a styled reputation meter during shop and brewing play. Every fulfilled or failed order shall visibly change the meter by the corresponding reward or penalty. [M4, A3]
- Reputation thresholds shall unlock rarer ingredient availability and higher customer difficulty tiers. Locked content shall become usable only after the relevant threshold is reached, and the interface shall communicate newly unlocked content. [M4]
- Current reputation shall never fall below zero. When a penalty reduces it to zero, the shop shall close and the run shall end early. [M4]
- Reputation shall materially affect progression; it shall not function solely as an end-screen score.

## 7. Gold, Inventory, and Shop Purchases

- Spendable gold shall be visible through a styled counter. Purchases shall deduct their displayed prices, and the player shall not be able to buy an item without sufficient gold. Cumulative gold earned shall remain unchanged by spending and shall be retained for final scoring. [M5, A3, D5]
- The shop interface shall offer all three purchase categories below, with themed widgets, price, current level or quantity, and an explanation of the mechanical effect: [M5, A3]
  - **Map reveals:** permanently reveal additional concealed map area for the current run.
  - **Better tools:** include an upgrade that increases cursor navigation speed and an upgrade that widens the effective navigable path or traversal tolerance.
  - **Ingredient restocks:** replenish consumable ingredient inventory needed for subsequent brews.
- Purchased benefits shall take effect during the current run and shall create a real tradeoff for limited gold; no purchase category may be purely cosmetic or have no gameplay effect.
- Brewing shall consume the applicable ingredient stock. If required stock is unavailable, the game shall prevent that ingredient use and clearly indicate that a restock is required.

## 8. Interface and Feedback

- The reputation meter, gold counter, recipe book, customer/order panels, brewing HUD, and purchase interface shall use consistent themed frames, icons, typography, and interactive states. Raw default Godot widgets shall not be visible as the finished presentation. [A3]
- Interactive controls shall provide visible hover/focus and pressed/selected states. Unavailable actions, including unaffordable purchases and ingredient-dependent actions without stock, shall appear disabled and shall explain why they cannot be used.
- State-changing actions shall provide immediate visual feedback. At minimum, the game shall animate the brewing cursor trail, bottling bubbles/filling, customer success/failure reactions, and reputation gains/losses. [A4]

## 9. Final Evaluation and Replay

- Completing the final day or losing all reputation shall show a styled final-evaluation screen populated from the finished run's tracked state. [D5]
- The evaluation shall show, at minimum: days survived, cumulative reputation earned, cumulative gold earned, discovered recipe count (with the total available), fulfilled order count, and whether the shop completed the run or closed early. It may additionally show remaining reputation and spendable gold, but those values shall not replace the required cumulative figures. [D5]
- The game shall calculate and present an overall run result or score based on reputation performance, gold earned, and recipes discovered. Displayed values shall match the actions completed in that run. [D5]
- The evaluation shall offer a replay control that begins a fresh Day 1 run, resets run-specific progress and resources, and generates a different alchemy-map layout.

# Acceptance Criteria

1. **Build and launch:** Running `godot --headless --path /workspace/game --quit-after 5` exits with code 0 and no fatal errors.
2. **Title presentation:** Launching the game displays Potion Craft's styled title screen with authored bubbling-cauldron and potion-bottle imagery; selecting Start opens Day 1 with three visible customer orders. [V1]
3. **Continuous game flow:** A tester can proceed from title to an order, brewing, bottling, delivery, another order/day, and final evaluation without restarting, while resources and discoveries persist correctly within the run. [V2]
4. **Path-based brewing:** From the central cursor position, traversing different ingredient-zone routes visibly records different brew properties and can lead to different potion outcomes; bottling at a valid recipe zone creates its assigned potion. [M1, M2]
5. **Content minimums:** A run contains at least five visually distinct ingredient-zone types and at least five discoverable, visually distinct potion types, including healing, fire resistance, and invisibility. [M2, D1]
6. **Fog and discovery:** A fresh map is not fully visible. Movement and map-reveal purchases uncover it, undiscovered recipe locations remain unknown, and a newly found recipe is immediately recorded in the recipe book with sufficient route information to reproduce it. [D1, D3]
7. **Procedural replay:** Starting two fresh runs produces nonidentical ingredient and recipe-zone layouts, such that learned screen positions from the first run do not reveal the second run's recipe locations. [D4]
8. **Order consequences:** A matching delivery increases gold and reputation; a wrong, rejected, expired, or ignored order reduces reputation. The relevant customer reacts visually and the HUD updates immediately. [M3, A4]
9. **Difficulty progression:** The playable sequence exposes at least three customer tiers, moving from simple/common potion requests to rare or complex requests as days and reputation progress. [D2, M4]
10. **Meaningful economy:** Earned gold can purchase a functioning map reveal, faster navigation, wider-path/tolerance tooling, and ingredient restocks. Prices are visible, unaffordable purchases are blocked, and every purchase produces its described gameplay effect. [M5]
11. **Failure condition:** Repeated order failures can reduce visible reputation to zero; doing so closes the shop and opens an early-run evaluation instead of allowing play to continue. [M4]
12. **Results accuracy:** Both normal completion and early closure produce an evaluation showing actual days survived, cumulative reputation earned, cumulative gold earned, recipes discovered, and orders fulfilled, plus a result based on reputation, gold, and discoveries. [D5]
13. **Visual quality:** At 1280x720, all required gameplay information is legible and distinguishable. The title, shop, alchemy map, customers, bottles, and UI share a warm medieval-alchemy style using authored illustrated or pixel-art assets; ingredient nodes are not merely colored dots and the finished UI is not composed of raw default controls. [V3, V4, A1, A2, A3]
14. **Required animation:** Cursor travel leaves a visible trail, bottling visibly bubbles or fills, customers display distinct fulfillment/failure reactions, and reputation changes animate with clear positive or negative flair. [A4]
