# Overview

Air Control is a complete 2D air traffic control micro-game built in Godot 4. It presents a polished, radar-style top-down view in which the player directs multiple incoming aircraft to assigned runways while responding to traffic conflicts and changing weather. The playable campaign contains at least 12 levels distributed across three visually and mechanically distinct airports.

The game must launch successfully as a Godot project from `/workspace/game/`, show a themed title screen during normal startup, and support the entire title-to-campaign-to-gameplay-to-summary flow without requiring the executable to restart.

## Game Purpose

The player acts as an air traffic controller. The central challenge is to draw and revise safe flight paths under increasing time pressure so that aircraft with different movement characteristics land on their assigned runways. The player must prevent collisions and escaped aircraft, react to fog, storms, and crosswinds, and balance safe routing with efficient routing to earn points and complete campaign levels.

# Functional Requirements

## 1. Application Flow and Campaign

- Normal startup must open a styled, control-tower-themed title screen that displays the name **Air Control**, aviation/control-tower imagery, and a clear action for entering airport selection. [V1]
- Airport and level selection must show campaign availability and progress for at least 12 playable levels across at least three airports. Selecting an available level must enter its radar gameplay view. [D1, D4, V1, V2]
- The continuous application flow must be: title screen → airport/level selection → radar gameplay → level summary → upgrade/next-level or selection screen. All transitions must occur without restarting the executable and must maintain a visually coherent presentation. [V2]
- Campaign difficulty must escalate through a combination of increasing simultaneous traffic, introduction of additional aircraft types, more complex or frequent weather effects, and tighter arrival or completion timing. Progression must not consist solely of increasing aircraft count. [D4]
- Each of the three airports must have a different runway configuration, surrounding terrain artwork, and traffic pattern. Differences must be visible in layout and authored assets, not only airport names, labels, or palette swaps. [D1]

## 2. Radar Gameplay View

- The gameplay view must depict a stylized top-down airport and surrounding controlled airspace, including runways, taxiways, terminal or airport buildings, terrain features, and the playable airspace boundary. [A1, A2]
- The radar view must simultaneously communicate aircraft positions, callsigns, aircraft types, assigned destination runways, player-drawn paths, runway availability, and active weather zones. Labels and indicators must remain readable and be positioned to avoid obscuring essential aircraft or route information. [V3]
- A control-panel-styled HUD must continuously show at least the current score, remaining lives, level identity or progress, landed-aircraft count, and active weather or runway status. Interactive controls and panels must use a consistent radar/aviation visual theme rather than unmodified Godot widgets. [A4]
- A radar sweep must animate across or around the radar display without preventing the player from reading or interacting with aircraft and paths. [A3]

## 3. Aircraft Arrivals and Types

- Levels must spawn multiple aircraft concurrently from positions on the edges of the controlled airspace. The system must support overlapping arrivals so the player must manage several active routes at once. [M3]
- Every aircraft must display a unique callsign, a visually readable type, and an unambiguous indicator linking it to its assigned destination runway. [M3, V3]
- The game must include at least four distinct aircraft types: small propeller aircraft, commercial jet, cargo aircraft, and helicopter. Each type must have its own authored sprite or illustration and must differ from at least one other type in speed and at least one handling characteristic, such as turn rate, acceleration/deceleration, or waypoint-following agility. Color-only variations with identical behavior do not satisfy this requirement. [D2, A2]
- Aircraft must enter with type-appropriate speeds and move smoothly over time. Their callsigns and destination assignments must remain associated with them while active. [M3, A3]

## 4. Path Drawing and Flight Control

- The player must be able to select an active aircraft and click/touch-drag through the airspace to create an ordered route of waypoints beginning at that aircraft. The route must be visible while it is being drawn and after it is committed. [M1, V4]
- A routed aircraft must turn and move through the drawn waypoints in order at its own type-specific speed and handling rate. Replacing or revising a route must change the aircraft's subsequent movement. [M1, D2]
- The route display must clearly identify which aircraft it controls and allow the player to distinguish simultaneous routes. The path and its destination must not conceal safety-critical labels or warnings. [V3]
- If the speed-control upgrade has been unlocked, the player must receive visible controls for changing an aircraft's commanded speed, and the aircraft's actual movement speed must respond to the command within its type-specific limits. [D3]

## 5. Runways, Landing, Score, and Lives

- Each aircraft must be assigned to a specific runway. A successful landing occurs only when it reaches an available assigned runway through a valid approach; reaching a different or closed runway must not award a successful landing. [M4, M5]
- A successful landing must remove the aircraft from active traffic through an animated landing sequence, increase the landed count, award visible score points, and provide a visible celebratory response. [M4, V4, A3]
- If an aircraft exits the playable airspace without landing, the game must remove that aircraft and deduct one life. [M4]
- A collision must remove or disable the involved aircraft, show a visible crash/impact effect, and deduct at least one life. It must never be treated as a successful landing. [M2, M4, V4]
- When remaining lives reach zero, the level must enter a failed state, stop normal traffic resolution, and offer a clear retry or return-to-selection action. [M4, V2]
- A level must have an explicit completion target, such as safely landing a defined number of aircraft. Reaching it with at least one life remaining must end the level successfully and open the level summary. [M4, D5]

## 6. Separation and Collision Safety

- The game must continuously evaluate separation between every pair of active aircraft. A defined warning distance greater than the collision distance must trigger a near-miss/proximity warning before physical overlap or collision. [M2]
- While aircraft are inside the warning distance, the affected aircraft and/or their warning indicators must visibly flash or pulse. The warning must identify the conflicting aircraft clearly enough for the player to reroute them. [M2, V4, A3]
- Entering warning distance must increment the level's near-miss count once per distinct conflict episode; remaining inside the same warning condition must not increment it every frame. The conflict becomes eligible to count again only after separation has been restored and a new warning episode begins. [D5]
- Reaching the smaller collision threshold must produce the collision consequences defined above. Warning-only proximity must not deduct a life unless it progresses to a collision. [M2, M4]

## 7. Weather Events

- Gameplay must support all three weather event types: fog, storms, and crosswinds. Events must activate dynamically during applicable levels, be announced visibly, and have an observable gameplay effect. [M5, V4]
- Fog must reduce radar visibility, for example by obscuring parts of the airspace or reducing how early aircraft or route information is shown. It must not make all essential interaction permanently impossible. [M5]
- Storms must create visible no-fly zones. Aircraft routes entering an active storm zone must incur an observable adverse effect, such as forced deviation, reduced handling, or a safety/efficiency penalty, so the player has a reason to route around the zone. [M5]
- Crosswinds must make one or more indicated runways temporarily unavailable. Aircraft assigned to an affected runway must require rerouting or waiting until availability changes; closed runways must visibly display their status. [M5]
- Weather zones and icons must use authored visual assets and animate into, across, or out of the map. Active zones must be distinguishable from routes, runways, and normal terrain. [V3, V4, A2, A3]
- The game must track which weather event types were encountered and successfully handled during the level for presentation in the level summary. [D5]

## 8. Upgrades

- Between levels, the player must be offered a persistent upgrade choice. The campaign must provide at least four distinct functional upgrades selected from: additional runways, weather radar, speed-control commands, expanded airspace boundary, and emergency landing pads. [D3]
- Every offered upgrade must create an observable gameplay change in subsequent applicable levels. Required effects are: an additional-runway upgrade adds a usable runway; weather radar provides earlier or clearer weather information; speed control exposes effective speed commands; expanded airspace increases the usable routing boundary; and an emergency landing pad, if offered, provides a functional alternative landing destination under its stated conditions. [D3]
- Upgrade choices must be presented with distinct themed icons or illustrations and a concise description of their concrete effect. They must not be inert text-only entries. [D3, A4]

## 9. Level Summary and Progression Outcome

- Every completed level must show a styled summary before further progression. The summary must display: planes landed, near-misses, an efficiency rating, and the weather events handled. [D5]
- The efficiency rating must be derived from recorded play performance, such as route length, landing time, safety events, or another disclosed combination, and must vary when those inputs vary. It must not be a fixed decorative value. [D5]
- The summary must clearly distinguish success from failure and provide context-appropriate navigation: successful completion permits upgrade/next-level progression or return to selection; failure permits retry or return to selection. [D5, V2]

## 10. Visual and Animation Requirements

- The title screen, airport maps, aircraft, runways, buildings, terrain, weather, menus, HUD, and summary must share a coherent aviation-control/radar art direction and palette. [A1]
- Aircraft types, runways, terminal buildings, weather icons/zones, and terrain features must be rendered with real authored sprite, pixel-art, or illustrated assets that remain recognizable at gameplay scale. Primary visual elements must not be represented only by solid-color rectangles, untextured geometry, programmatic shapes, or default controls. [M1–M5, D1–D5, V1–V4, A1, A2, A4]
- Motion and feedback must include smooth aircraft path following, drifting or transitioning weather, pulsing proximity warnings, animated landing feedback, crash impact effects, and an animated radar sweep. [V4, A3]
- Visual feedback must occur at the moment the associated state changes: a path appears during drawing, landing feedback follows a valid landing, warnings persist only for active conflicts, crash effects follow a collision, and weather transitions accompany event activation or removal. [V4]

# Acceptance Criteria

1. **Build and startup:** Running `godot --headless --path /workspace/game --quit-after 5` exits with code 0 and no fatal errors. A normal graphical launch begins at the styled Air Control title screen. [BUILD, V1]
2. **Complete navigation:** A tester can navigate from title screen to one of three airport campaign selections, start a level, play it to success or failure, view the level summary, and proceed or return without restarting the application. [V2]
3. **Route control:** With at least two aircraft active, the tester can drag a visible waypoint path from each aircraft; each aircraft then follows its own route in waypoint order toward its indicated assigned runway. [M1, M3]
4. **Traffic variety:** The campaign visibly includes small propeller, commercial jet, cargo, and helicopter aircraft with distinct authored designs, different speeds, and differing handling behavior. Multiple aircraft can be active simultaneously and enter from airspace edges with callsigns and runway destinations. [M3, D2]
5. **Safety behavior:** Bringing two aircraft inside warning range produces an identifying pulsing/flashing warning and one near-miss record for that conflict episode. Bringing them inside collision range produces a crash effect, costs life, and can cause level failure. [M2, M4]
6. **Landing and escape outcomes:** Guiding an aircraft through a valid approach to its open assigned runway animates a landing, awards score, and increments landed count. Letting an aircraft leave the boundary without landing costs a life. Zero lives produces a clear failed state. [M4]
7. **Weather behavior:** During campaign play, fog visibly reduces information/visibility, a storm produces a consequential no-fly zone, and crosswinds visibly close at least one runway. Weather activation is animated or transitioned, and encountered/handled events are recorded. [M5, V4]
8. **Distinct airports and progression:** At least 12 selectable/playable levels span three airports whose runway layouts, terrain art, and traffic patterns differ. Later content adds traffic pressure, aircraft types, weather complexity, and tighter timing rather than changing only aircraft count. [D1, D4]
9. **Effective upgrades:** Between levels, at least four illustrated upgrade options are available across the campaign, and selecting each option produces its described observable change during later applicable gameplay. [D3]
10. **Complete summary:** Level completion opens a styled summary showing planes landed, near-misses, a performance-derived efficiency rating, and weather events handled, with working progression/navigation actions. [D5]
11. **Readable radar:** During a crowded level, a tester can identify every aircraft's position, callsign, type, assignment, and path, as well as runway status and weather zones, without persistent safety-critical overlap. [V3]
12. **Authored presentation:** The game consistently uses authored sprites/illustrations and themed control-panel widgets for primary game objects and screens; default Godot UI and bare programmatic shapes do not dominate the presentation. Aircraft movement, weather drift/transitions, warnings, landings, crashes, and radar sweep all visibly animate. [A1, A2, A3, A4]
