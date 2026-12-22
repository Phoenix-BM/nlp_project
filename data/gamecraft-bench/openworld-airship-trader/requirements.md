# Overview

Open-World Airship Trader is a polished 2D open-world trading micro-game built in Godot 4. The player pilots an airship through one continuous sky world, docks at floating-island ports, exploits differences in local markets, manages fuel and cargo, improves the vessel, and survives active sky-pirate threats. The title screen, navigation, docking, trade, combat, refueling, and upgrades must form one repeatable game session rather than disconnected demonstrations.

## Game Purpose

The game must deliver the fantasy of freely charting profitable routes above the clouds. The player's central decision is how to balance cargo profit against travel distance, changing prices, fuel use, cargo capacity, and pirate danger. A successful play cycle consists of launching from the title screen, flying to and docking at a port, buying locally inexpensive goods, traveling to a different port, selling those goods at a higher price, and spending the resulting credits on fuel or meaningful ship upgrades. All player resources and purchased improvements must persist as the player repeats this cycle during the same session.

# Functional Requirements

### Application and connected game flow

- **FR-01 — Runtime:** The deliverable shall be a Godot 4 project located at `/workspace/game/` and shall launch without fatal errors using the prescribed headless build command.
- **FR-02 — Title screen:** On launch, the game shall show a styled title screen containing the game name, an interactive Play button, a parallax sky, drifting clouds, distant floating islands, and recognizable airship imagery.
- **FR-03 — Start transition:** Activating Play shall visibly transition into the playable sky map and initialize a playable airship with credits, fuel, hull condition, cargo capacity, and an empty or defined starting inventory.
- **FR-04 — Continuous session:** Sky navigation, docking, market use, upgrades, refueling, pirate encounters, and return to navigation shall be connected states in one session. Closing a port interface shall return the player to the same world with credits, cargo, fuel, hull, prices, and upgrades preserved.
- **FR-05 — Repeatability:** The player shall be able to visit ports and repeat the buy–travel–sell–refuel/upgrade loop without restarting the game or entering a separate showcase scene.

### Sky navigation and world

- **FR-06 — Free flight:** Directional input shall pilot a visible airship freely in two dimensions across a continuous, larger-than-screen sky map. Movement shall use acceleration or momentum rather than teleportation or selection of route markers.
- **FR-07 — Flight feedback:** The airship shall visibly face or bank with its movement and show a multi-frame thrust or propulsion animation while thrust is applied.
- **FR-08 — Camera and readability:** The camera shall keep the player airship readable while allowing nearby islands, corridors, threats, and collectibles to be seen early enough to approach or avoid them.
- **FR-09 — Layered environment:** The sky shall contain at least two visually separated cloud/depth layers moving at different apparent rates, including drifting clouds, to create parallax during flight.
- **FR-10 — Islands:** The world shall contain at least four floating islands. Each shall have a distinguishable silhouette, palette, surface layout or structures, and economic role; identification shall not depend solely on a text label. The player must be able to physically approach and dock at every island.
- **FR-11 — Trade corridors:** Routes between islands shall be visually readable through environmental composition such as cloud lanes, markers, debris, traffic, or other world features. Corridors shall affect play by guiding travel, concentrating collectible rewards, or exposing the player to pirate risk.
- **FR-12 — Collectibles:** The sky shall include recognizable floating cargo/fuel crates or debris that the airship can physically collect. Collection shall remove or change the object, provide visible and animated feedback, and immediately update an applicable resource such as fuel, cargo, credits, or hull.

### Fuel and vessel status

- **FR-13 — HUD:** During flight, a persistent HUD shall display current fuel, hull condition, credits, and used/maximum cargo capacity. Values shall remain legible without opening a port menu.
- **FR-14 — Fuel consumption:** Fuel shall decrease visibly while the airship is actually flying under power. The displayed gauge/value shall track the same fuel state used by movement logic.
- **FR-15 — Fuel exhaustion:** At zero fuel, powered thrust shall stop and the airship shall drift helplessly according to its existing momentum; the game shall clearly communicate the out-of-fuel state. Fuel exhaustion shall not silently reset fuel or teleport the player.
- **FR-16 — Refueling:** Fuel shall be replenishable by purchasing it while docked and by collecting designated fuel crates in the sky. Refueling shall visibly and progressively animate or otherwise show multi-frame feedback, and the HUD value shall increase without exceeding the ship's fuel maximum.

### Docking and port interface

- **FR-17 — Docking eligibility:** Entering a defined approach range of an island shall show a docking prompt that identifies the available docking action. The prompt shall disappear when the player leaves range.
- **FR-18 — Docking transition:** Accepting the prompt shall perform a visible docking animation or movement sequence before opening that island's port interface; docking shall not be an unexplained instant screen toggle.
- **FR-19 — Port contents:** The docked interface shall identify the current island and show its available goods, each good's current buy and/or sell price, the player's inventory quantities, used/maximum cargo capacity, credits, fuel/refuel option, and available ship upgrades.
- **FR-20 — Undocking:** The player shall be able to close or leave the port interface and resume flight near the same island. Trade and upgrade results shall already be reflected in the flight HUD and ship behavior.

### Economy and trading

- **FR-21 — Goods and specialties:** Each island shall produce at least one good offered relatively cheaply and demand at least one good at a premium. The four islands' specialties shall create at least one demonstrably profitable route that requires buying at one island and selling at a different island.
- **FR-22 — Buy transaction:** A buy control shall use the current displayed island price. A valid purchase shall subtract credits, add the selected quantity to cargo, increase used cargo capacity, and provide animated/multi-frame confirmation. A purchase shall be rejected with a clear reason if credits or free cargo capacity are insufficient.
- **FR-23 — Sell transaction:** A sell control shall use the current displayed island price. A valid sale shall remove the selected quantity from cargo, free its capacity, add the resulting credits, and provide animated/multi-frame confirmation. Selling an unowned quantity shall be prevented.
- **FR-24 — Transaction consistency:** Displayed prices shall be the prices used in credit calculations, and all changed credits, quantities, and capacity totals shall update visibly immediately after a transaction and persist after undocking.
- **FR-25 — Price differentiation:** The same tradable good shall have materially different prices at different islands. Island specialties must affect actual transaction values rather than being descriptive text only.
- **FR-26 — Price fluctuation:** Market prices shall change over game time or on repeated port visits within bounded values. Changed prices shall affect subsequent transaction totals; they shall not be cosmetic random numbers detached from trading state.
- **FR-27 — Market intelligence:** The trade interface or another accessible in-game display shall provide a visible comparison of current known prices between islands, directional price trends, or recorded price history. This information shall update from actual market values so the player can choose a profitable destination.

### Upgrades

- **FR-28 — Purchase rules:** At least three ship upgrades shall be purchasable while docked using credits that can be earned through trading. Each entry shall show its cost and effect; a valid purchase shall subtract credits and persist, while insufficient credits shall produce a clear rejection.
- **FR-29 — Mechanical effects:** The available set shall include at least three observable improvement categories chosen from faster acceleration/top speed, increased cargo capacity, reduced fuel consumption, and increased hull durability. Each purchased upgrade shall modify the corresponding live gameplay calculation or limit.
- **FR-30 — Visual upgrade:** At least one purchasable upgrade shall produce a persistent, recognizable change to the airship sprite, such as altered engines, cargo modules, armour, balloon, sails, or mounted equipment.
- **FR-31 — Upgrade feedback:** A successful purchase shall use a multi-frame confirmation animation/effect and immediately update all affected interface values, ship appearance, and behavior. An upgrade shall not be purchasable repeatedly beyond its defined level limit.

### Pirates and combat

- **FR-32 — Active threats:** Pirate ships shall appear along designated trade routes or corridors during normal navigation. They shall be visually distinct from the player and pursue, intercept, or close distance with the player's moving airship rather than remain decorative.
- **FR-33 — Encounter communication:** When a pirate engages, the game shall visibly communicate the threat and make three responses available in the connected encounter: outrun/escape, pay a toll, or fire the mounted cannon.
- **FR-34 — Escape:** The player shall be able to escape by creating sufficient distance or leaving the pirate's pursuit area. Success shall cause the pirate to retreat or disengage and shall provide a visible outcome without charging a toll.
- **FR-35 — Toll:** A toll action shall display its credit cost. If the player can afford it, payment shall subtract that amount and cause the pirate to disengage with visible feedback. If the player cannot afford it, the action shall be rejected and the encounter shall continue.
- **FR-36 — Cannon:** A fire input shall launch a visible projectile from the airship's mounted cannon in real time, with a defined fire rate or cooldown. Cannon fire shall include a multi-frame muzzle/projectile effect.
- **FR-37 — Hits and damage:** Projectile contact shall give visible hit feedback and reduce the target's hull/health. Pirates shall be capable of visibly damaging the player's hull while in attack range. Damage values shall affect encounter outcomes rather than serve as decoration.
- **FR-38 — Encounter outcomes:** Reducing a pirate to zero health shall produce a visible defeat or retreat and may yield a reward; taking damage shall visibly change player hull state. If player hull reaches zero, the game shall enter a clear defeat/recovery state rather than continue as though undamaged.
- **FR-39 — Chase animation:** Pirate movement, pursuit, attacks, impacts, retreat, and defeat shall be represented over multiple frames so that encounter state is visually understandable.

### Presentation and feedback

- **FR-40 — Coherent art direction:** The title screen, sky, islands, player ship, pirates, cargo, projectiles, and interfaces shall share a deliberate sky-trading palette and consistent rendering style. Major content shall not look like generic panels or a reskinned template.
- **FR-41 — Recognizable assets:** Without relying on labels, the player ship shall read as an airship with a body and balloon or sails; pirate ships shall have a distinct hostile silhouette; islands shall have textured terrain and built features; and cargo crates shall read as collectible containers. Primary world objects shall not be plain placeholder geometry or uniform color fills.
- **FR-42 — Action feedback:** Docking, successful and rejected trades, cannon fire, hits, fuel use, refueling, pirate pursuit, collectible pickup, and upgrade purchase shall each have immediate visual feedback. Important successful actions shall animate across multiple frames rather than appear only as blinking text or static before/after states.
- **FR-43 — State clarity:** Prompts, disabled controls, status messages, and values shall clearly distinguish unavailable actions from successful actions and shall not obscure the player or critical flight hazards.

# Acceptance Criteria

- **AC-01 (BUILD, FR-01):** Running `godot --headless --path /workspace/game --quit-after 5` exits with code 0 and produces no fatal error.
- **AC-02 (A1, FR-02–FR-03):** Launch shows a themed composition containing the game name, functional Play button, moving layered clouds, distant islands, and airship imagery; Play visibly enters gameplay.
- **AC-03 (M1, FR-06–FR-07, FR-13–FR-16):** A tester can steer the recognizable airship continuously in multiple directions, observe momentum and thrust animation, watch fuel decrease only through flight, collect or purchase fuel and see it increase, and observe powerless drifting at zero fuel.
- **AC-04 (D1, FR-10, FR-17–FR-20):** A tester can physically fly to and dock at four ports whose silhouettes, palettes, layouts, and functional economic specialties are visibly distinct.
- **AC-05 (M2, FR-19, FR-21–FR-24):** At one port, buying an affordable good updates credits, cargo quantity, and capacity using the displayed price; at another port, selling it updates the same persistent state and can produce a positive credit gain.
- **AC-06 (D3, FR-25–FR-27):** At least one good has different effective prices across islands; after elapsed time or repeated visits, a displayed price changes and that changed value controls the transaction. A comparison, trend, or real price history is visible for route planning.
- **AC-07 (D2, FR-28–FR-31):** Credits earned from trading can purchase at least three upgrades. Testing before and after shows three corresponding gameplay changes, and at least one purchase persistently changes the visible player-airship sprite.
- **AC-08 (M3, FR-32–FR-39):** During ordinary route travel, an active pirate pursues the player. A tester can separately demonstrate escape by distance, toll payment with a credit deduction, and cannon combat with visible projectiles, impacts, hull change, and pirate retreat/defeat or player defeat/recovery.
- **AC-09 (D4, FR-09, FR-11–FR-12):** Flight visibly shows parallax cloud layers, readable trade corridors with navigation/reward/risk relevance, and collectible crates or debris that disappear/change on contact and update a resource.
- **AC-10 (V1, FR-04–FR-05):** Without a restart, a tester can fly to a port, dock, buy cargo, undock, fly to another port, sell for profit, and spend that profit on fuel or an upgrade; each state change remains visible in the next step.
- **AC-11 (V2, FR-02–FR-05, FR-20, FR-32):** One session connects title, launch, navigation, docking, trade, pirate risk, upgrades, undocking, and a repeated route with changed resources; no required part is an isolated demo screen.
- **AC-12 (A2–A3, FR-40–FR-41):** At normal gameplay scale, ships, islands, crates, cargo UI, and pirate threats are recognizable by their art and silhouettes without labels, and the whole game uses a coherent task-specific visual language rather than placeholder shapes.
- **AC-13 (A4, FR-07, FR-16, FR-18, FR-22–FR-23, FR-31, FR-36–FR-39, FR-42):** Frame-by-frame observation shows non-instant animation or evolving effects for thrust, docking, trade confirmation, cannon fire, pirate chase, fuel use, refueling, and upgrade purchase.
- **AC-14 (Boundary behavior, FR-15–FR-16, FR-22–FR-23, FR-28, FR-35, FR-38, FR-43):** The game handles zero fuel, full cargo, insufficient credits, selling unavailable cargo, capped upgrades, unaffordable tolls, and zero hull with explicit feedback and without corrupting or silently resetting persistent state.
