# Overview

Transit Web is a polished, playable 2D transit-network simulation for Godot 4. A run begins on a small city map with three stations and asks the player to build a network under limited resources while the city continuously grows. Stations and passengers use matching shapes as destination types. Trains automatically carry passengers over player-created colored lines, including transfers where needed. The run ends when an overcrowded station remains over capacity long enough to overflow.

The complete in-application flow is: styled title screen, map selection, active simulation, periodic resource-choice prompts, overflow and run-end summary, and the ability to begin another run without restarting the executable.

## Game Purpose

The player should experience the satisfaction of drawing a legible transit system and watching it operate, together with mounting pressure caused by new stations, increasing demand, limited lines, limited train capacity, and constrained water crossings. Success means delivering passengers efficiently and adapting the network as the city expands; failure means allowing a station to overflow. The game should reward simple, well-connected networks and make the operational consequences of every placement and reroute immediately visible.

# Functional Requirements

## 1. Application flow and run setup

- **FR-1.1 [V1, V2]** Normal startup shall display a styled title screen containing the name **Transit Web**, minimalist city-map imagery, and a clear control that leads to map selection. Gameplay shall not start before the player chooses a map.
- **FR-1.2 [D2, V1]** Map selection shall offer at least three named, visually distinct layouts. Collectively, these layouts shall include materially different geographic challenges chosen from a river requiring crossings, separated islands, a sprawling suburban distribution, and a dense urban core. Layouts shall differ in geography and play constraints, not merely initial station coordinates.
- **FR-1.3 [V2]** Choosing a map shall start a new run on that layout and initialize all counters, resources, stations, passengers, trains, timers, and score statistics for that run.
- **FR-1.4 [D1]** Every run shall begin with exactly three stations: one circle, one triangle, and one square, positioned so that the player can create a valid initial route.
- **FR-1.5 [V2]** The title, map selection, gameplay, resource-choice prompt, run-end screen, and return/retry flow shall all be reachable without restarting the executable.

## 2. Stations, destination types, and city growth

- **FR-2.1 [D1]** The game shall support five station/destination types: circle, triangle, square, diamond, and star. Each type shall have its own authored, immediately distinguishable station artwork; text labels or color differences alone are insufficient.
- **FR-2.2 [D1, D4]** New stations shall appear automatically at intervals during an active run. Spawn positions shall remain inside the playable map, shall not overlap existing stations or UI, and shall respect the selected layout's usable land/island areas.
- **FR-2.3 [D4]** City growth shall escalate with elapsed run time by increasing passenger generation rate and introducing additional stations. Diamond and star stations shall enter after the three starting types so later passengers can require longer journeys or transfers.
- **FR-2.4 [D4]** Every generated passenger shall request a destination type different from the shape of its origin station, and at least one station of that destination type shall exist when the passenger is generated.
- **FR-2.5 [A3, V4]** A newly spawned station shall enter with a visible appearance animation or fanfare that draws attention without pausing the simulation.

## 3. Line creation and editing

- **FR-3.1 [M1]** The player shall create a transit line by selecting an available line resource and clicking stations in sequence. The first click starts a draft; each subsequent distinct station extends it. A committed line shall contain at least two stations.
- **FR-3.2 [M1, V4]** During drafting, the route shall visibly form between selected stations. A committed line shall display a continuous, uniquely colored route through its ordered station sequence and shall immediately spawn or activate a train on that route.
- **FR-3.3 [M4]** Starting a new line shall consume one available line resource. The player shall be prevented from creating another line when no line resource is available, and the HUD shall explain the unavailable action visually.
- **FR-3.4 [M1]** A line may serve more than two stations. Trains shall traverse the stations in route order and reverse direction at each endpoint; a station may belong to multiple lines and thereby act as a transfer point.
- **FR-3.5 [M5]** The player shall be able to select an existing line and add, remove, or reorder its served stations at any time during active gameplay, provided the resulting line still contains at least two stations and obeys crossing rules.
- **FR-3.6 [M5]** On a committed reroute, trains shall transition from their current position to the revised route without teleporting visibly, duplicating, becoming stranded, or being deleted. Waiting and onboard passengers shall be retained and shall recompute valid journeys using the revised network; no passenger may disappear except through a successful delivery.
- **FR-3.7 [M5]** Editing feedback shall distinguish the existing route, the proposed route, valid stations, and invalid edits. Canceling an edit shall restore the route without consuming resources or changing simulation state.

## 4. Geography and tunnels

- **FR-4.1 [D2, M4]** Water shall be a visible geographic obstacle. A route segment that crosses a river or open water shall require one available tunnel resource; a segment entirely on connected land shall not.
- **FR-4.2 [M4]** Committing a new water-crossing segment shall consume one tunnel. If insufficient tunnels are available, the segment shall be rejected before commitment and shown as invalid. Removing that crossing from the network shall return its tunnel to the available pool.
- **FR-4.3 [D2]** Island and river layouts shall provide enough initial geography and resources for at least one legal network, while still making tunnels strategically scarce.

## 5. Trains, carriages, and passenger simulation

- **FR-5.1 [M1, A3]** Every active line shall operate at least one clearly visible train that continuously glides along the displayed route, stops at served stations, and changes direction at endpoints.
- **FR-5.2 [M2]** Passengers shall spawn in station waiting areas as small authored icons whose shape identifies their requested destination type. Waiting passengers shall remain visible and count toward station occupancy.
- **FR-5.3 [M2]** At each stop, a train shall first disembark passengers whose destination matches the current station and passengers transferring to a better line, then board eligible waiting passengers up to its remaining capacity.
- **FR-5.4 [M2, M5]** Passenger routing shall use the currently connected line network. It shall support direct trips and transfers at stations shared by multiple lines. Passengers with no current route shall wait at their origin or transfer station until a route becomes available.
- **FR-5.5 [M2]** A passenger is delivered only upon disembarking at any station whose type matches the passenger's destination shape. Delivery shall remove that passenger and increment the run's delivered-passenger total exactly once.
- **FR-5.6 [M4]** Trains shall have finite passenger capacity. Assigning an additional carriage to a chosen existing line shall permanently increase that line's train capacity for the current run; it shall not create unlimited capacity.
- **FR-5.7 [V4, A3]** Boarding and alighting shall have visible motion or transition feedback between station and train rather than changing counters silently.

## 6. Scarce resources and periodic grants

- **FR-6.1 [M4]** The gameplay HUD shall continuously show available lines, unassigned carriages, and tunnels. Each shall be a finite integer quantity, and actions shall never reduce a resource below zero.
- **FR-6.2 [M4, D3]** At recurring progression milestones, the simulation shall present a resource grant and require the player to choose one offered reward before continuing. Grants shall continue to recur throughout a surviving run.
- **FR-6.3 [D3]** Grant choices shall include these meaningful reward types across a run: one additional line, one additional carriage assignable to an existing line, one tunnel, and an interchange upgrade assignable to a station.
- **FR-6.4 [D3]** An interchange upgrade shall increase the selected station's passenger-handling resilience by increasing its waiting capacity and shall be visibly represented on that station. A carriage or interchange reward that needs a target shall not be finalized until the player selects a valid line or station.
- **FR-6.5 [V2, V4]** A grant shall appear as a themed, animated overlay with distinct illustrated choices. The overlay shall prevent accidental map edits while the choice is being made and shall clearly animate or confirm the selected reward before gameplay resumes.

## 7. Overcrowding, loss, and run statistics

- **FR-7.1 [M3]** Every station shall have a finite waiting-passenger capacity. When its waiting count reaches the warning threshold, the station shall enter an overcrowding warning state and begin an overflow countdown.
- **FR-7.2 [M3, V3, V4]** A warning station shall pulse or flash visibly and show countdown progress. If its waiting count falls below the warning threshold before the countdown completes, the countdown shall cancel and the station shall return to normal.
- **FR-7.3 [M3]** If a station remains at or above the threshold until its countdown completes, it shall overflow and immediately end the run. The player shall no longer be able to edit the network or advance the simulation after run end.
- **FR-7.4 [D5]** During a run, the game shall track elapsed days survived, successfully delivered passengers, lines used, and network efficiency. Efficiency shall be a consistent percentage derived from delivered passengers relative to all passengers that completed or are still attempting trips; its denominator and zero-passenger handling shall be deterministic.
- **FR-7.5 [D5, V2]** The run-end screen shall identify overflow as the loss reason and display all four final statistics: days survived, passengers delivered, network efficiency, and lines used. It shall offer controls to retry and to return to map selection or the title flow.

## 8. Visual presentation and usability

- **FR-8.1 [A1, A2]** Title screens, maps, stations, trains, passengers, geographic features, routes, panels, and icons shall share a coherent minimalist transit-map art direction and palette.
- **FR-8.2 [M1, M2, M3, D1, D2, D3, A1, A2]** Primary game elements and content variants shall use real authored raster, vector, illustrated, or pixel-art assets. Programmatic primitives, solid-color fills, text labels, or default Godot controls shall not be the sole visual representation of stations, trains, passengers, geography, grant choices, or core UI.
- **FR-8.3 [V3]** The gameplay view shall simultaneously keep stations, colored lines, trains, waiting passenger icons/counts, the resource HUD, day/delivery statistics, and any overcrowding warning readable. HUD panels shall occupy reserved screen regions and shall not cover interactive stations.
- **FR-8.4 [A4]** All menus, buttons, prompts, counters, and panels shall use a custom Godot theme, clean typography, transit-style icons, and authored panel treatments; raw default Godot widgets shall not remain visible.
- **FR-8.5 [A3, V4]** Route drawing, train movement, boarding/alighting, station arrival, overcrowding, and resource grants shall each animate. Animation shall preserve state readability and shall not delay or discard input after the animation completes.
- **FR-8.6 [V3]** Line colors shall remain distinguishable from one another and from map geography. Shape, iconography, or another non-color cue shall communicate station type, warnings, and resource identity so these states do not depend on color alone.

## 9. Runtime and integrity

- **FR-9.1 [BUILD]** The delivered project shall be a Godot 4 project located at `/workspace/game/` and shall launch successfully with `godot --headless --path /workspace/game --quit-after 5`, exit with status 0, and emit no fatal errors.
- **FR-9.2** Starting a new run shall not retain passengers, upgrades, resource quantities, timers, routes, trains, or statistics from the previous run.
- **FR-9.3** Simulation state shall remain internally consistent during line creation, rerouting, resource assignment, map transitions, and run end: resources cannot become negative, passengers cannot be duplicated or lost, and each visible train shall belong to an active line.

# Acceptance Criteria

- **AC-1 [V1, V2]** Launching the game displays a fully styled Transit Web title screen with city-map artwork. The player can select among at least three geographically distinct maps, start a run, encounter a grant prompt, reach a run-end screen, and start or select another run without relaunching.
- **AC-2 [D1, D2, D4]** A new run visibly starts with circle, triangle, and square stations. Continued play produces additional stations and increased passenger demand, and eventually introduces authored diamond and star variants. River/island maps constrain crossings with visible water rather than differing only in station placement.
- **AC-3 [M1, V4]** Clicking two or more stations in sequence visibly draws and commits a uniquely colored route, consumes a line resource, and results in an animated train traveling the complete route in both directions. Attempting this with no available line is rejected with feedback.
- **AC-4 [M2]** Passengers visibly spawn with destination-shape icons, board a train only when capacity and a valid journey permit, transfer when required, and visibly alight at a matching station. Each successful arrival increments deliveries once; an unreachable passenger waits without disappearing.
- **AC-5 [M3]** Filling a station to its threshold starts a clearly visible pulse/flash and countdown. Reducing the queue cancels the danger state; leaving it crowded through the countdown ends the run and opens the summary.
- **AC-6 [M4, D3]** Lines, carriage capacity, and tunnels are finite and displayed. Periodic animated prompts make the player choose among resource types over the course of play, including a line, carriage, tunnel, and interchange upgrade; the chosen benefit is applied to the correct resource or target.
- **AC-7 [M5]** An existing route can be edited after placement. Following commitment, its train transitions smoothly onto the revised path and all waiting/onboard passengers remain present and use recalculated routes, with no visual jump, duplication, or loss.
- **AC-8 [D2, M4]** A proposed water crossing is visibly invalid when no tunnel is available. With a tunnel, committing it consumes exactly one; removing it returns exactly one.
- **AC-9 [D5]** Overflow leads to a themed summary that shows days survived, passengers delivered, network efficiency, and lines used, with functioning retry and navigation controls.
- **AC-10 [V3, A1, A2, A4]** At normal gameplay scale, the player can identify every station type, route, moving train, passenger destination/count, resource count, and warning without overlapping UI. All major elements use cohesive authored art and styled widgets rather than raw controls or untextured geometric placeholders.
- **AC-11 [A3, V4]** Visual observation confirms distinct animation for line drawing, train travel, boarding/alighting, new-station arrival, station overcrowding, and grant presentation.
- **AC-12 [BUILD]** Running `godot --headless --path /workspace/game --quit-after 5` completes with exit code 0 and no fatal error, and starting a subsequent run resets all prior run state.
