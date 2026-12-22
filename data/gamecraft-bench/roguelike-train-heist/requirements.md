# Overview

Train Heist is a complete, shippable micro-game built in Godot 4 and intended to run as a polished western train-heist vertical slice at `/workspace/game/`. The player controls a bandit who boards a train at its caboose and advances through a newly generated sequence of train cars toward the engine. Each car is a discrete encounter, and the current encounter must be resolved before the player advances.

The experience combines turn-based, cover-oriented combat; non-combat robbery and lock/vault challenges; limited health and ammunition; loot collection and spending; and a run-wide turn limit representing the remaining distance to the station. The run ends in victory only after the player reaches the engine and defeats the conductor. It ends in failure if the bandit's health reaches zero or the turn counter reaches zero before the engine is reached.

The game shall target a clearly readable 1280×720 presentation. All major screens, characters, train-car interiors, cover, items, effects, and interface chrome shall use cohesive authored illustrated or pixel-art assets rather than relying on default Godot widgets, plain solid-color geometry, or text labels as the primary visual representation.

## Game Purpose

The game shall create short, replayable heist runs in which the player weighs speed, survival, ammunition, risk, and greed. Procedural car order and train length shall vary the run; distinct encounters shall require different decisions; early loot shall enable later purchases; and the diminishing turn counter shall force continued movement toward the engine.

The intended player experience is:

- Begin at a styled title screen, start a run, and inspect a side-view overview of the generated train.
- Enter from the caboose and clear cars one at a time while tracking the route, health, ammo, loot, and remaining turns.
- Choose between quicker, safer rewards and slower, richer opportunities, with consequences that can affect later encounters.
- Spend collected loot in a black-market car located around the middle of the train.
- Reach the engine under time and resource pressure, defeat the conductor in a distinct boss encounter, and review the run's results.

# Functional Requirements

### Run setup and procedural train

- **FR-01 — Title screen:** On launch, the game shall display a styled title screen containing the name “Train Heist,” a steam-train silhouette against a sunset, and an interaction that starts a run.
- **FR-02 — New run generation:** Starting a run shall generate a new train with a variable length and a car sequence that is not fixed across runs.
- **FR-03 — Required route structure:** The generated route shall begin at the caboose, end at the engine, and include a black-market car around the midpoint. Before the engine, the route shall support the five core encounter types: passenger, guard, cargo, dining, and mail cars.
- **FR-04 — Train overview:** Before the first encounter, the game shall show the entire generated train in side view. The overview shall communicate train length, the player's starting position at the rear, and at least some known car types while leaving some car identities hidden.
- **FR-05 — Car-by-car progression:** The player shall advance only toward the engine, one car at a time. A car shall act as a self-contained encounter and shall not permit forward progression until its required objective is resolved.
- **FR-06 — Continuous flow:** A run shall transition, without application restart, from title screen to train overview, through car encounters and the black market, to the engine boss and then the appropriate results screen.
- **FR-07 — Route progress:** During a run, a persistent progress display shall show the player's current position relative to the full train and the engine.

### Player resources and run pressure

- **FR-08 — Health:** The bandit shall have finite health. Enemy attacks and other defined encounter consequences shall reduce it; healing items shall restore it without exceeding the supported maximum. Reaching zero health shall immediately end the run in failure.
- **FR-09 — Limited ammunition:** Ranged attacks shall consume ammunition from a finite supply. The current ammo count shall always be visible during encounters. Ammunition availability shall be balanced so that it constrains decisions rather than being effectively unlimited.
- **FR-10 — Ammo acquisition:** Ammunition shall be obtainable from defeated guards and may also be found in train cars or purchased from the black market.
- **FR-11 — No-ammo options:** When the bandit has no ammunition, ranged fire shall be unavailable, but the player shall retain a supported fallback action: melee or retreat. The interface shall make the available fallback clear.
- **FR-12 — Loot currency:** The player shall accumulate loot/gold from applicable encounters. The current amount shall remain visible during the run and shall serve as the currency for black-market purchases.
- **FR-13 — Turn counter:** A visible run-wide turn counter shall represent the train's remaining distance to the station. It shall decrease as the player takes turns and/or advances through cars, according to a consistent rule communicated through the interface.
- **FR-14 — Timeout:** If the turn counter reaches zero before the player reaches the engine, the run shall immediately end in failure. The counter shall therefore have a functional consequence, not merely report elapsed play.
- **FR-15 — Run statistics:** The game shall track, at minimum, total loot collected, cars cleared, turns remaining, enemies defeated, and the farthest train position reached for use on result screens.

### Turn-based combat and cover

- **FR-16 — Turn structure:** Combat shall alternate player and enemy actions in discrete turns. Player actions and enemy responses shall resolve in an understandable order before the next player decision.
- **FR-17 — Combat positions:** The bandit and enemies shall occupy clearly indicated positions within the car and shall be able to use furniture or other car-specific objects as cover.
- **FR-18 — Cover effect:** Valid cover shall reduce incoming damage compared with being exposed. The display shall make covered versus exposed positions clear, and changing or selecting position shall materially affect attack risk.
- **FR-19 — Combat actions:** Combat shall provide the actions necessary to exchange fire, use or move between cover positions, and use the no-ammo fallback described in FR-11. Unavailable actions shall be disabled or rejected with visible feedback and shall not silently consume resources.
- **FR-20 — Combat status:** During combat, the HUD shall clearly show bandit health, ammo, turns remaining, loot, bandit position/cover status, each enemy's health, and each enemy's position/cover status.
- **FR-21 — Enemy differentiation:** The game shall include at least three behaviorally distinct enemy types selected from pistol guards, shotgun guards, armored guards, and guard dogs. Their differences shall affect combat behavior, effective threat, or cover use rather than being cosmetic renames.
- **FR-22 — Combat resolution:** A combat encounter shall resolve when its required enemies are defeated or when a specifically supported retreat resolves the encounter. Defeated guards shall be eligible to drop ammunition. Player death or timeout shall override normal encounter completion and cause failure.

### Train-car encounter content

- **FR-23 — Distinct encounter models:** Passenger, guard, cargo, dining, and mail cars shall each use interactions appropriate to their type and shall not all resolve through the same generic action.
- **FR-24 — Passenger robbery:** A passenger car shall offer both “Intimidate” and “Search Thoroughly” choices. Intimidation shall resolve more quickly and award immediate cash. Thorough searching shall offer better loot while carrying a risk of alerting guards in a later car.
- **FR-25 — Passenger consequences:** The selected robbery choice shall have observable effects: searching thoroughly shall consume more of the run's limited time and/or turns than intimidation, and an alert outcome shall make a subsequent guard encounter observably more dangerous or prepared. The interface shall report the reward and whether an alert was triggered.
- **FR-26 — Guard car:** A guard car shall resolve as combat against armed defenders using the turn and cover systems. Its enemy composition shall be able to use the distinct enemy types defined in FR-21.
- **FR-27 — Cargo car:** A cargo car shall present locked safes and an explicit safe-cracking interaction. Successfully cracking a safe shall award loot and/or supplies, and the car shall communicate success, failure, and any incurred resource or turn cost.
- **FR-28 — Dining car:** A dining car shall present a cover-based shootout in which dining furniture, such as tables, provides visually identifiable tactical cover.
- **FR-29 — Mail car:** A mail car shall present a time-locked vault challenge. Its resolution shall visibly depend on the applicable timing/turn constraint and shall report whether the player opened the vault and what was gained.
- **FR-30 — Encounter feedback:** Every car shall identify its type, present its available choices or objectives, show the resource/turn consequences as they resolve, and provide a clear cleared state before enabling movement to the next car.

### Black market

- **FR-31 — Mid-train shop:** Exactly as part of the generated run route, a black-market car shall appear around the middle of the train and open a purchase interface when reached.
- **FR-32 — Purchasable categories:** The shop shall offer at least four purchasable item types spanning all of these categories: health kits, ammunition, special weapons, and disguises. Each category shall have a distinct icon or illustration and a stated price.
- **FR-33 — Purchase rules:** A purchase shall deduct its listed price from the player's loot and immediately add or apply the item. A purchase shall be blocked when loot is insufficient, with no currency or item state changed and with clear feedback explaining why.
- **FR-34 — Item effects:** Health kits shall restore health; ammunition shall add usable rounds; special weapons shall provide a combat capability distinct from the starting weapon; and disguises shall reduce or bypass an applicable later guard threat. The interface shall disclose each offered item's effect before purchase.
- **FR-35 — Shop exit:** The player shall be able to leave the shop and continue forward. Leaving shall preserve all purchases and remaining loot and shall not restart or regenerate the run.

### Engine boss and endings

- **FR-36 — Engine entry:** Reaching the engine before timeout shall trigger a boss fight against the conductor rather than immediately granting victory.
- **FR-37 — Conductor mechanics:** The conductor shall be visually and mechanically distinguishable from standard enemies and shall use at least one unique combat behavior, phase, attack rule, or cover interaction not used identically by ordinary guards.
- **FR-38 — Victory condition:** Defeating the conductor shall end the run in victory.
- **FR-39 — Failure conditions:** The run shall end in failure when bandit health reaches zero or when turns reach zero before the engine. Failure shall not transition into the victory state.
- **FR-40 — Victory results:** The victory screen shall state that the heist succeeded and show total loot, cars cleared, turns remaining, and enemies defeated.
- **FR-41 — Failure results:** The failure screen shall state whether failure was caused by death or timeout and show how far along the train the bandit reached and the loot collected before failure.
- **FR-42 — Post-run action:** Each results screen shall provide a clear way to begin another newly generated run or return to the title screen.

### Visual presentation, interface, and feedback

- **FR-43 — Art direction:** Title art, train exteriors and interiors, characters, objects, effects, and UI shall share a coherent western/heist style and warm, dusty color palette.
- **FR-44 — Authored car art:** Each core car type shall have visibly distinct authored interior art reflecting its function—for example, passenger seating, cargo crates, dining tables, guard equipment, and mail/vault fixtures. Differences shall not rely only on color swaps or labels.
- **FR-45 — Authored entities:** The bandit, conductor, enemy types, loot, and cover objects shall have recognizable sprite or illustrated art. Character silhouettes and cover states shall remain distinct against each car background.
- **FR-46 — Themed UI:** Health/ammo displays, turn counter, route progress, choices, shop, and results shall use consistent themed panels, controls, typography, icons, and states rather than raw default Godot controls.
- **FR-47 — 1280×720 readability:** At 1280×720, the bandit, enemies, cover, car interior, loot, all required HUD values, and all interactive choices shall remain visible, legible, and distinguishable without overlap or clipping.
- **FR-48 — Combat effects:** Ranged attacks shall show muzzle flash and impact feedback; impacts on cover shall be visibly associated with the cover object; and enemies shall visibly react when hit.
- **FR-49 — Environmental motion:** Active play shall include visible train motion, represented by swaying and/or scrolling exterior scenery, so the setting does not appear static.
- **FR-50 — Car transitions:** Moving between cars shall include a visible door-opening transition animation before the next encounter becomes active.
- **FR-51 — State feedback:** Purchases, loot gains, ammo gains/spending, health changes, turn reduction, alerts, invalid actions, encounter completion, victory, and failure shall each produce immediate visual and/or audio feedback; game-critical state changes shall not occur silently.

# Acceptance Criteria

- **AC-01 (BUILD):** Running `godot --headless --path /workspace/game --quit-after 5` exits with code 0 and produces no fatal errors.
- **AC-02 (M1, V2):** Across multiple newly started runs, the generated train varies in sequence and/or length; play begins at the caboose, advances one resolved car at a time, and the route progress indicator updates until the engine.
- **AC-03 (M2):** In combat, moving between exposed and covered positions changes incoming-damage risk, cover reduces incoming damage, and both bandit and enemy positions visibly participate in the tactical outcome.
- **AC-04 (M3):** Firing consumes visibly counted ammunition; ammo can be recovered from fallen guards or discovered/purchased; zero ammo prevents firing and leaves a working melee or retreat option; normal play makes ammunition scarcity relevant.
- **AC-05 (M4):** The displayed turn counter decreases under the defined action/progression rule, and reaching zero before the engine opens a timeout failure result rather than allowing play to continue.
- **AC-06 (M5):** Entering the engine starts a conductor fight with at least one mechanic distinct from ordinary enemies; defeating the conductor opens a victory screen, while death or pre-engine timeout opens a distinct failure screen.
- **AC-07 (D1):** The playable route/content includes passenger robbery choices, guard combat, cargo safe-cracking, a dining-car cover shootout, and a mail-car timed vault, with different interactions and visually distinct authored interiors for all five types.
- **AC-08 (D2):** In a passenger car, Intimidate yields quick cash, while Search Thoroughly can yield greater loot at greater time/turn cost and can visibly alert a later guard encounter; the later consequence is observable in play.
- **AC-09 (D3):** A black-market car occurs near mid-train and sells at least one health kit, ammunition item, special weapon, and disguise for loot. Valid purchases apply their disclosed effects; unaffordable purchases leave state unchanged.
- **AC-10 (D4):** At least three of pistol guard, shotgun guard, armored guard, and guard dog appear with authored visual differences and meaningfully different combat or cover behaviors.
- **AC-11 (D5):** Victory reports total loot, cars cleared, turns remaining, and enemies defeated. Failure identifies death or timeout and reports position reached and loot collected.
- **AC-12 (V1):** Launching the game shows “Train Heist” with authored sunset and steam-train-silhouette artwork and a styled start interaction instead of entering gameplay directly.
- **AC-13 (V2):** One uninterrupted run can traverse title → train overview → encounters → black market → conductor boss → results, and its train progress display remains accurate.
- **AC-14 (V3):** During encounters, health, ammo, turns, loot, bandit position/cover, enemy health, and enemy position/cover are simultaneously clear and update when state changes.
- **AC-15 (V4):** At 1280×720, characters, enemies, cover, loot, car backgrounds, controls, and HUD text are distinguishable and neither clipped nor obscured.
- **AC-16 (A1–A3):** Screens and car types share a warm western/heist art direction; interiors and entities use authored illustrated or pixel-art assets; and the HUD, shop, and results use consistent themed chrome rather than default widgets, plain fills, or text-only representations.
- **AC-17 (A4):** Observed play includes muzzle flashes, shot impacts, cover impacts, enemy hit reactions, background motion or train sway, and animated door opening between cars; critical changes also provide immediate feedback.
- **AC-18 (FR-08, FR-14, FR-33, FR-39):** Boundary behavior is safe and deterministic: zero health causes death failure, zero turns before the engine causes timeout failure, insufficient shop funds cannot produce an item or negative loot, and neither failure path can also grant victory.
