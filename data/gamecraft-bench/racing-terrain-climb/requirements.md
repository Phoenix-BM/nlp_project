# Overview

Racing Terrain Climb is a complete, polished 2D side-scrolling physics driving micro-game built in Godot 4. The player drives a physics-based vehicle across rugged terrain, balancing throttle, braking, airborne tilt, momentum, and limited fuel to travel as far as possible. Coins collected during runs fund permanent vehicle improvements and new vehicle types, while distance records unlock additional environments.

The game shall provide one continuous loop: **Title Screen → Stage and Vehicle Selection → Driving Run → Results → Garage/Upgrades → Next Run**. All screens and transitions shall be reachable without restarting the application. Player currency, purchases, stage unlocks, and the best distance for each stage shall persist between runs and application launches.

The presentation shall use a cohesive, colourful, adventurous visual style. Vehicles, terrain, backgrounds, collectibles, effects, panels, buttons, gauges, and typography shall be authored sprites, illustrations, textures, or other themed assets rather than default Godot controls, untextured geometry, flat placeholder primitives, or simple colour swaps standing in for distinct content. The target presentation resolution is 1280×720.

## Game Purpose

The player's goal is to conquer increasingly difficult terrain and set the greatest distance record on every stage. Success requires choosing when to accelerate, brake, conserve fuel, and rotate the vehicle for a safe landing. Failure and collected currency feed an incremental progression system: the player improves engine power, fuel capacity, suspension stiffness, and tyre grip, and can use vehicles whose differing physics suit different terrain.

# Functional Requirements

## 1. Application and Navigation

- **FR-1.1 [BUILD]** The deliverable shall be a Godot 4 project located at `/workspace/game/`, shall launch using `godot --headless --path /workspace/game --quit-after 5`, shall exit that check with code 0, and shall produce no fatal errors.
- **FR-1.2 [V3]** The game shall connect the complete loop of title screen, stage and vehicle selection, driving, run-end results, garage upgrades, and starting another run. Back or continue controls shall prevent the player from becoming trapped on any non-gameplay screen.
- **FR-1.3 [A4, V3]** Screen changes shall use smooth multi-frame fade or slide transitions; no required transition shall be a single-frame hard cut.

## 2. Title Screen

- **FR-2.1 [A1]** The application shall open on a title screen rather than directly in gameplay.
- **FR-2.2 [A1]** The title screen shall display “Racing Terrain Climb” in a bold, blocky, themed font and show an authored rugged outdoor scene with a vehicle silhouette mid-jump against a sunset sky. It shall not use the default Godot grey background or a solid-colour-only background.
- **FR-2.3 [A1, V3]** An interactive **Play** button shall take the player to stage and vehicle selection.
- **FR-2.4 [V3]** An interactive **Garage** button shall open the garage and allow the player to return to the title screen or proceed toward a run.

## 3. Stage Selection and Progression

- **FR-3.1 [D1]** Stage selection shall contain at least four environments: **Countryside Hills**, **Moon Surface**, **Arctic Ice**, and **Desert Dunes**.
- **FR-3.2 [D1, A2, A3]** Every environment shall have its own authored terrain surface, terrain profile, background artwork, scenery, and parallax layers. The environments shall be visibly distinct through more than palette swaps or labels: countryside shall read as rolling green hills, the moon as a cratered lunar surface, the arctic as icy terrain, and the desert as dunes.
- **FR-3.3 [D1]** Environment gameplay properties shall differ. At minimum, the stage definitions shall assign different friction and/or gravity values so that grip, acceleration, jumping, and landing behavior perceptibly vary between stages. Terrain profiles shall also differ in hill, valley, crest, and obstacle shapes.
- **FR-3.4 [D4]** The first stage shall be available initially. Each later stage shall have a displayed distance milestone tied to progress on a preceding stage and shall unlock persistently when that milestone is reached. Locked stages shall be visibly identified and shall not start a run.
- **FR-3.5 [D4]** Stage selection shall display the persistent personal-best distance for every stage, including locked stages where applicable.
- **FR-3.6 [V3]** Selecting an unlocked stage and an available vehicle shall allow the player to start a run; the interface shall clearly indicate the current selections.

## 4. Vehicles and Garage

- **FR-4.1 [D2]** The garage shall offer at least three vehicle types: **Jeep**, **Motorcycle**, and **Monster Truck**. Each shall use a recognisably different, detailed authored sprite or sprite set with visible chassis and wheels.
- **FR-4.2 [D2]** The three vehicle types shall have distinct base handling values for speed/engine output, tyre grip, fuel efficiency, and weight. Their differences shall cause perceptibly different acceleration, traction, fuel use, airborne response, and/or collision behavior during play.
- **FR-4.3 [D2, V3]** The garage shall show each vehicle's identity and handling characteristics, distinguish owned/selected/locked states, permit selection of an owned vehicle, and permit purchase of locked vehicle types with persistent coins where configured.
- **FR-4.4 [D3]** The garage shall provide four upgrade categories for each vehicle: **Engine Power**, **Fuel Capacity**, **Suspension Stiffness**, and **Tyre Grip**.
- **FR-4.5 [D3]** Each upgrade category shall have multiple purchasable levels, show the current and maximum level, show the next-level coin price, reject a purchase when funds are insufficient or the category is at maximum, and deduct the price and persist the new level after a valid purchase.
- **FR-4.6 [D3]** Upgrade effects shall be applied to the selected vehicle in subsequent runs and shall be perceptible: engine upgrades increase acceleration/drive force; fuel upgrades increase maximum fuel; suspension upgrades change suspension response and stability; tyre upgrades increase terrain traction.
- **FR-4.7 [D3]** A successful purchase shall update the displayed coin balance, level indicator, and relevant vehicle statistic immediately and shall provide themed visual feedback.

## 5. Driving Physics and Controls

- **FR-5.1 [M1]** The vehicle shall use active 2D physics for its chassis, wheels, suspension, terrain contact, and collisions. Wheels shall grip and roll along terrain, the chassis shall align and tilt in response to slope and suspension forces, and linear/angular momentum shall carry the vehicle over crests and through jumps.
- **FR-5.2 [M1]** Holding **Right** shall apply gas and visibly accelerate the vehicle when fuel is available. Holding **Left** shall brake/decelerate the vehicle and provide usable speed control on slopes. Controls shall support the intended tradeoff in which excessive throttle on a steep incline can rotate the vehicle backward, while insufficient momentum can leave it stalled.
- **FR-5.3 [M1]** While the vehicle is airborne, **Up** and **Down** shall apply smooth opposing rotation controls so the player can adjust the chassis angle for landing. These controls shall not replace the vehicle's physics or snap it to a fixed angle.
- **FR-5.4 [V2, A4]** Wheel rotation shall be animated continuously and proportionally to vehicle motion; suspension shall visibly compress and rebound over terrain and on landing; chassis tilt shall continuously reflect slope and airborne rotation. These states shall be visually readable in a still frame and shall not snap between poses.
- **FR-5.5 [M1, A3]** The playable vehicle and terrain shall be rendered with authored vehicle sprites and textured or illustrated terrain, not solely with programmatic shapes or untextured collision geometry.

## 6. Fuel

- **FR-6.1 [M2, V1]** Each run shall begin with fuel at the selected vehicle's upgraded maximum, and a prominent themed fuel gauge shall continuously show the current amount and capacity.
- **FR-6.2 [M2]** Fuel shall deplete during driving. Applying gas and driving faster shall consume fuel faster than coasting or conservative driving, creating an observable speed-versus-conservation tradeoff. Fuel shall never be unlimited.
- **FR-6.3 [M2]** Authored fuel-canister collectibles shall appear at configured intervals along every route. Contact with a canister shall remove it from the route and refill fuel, capped at the vehicle's maximum capacity.
- **FR-6.4 [M2, A4]** Collecting a fuel canister shall trigger a smooth, visible multi-frame pickup effect and an immediate animated increase in the fuel gauge; it shall not disappear without feedback.
- **FR-6.5 [M2, M3]** When fuel reaches zero, drive force shall cease, the fuel-empty state shall be communicated, and the run shall end. Once run ending begins, pickups and player controls shall no longer alter the result.

## 7. Coins, Distance, Crash, and Run End

- **FR-7.1 [M3]** Authored coin collectibles shall be scattered in visible arrangements that follow and reward traversal of the terrain. Contact shall collect each coin once and add its value to the run and persistent currency totals.
- **FR-7.2 [M3, A4]** Coin collection shall play a smooth multi-frame sparkle/pickup animation and update the HUD coin count; a coin shall not vanish without visual feedback.
- **FR-7.3 [M3, V1]** The game shall continuously track and display forward distance from the run's starting point. Retreating shall not reduce the greatest distance credited for that run.
- **FR-7.4 [M3]** A sustained roof/head-side impact with the terrain shall count as a crash. Normal wheel landings and brief harmless rotation shall not trigger a crash.
- **FR-7.5 [M3, A4]** A crash shall disable normal driving and play a visible, smooth destruction or flip animation before showing results; it shall not end with an unexplained instantaneous cut.
- **FR-7.6 [M3]** A run shall end only through fuel exhaustion or vehicle destruction, apart from an explicit player action to leave/restart the run if such a control is provided.
- **FR-7.7 [D4]** At run end, the run's maximum distance shall be compared with the saved best for the active stage. A greater value shall replace that stage's saved record; a lesser or equal value shall leave the record unchanged.

## 8. HUD and Camera Presentation

- **FR-8.1 [V1]** During driving, the HUD shall simultaneously show a fuel gauge, current/max run distance indicator, coin count, and current speed indicator.
- **FR-8.2 [V1, A2, A3]** At 1280×720, all HUD elements shall remain fully visible, readable, and non-overlapping. The fuel gauge shall receive stronger visual prominence than secondary counters and visibly communicate low fuel. Panels, icons, type, and gauges shall be themed rather than default Godot widgets or raw shapes.
- **FR-8.3 [A3]** The side-scrolling camera shall keep the vehicle and upcoming terrain readable while displaying environment-specific parallax scenery.

## 9. Results, Records, and Replay

- **FR-9.1 [V3]** After either run-ending condition and its feedback animation, a results screen shall show at least the stage, distance reached, coins collected in that run, and whether a new personal record was set.
- **FR-9.2 [D4, A4]** Beating a stage's personal record shall trigger an unmistakable smooth celebration effect, such as animated particles, confetti, banner motion, or combined effects. The new value shall appear in the persistent leaderboard.
- **FR-9.3 [D4]** A persistent leaderboard shall list the best distance separately for each of the four stages and shall be accessible outside active driving, through stage selection, results, or a dedicated records view.
- **FR-9.4 [D4]** If a completed run satisfies a stage unlock milestone, the newly unlocked stage shall be saved and clearly announced on results or stage selection.
- **FR-9.5 [V3]** From results, the player shall be able to enter the garage, return to selection, and begin a subsequent run without restarting the application.

## 10. Visual and Animation Quality

- **FR-10.1 [A2]** All visible assets shall share one consistent illustrated or pixel-art visual language and a colourful adventurous palette; unrelated or visibly placeholder assets shall not be mixed into the presentation.
- **FR-10.2 [A3]** Vehicle sprites shall be recognisable and detailed, terrain shall have illustrated/textured surfaces and environmental details, backgrounds shall contain multiple scenery/parallax layers, collectibles shall have themed sprites, and controls and information panels shall use themed widgets.
- **FR-10.3 [A4]** Wheel motion, suspension bounce, chassis tilt, coin sparkle, fuel-canister collection, crash/flip feedback, record celebration, purchases, and scene transitions shall each animate across multiple frames using tweens, sprite animation, particles, or equivalent smooth methods. State changes shall remain logically immediate where gameplay requires it, while their visual response animates continuously.

# Acceptance Criteria

1. **AC-1 [BUILD] — Launch:** Running `godot --headless --path /workspace/game --quit-after 5` exits successfully with code 0 and no fatal errors.
2. **AC-2 [A1] — Title:** Launch displays the themed Racing Terrain Climb title over an authored rugged sunset/mid-jump scene. Play and Garage respond to input and navigate correctly; no default grey, solid-only, or placeholder title presentation is visible.
3. **AC-3 [V3] — Complete loop:** In one application session, a tester can navigate Title → select an unlocked stage and owned vehicle → drive → exhaust fuel or crash → inspect results → buy or inspect upgrades in the Garage → start another run. Every transition works and uses a fade or slide.
4. **AC-4 [M1, V2] — Vehicle physics:** On varied slopes, the wheels maintain physical terrain contact, suspension visibly compresses/rebounds, the chassis follows slope angle, and momentum launches the vehicle over a crest. Right accelerates, Left visibly decelerates, and Up/Down smoothly rotate the airborne vehicle in opposite directions.
5. **AC-5 [M2] — Fuel:** The prominent gauge decreases while driving, high/throttled driving consumes fuel faster than conservative travel, route canisters visibly refill the gauge with an animated effect, and reaching zero removes propulsion and ends the run.
6. **AC-6 [M3] — Collection and failure:** Scattered coins increment currency on contact and play a sparkle animation. Distance increases with forward progress without falling when the vehicle reverses. A sustained roof landing plays a crash/flip effect and ends the run; fuel exhaustion also ends it.
7. **AC-7 [D1] — Environments:** Selection exposes Countryside Hills, Moon Surface, Arctic Ice, and Desert Dunes. Inspection/play shows distinct authored terrain profiles, surfaces, background/parallax art, and perceptibly different friction and/or gravity behavior for all four; differences are not merely labels or colour swaps.
8. **AC-8 [D2] — Vehicles:** The Garage contains Jeep, Motorcycle, and Monster Truck with recognisably different authored sprites and displayed, perceptible differences in speed/engine output, grip, fuel efficiency, and weight-related handling. An owned vehicle can be selected and used in a run.
9. **AC-9 [D3] — Upgrades:** Engine Power, Fuel Capacity, Suspension Stiffness, and Tyre Grip each expose multiple levels and prices. A valid purchase deducts coins and persists; an invalid purchase is rejected. Comparing runs or displayed statistics shows the corresponding acceleration, capacity, suspension, or traction improvement.
10. **AC-10 [D4] — Persistence and progression:** After relaunching, purchased upgrades/vehicles, currency, unlocked stages, and each stage's best distance remain saved. Reaching a displayed prerequisite milestone unlocks the next stage. Exceeding a personal best updates only that stage's leaderboard value and plays a celebration; failing to exceed it does neither.
11. **AC-11 [V1] — HUD:** At 1280×720, fuel, distance, coins, and speed are simultaneously readable and do not overlap. Fuel is the most prominent resource display and visibly signals depletion/low state. All four displays use cohesive themed styling.
12. **AC-12 [A2, A3] — Authored presentation:** Across menus and gameplay, vehicles, terrain, backgrounds, collectibles, and UI share a coherent colourful style. Vehicles have visible chassis and wheels, terrain is textured/illustrated rather than a flat line, backgrounds contain scenery/parallax depth, and default controls or placeholder primitives are absent from the final visible presentation.
13. **AC-13 [A4] — Animation polish:** Frame-by-frame observation confirms continuous wheel rotation, suspension movement, vehicle tilt, coin sparkle, fuel pickup feedback, crash/flip feedback, new-record celebration, and faded/sliding scene changes. None of these required moments changes visually in a single-frame snap or hard cut.
