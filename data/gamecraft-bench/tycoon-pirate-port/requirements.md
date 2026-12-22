# Overview

Pirate Port is a complete, playable Godot 4 management-tycoon micro-game set in a hidden Caribbean pirate haven. The player develops a coastal island port, attracts and maintains pirate crews, sends ships on increasingly profitable raids, and prepares defenses against royal-navy retaliation. The game must present a polished vertical slice rather than a systems prototype: every major action must be playable, visibly represented, and connected to a win-or-loss game loop.

The three principal resources are gold, reputation, and notoriety. Raids earn gold and can improve reputation, but also raise notoriety; higher notoriety causes stronger navy attacks. Gold pays for construction and crew upkeep, reputation controls which crews the port can attract, and defensive investment reduces the risk created by aggressive raiding.

## Game Purpose

The player's goal is to grow the port to a defined prosperity milestone before navy attacks destroy it. Success requires balancing expansion, crew quality and morale, profitable raiding, operating costs, and defense. A completed run begins at the title screen and ends on a styled results screen that reports the port's performance whether the player prospers or falls.

# Functional Requirements

## 1. Run Flow and Game States

- **FR-1.1 — Title screen:** On launch, show a pirate-themed title screen identifying the game as “Pirate Port” and providing a control to start a new port.
- **FR-1.2 — New port:** Starting a new port must initialize a fresh, playable run with starting gold, an undeveloped or minimally developed coastal build grid, zero completed raids, an initial reputation/notoriety state, and no retained buildings or crews from a prior run.
- **FR-1.3 — Main loop:** During a run, the player must be able to cycle between building the port, managing crews, selecting and resolving raids, and defending against navy attacks. The game must return control to port management after any non-terminal raid or successful defense.
- **FR-1.4 — Victory:** The run must end in victory when a clearly defined and visible prosperity milestone is reached. The implementation may choose the numeric threshold, but it must expose progress or the milestone condition to the player.
- **FR-1.5 — Defeat:** The run must end in defeat when navy damage destroys the port or otherwise reduces it to the game's explicitly defined fallen state.
- **FR-1.6 — Results:** Victory and defeat must lead to a styled results screen that identifies the outcome and reports, at minimum, final gold, fleet size, and raids completed. It must offer a way to start a fresh run and/or return to the title screen.

## 2. Port View, Grid, and Construction

- **FR-2.1 — Coastal playfield:** The main view must show an island build grid bordered by visible sea. Sand or other textured terrain, palm trees, rocky coastal details, and docks at the waterline must establish the tropical coastal setting.
- **FR-2.2 — Build interaction:** A dedicated build menu must be visually separated from the playfield. The player selects a building type and then a valid grid location to place it.
- **FR-2.3 — Placement rules:** Placement succeeds only on an eligible, unoccupied grid cell (or footprint), and any water/shore placement restriction must match the building's function. Invalid placement must be rejected with visible feedback and must not spend gold.
- **FR-2.4 — Construction cost:** Every building type must have a visible gold cost. A successful placement immediately deducts that cost and makes the structure visible on the selected location. If current gold is below the cost, construction must be prevented and the shortfall communicated.
- **FR-2.5 — Expansion:** The player must be able to place multiple structures over the run, subject to available gold and valid space; construction cannot be a one-time scripted event.
- **FR-2.6 — Building roster:** Include at least five functionally and visually distinct building types:
  - **Dock:** provides ship berthing/fleet capacity or unlocks recruitment of larger ships; improved docks must help attract better ship classes.
  - **Tavern:** attracts crews and improves crew morale; improved tavern quality must enable better crews and provide a stronger morale benefit.
  - **Warehouse:** increases plunder/gold storage capacity or otherwise provides an explicit storage-related economic benefit.
  - **Cannon tower:** attacks navy ships during defense encounters and can be upgraded to improve its defensive capability.
  - **Shipyard:** repairs and upgrades vessels.
- **FR-2.7 — Walls and watchtowers:** The available defensive system must also represent walls and watchtowers. These may be separately placeable building types or explicit defense upgrades, but walls must absorb or impede incoming damage and watchtowers must provide a stated defensive benefit such as warning, range, or targeting.
- **FR-2.8 — Visible functions:** Building selection/details must state each structure's cost, function, and upgrade effect where applicable. Placed buildings must have different authored silhouettes/sprites rather than being distinguished only by labels or color.
- **FR-2.9 — Upgrades:** Docks, taverns, and defensive structures must support improvement. Upgrades cost gold, visibly change the relevant level/capability, and cannot be purchased without sufficient gold.

## 3. Economy, Reputation, and Crews

- **FR-3.1 — Persistent HUD:** During active gameplay, a clear non-overlapping HUD must continuously display current gold, notoriety, reputation, and crew/fleet count. The gold presentation must include a pirate-appropriate coin or skull icon; notoriety must use a wanted-poster-style meter or panel.
- **FR-3.2 — Gold flow:** Gold must be awarded by successful raids and spent on buildings, upgrades, repairs, and recurring crew upkeep. These changes must affect the single gold total shown in the HUD.
- **FR-3.3 — Storage:** If warehouse capacity limits held plunder, raid rewards above the current limit must be explicitly capped or handled with a visible overflow rule; the game must never silently discard rewards.
- **FR-3.4 — Crew arrival:** Crew recruitment/arrival must respond to reputation. Eligible crews can arrive only when the port meets their stated reputation and port-quality requirements; better crews require better taverns and/or docks.
- **FR-3.5 — Crew variety:** Provide multiple visually distinct crew or ship types. Each type must expose and use different combat strength, speed, and upkeep values. Stronger or otherwise superior types must carry higher entry requirements and/or upkeep than basic types.
- **FR-3.6 — Berthing:** Arriving ships must appear docked in the port, and fleet size must respect any dock-capacity rule communicated by the UI.
- **FR-3.7 — Upkeep:** At defined, communicated intervals, active crews incur their upkeep cost. The player must be able to anticipate the next payment or current total upkeep.
- **FR-3.8 — Insolvency:** Insufficient gold must prevent purchases. If upkeep cannot be paid, affected crew morale must fall and one or more crews must desert according to a visible, deterministic game rule; deserting crews are removed from the fleet and crew count.
- **FR-3.9 — Morale:** Each crew must have a readable morale state/value. Tavern quality and successful raids raise or sustain morale; failed raids and unpaid upkeep reduce it. Low morale must be capable of causing desertion, making tavern and pay investment mechanically necessary.

## 4. Trade-Route Raids

- **FR-4.1 — Raid access:** The player must be able to open a trade-route map, select an available crew, and select a target before launching a raid. Launching must be blocked with an explanation if no eligible crew is available.
- **FR-4.2 — Target variety:** The map must offer at least three visually distinct target types with displayed risk, expected reward/value, and notoriety gain. Targets must have materially different profiles.
- **FR-4.3 — Risk/reward ordering:** A richer target must offer more potential gold than a poorer target and must add more notoriety. Its raid risk must not be lower than the poorer target's risk.
- **FR-4.4 — Crew statistics:** The selected crew's combat strength and speed must affect automatic raid resolution, such as success probability, losses/damage, or travel/resolution time. The resolution may be simulated, but it must not ignore the selected crew's attributes.
- **FR-4.5 — Departure and return:** Launching a raid must visibly show the assigned ship leaving the port or traversing the route. Resolution must show a return on survival/success and make the ship unavailable while deployed.
- **FR-4.6 — Result summary:** Every raid must end with a readable summary stating the target, success or failure, gold gained, reputation change, notoriety added, and any crew morale, damage, or loss consequence.
- **FR-4.7 — State updates:** Raid rewards and consequences must be applied to the HUD and crew state. A successful raid increases the raids-completed statistic and benefits morale; failure must not grant the same reward as success and must reduce morale and/or damage or lose the participating vessel.
- **FR-4.8 — Notoriety feedback:** Each raid must increase notoriety by its advertised amount, with an animated meter change or other conspicuous feedback.

## 5. Navy Attacks and Defense

- **FR-5.1 — Attack trigger:** Navy attacks must occur when notoriety reaches defined thresholds. Thresholds must be visible or inferable from marked positions on the notoriety meter; notoriety cannot be cosmetic.
- **FR-5.2 — Advance warning:** Before combat begins, display a prominent navy warning with enough information for the player to recognize the incoming attack. A watchtower may improve this warning if that is its stated function.
- **FR-5.3 — Defense encounter:** A navy attack must play as an observable tower-defense encounter in which incoming illustrated warships move toward or attack the port while placed cannons fire on them. Walls must absorb/impede damage, and the result must be based on the strength of the attack versus the player's actual placed/upgraded defenses.
- **FR-5.4 — Escalation:** Later/higher-notoriety attacks must be stronger through additional ships, stronger vessel classes, increased durability/firepower, or a combination. The change must be visible and reflected in encounter calculations.
- **FR-5.5 — Defensive progression:** Cannon towers, walls, or other defenses must be upgradeable so the player can improve damage, durability, range, rate of fire, or another stated defense statistic against escalating attacks.
- **FR-5.6 — Combat feedback:** Ships and defenses must visibly exchange fire. Cannon shots must have impact feedback and cannon smoke; damage or destruction must be visually apparent during the encounter.
- **FR-5.7 — Survival outcome:** If the defense succeeds, the port remains playable, a result summary is shown, and notoriety is reduced by a visible nonzero amount.
- **FR-5.8 — Failure outcome:** If the defense fails, the game must destroy/remove at least one existing building and at least one crew when available, update the corresponding view and counts, and communicate the losses. If this damage meets the port-fallen condition, transition to the defeat results screen; otherwise resume port management in the damaged state.

## 6. Presentation, Feedback, and Atmosphere

- **FR-6.1 — Authored art:** Use real illustrated or pixel-art assets for buildings, pirate ships, navy ships, island terrain, sea, vegetation, UI chrome, and effects. Core objects must not be represented solely by solid rectangles, primitive geometry, unstyled labels, or default Godot widgets.
- **FR-6.2 — Art direction:** All assets must share a coherent swashbuckling Caribbean-pirate visual language with warm tropical tones, wooden/thatched port architecture, sails and hulls, rum-barrel details, stone defenses, and weathered materials.
- **FR-6.3 — UI theme:** Menus and panels must use weathered-wood/pirate-themed backgrounds and styled controls with legible text and consistent iconography. Build controls and the active playfield must not overlap.
- **FR-6.4 — Readable world:** The grid, valid build region, surrounding sea, placed structures, docked ships, and incoming enemies must remain visually distinguishable at the normal gameplay camera scale.
- **FR-6.5 — Ambient motion:** The active port must not appear static. Include animated waves at the shore/docks, ships rocking at anchor, tavern light/activity, warehouse loading/activity, and ambient tropical life such as moving palms, birds, or equivalent environmental motion.
- **FR-6.6 — Action feedback:** Construction must show the new building appearing; upgrades must visibly confirm the changed level; gold/reputation/notoriety changes must be indicated; raids must show departure and return; navy combat must show attacks and damage. Important feedback must remain visible long enough to be read.
- **FR-6.7 — Audio-visual polish:** Where audio is included, feedback sounds must match the action and setting. The game must remain fully understandable through visible feedback if audio is muted.

## 7. Technical and Boundary Requirements

- **FR-7.1 — Engine/project:** Implement the game as a Godot 4 project located at `/workspace/game/` in the target execution environment.
- **FR-7.2 — Launchability:** The project must start without fatal errors and remain stable for the title-to-results flow. It must pass `godot --headless --path /workspace/game --quit-after 5` with exit code 0.
- **FR-7.3 — Input safety:** Controls must not permit duplicate purchases from one action, spending below zero gold, placing overlapping structures, assigning the same crew to simultaneous raids, or continuing to mutate a run after a terminal result.
- **FR-7.4 — Tunable balance:** Exact costs, rewards, thresholds, timings, and stat values may be chosen by implementation, but they must preserve all comparative relationships in this specification and allow a player to reach either ending in a micro-game-length run.

# Acceptance Criteria

- **AC-M1 — Construction:** From the main port, the player can spend gold to place docks, taverns, warehouses, and defenses on valid coastal-grid locations. Gold falls by the advertised cost, each authored structure appears distinctly, its gameplay benefit takes effect, and additional structures can be built while space and gold remain. Covers FR-2.1–FR-2.9.
- **AC-M2 — Crews and raids:** Raising port reputation and improving taverns/docks enables crew arrivals. The player can choose a crew and one of at least three trade-route targets, observe departure and automatic resolution, receive target-dependent gold on success, and see notoriety rise by the advertised amount. Covers FR-3.4–FR-3.6 and FR-4.1–FR-4.8.
- **AC-M3 — Navy consequence:** Crossing a marked notoriety threshold produces an advance warning and an observable navy-defense encounter. Placed/upgraded cannons and walls affect the result; success lowers notoriety, while failure visibly removes buildings and crews and can end the run. Covers FR-5.1–FR-5.8.
- **AC-M4 — Gold economy:** The gold counter remains visible throughout play. Raids add gold; construction, upgrades, repairs, and upkeep deduct it. Insufficient gold blocks purchases and unpaid upkeep can cause morale loss and crew desertion. Covers FR-3.1–FR-3.3 and FR-3.7–FR-3.9.
- **AC-M5 — Complete loop:** A tester can traverse title → new port → build/raid/defend cycles → prosperity victory or navy-caused defeat → results, with final gold, fleet size, and completed raids shown. Covers FR-1.1–FR-1.6.
- **AC-D1 — Building depth:** At least dock, tavern, warehouse, cannon tower, and shipyard are present, have different functions, and use genuinely different illustrated/pixel-art structures; walls and watchtowers also have explicit defensive representation. Covers FR-2.6–FR-2.9.
- **AC-D2 — Raid depth:** The trade map contains at least three visually distinct targets. Their shown and applied profiles differ, and increasing target wealth corresponds to both greater potential gold and greater notoriety. Covers FR-4.2–FR-4.3.
- **AC-D3 — Fleet depth:** Multiple visually distinct crew/ship types have different combat strength, speed, and upkeep. At least one superior type is unavailable until its reputation and upgraded tavern/dock requirements are met. Covers FR-3.4–FR-3.6 and FR-4.4.
- **AC-D4 — Escalation:** Triggering successive/higher-tier navy attacks demonstrates a visible and calculated increase in attacking strength, while defense upgrades produce an observable improvement in defensive capability. Covers FR-5.4–FR-5.5.
- **AC-D5 — Morale:** Crew morale visibly changes in response to tavern quality, raid success/failure, and paid/unpaid upkeep. Leaving morale low causes the crew to desert and updates the fleet count. Covers FR-3.7–FR-3.9 and FR-4.7.
- **AC-V1 — HUD:** Gold, notoriety, crew/fleet count, and reputation are simultaneously readable in separate styled HUD regions, and an impending navy attack produces an unmistakable warning. Covers FR-3.1, FR-5.1–FR-5.2, and FR-6.3.
- **AC-V2 — Port readability:** At normal gameplay scale, a tester can distinguish the textured island and sea, build grid, every placed building type, docked vessels, and the separate build menu. Covers FR-2.1–FR-2.2 and FR-6.1–FR-6.4.
- **AC-V3 — Visible response:** Building, upgrading, raiding, notoriety changes, ship departures/returns, and navy combat each produce immediate, observable world or UI feedback. Covers FR-4.5, FR-4.8, FR-5.6, and FR-6.6.
- **AC-A1 — Coherent style:** A gameplay capture shows buildings, ships, terrain, UI, and effects in one warm tropical Caribbean-pirate art style, without default grey widgets or incompatible visual styles. Covers FR-6.1–FR-6.3.
- **AC-A2 — Illustrated objects:** Buildings and ships are authored illustrated/pixel-art assets with recognizable structural details—such as wood, thatch, stone, sails, and hulls—not plain colored shapes. Covers FR-2.8 and FR-6.1–FR-6.2.
- **AC-A3 — Coastal environment:** The island includes textured sand/terrain, palm vegetation, rocky detail, and a visible sea backdrop; it does not read as a flat-color land mass. Covers FR-2.1 and FR-6.1–FR-6.2.
- **AC-A4 — Pirate UI:** The HUD and menus use themed widgets, weathered-wood panels, coin/skull imagery for gold, and wanted-poster treatment for notoriety; no required interaction relies on unstyled default controls. Covers FR-3.1 and FR-6.3.
- **AC-A5 — Living atmosphere:** During ordinary play, waves animate, docked ships rock, and buildings/environment show activity; during combat, cannon fire and smoke animate. Covers FR-5.6 and FR-6.5.
- **AC-BUILD — Executable project:** Running `godot --headless --path /workspace/game --quit-after 5` exits with status 0 and reports no fatal error. Covers FR-7.1–FR-7.2.
