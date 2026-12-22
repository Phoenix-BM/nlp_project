# Overview

Signal Rail Dispatcher shall be a complete, compact 2D railway dispatch game built in Godot 4 and runnable as a polished vertical slice. The player shall manage a schematic railway board from a signal-box-themed interface, routing multiple scheduled trains by operating junction switches and stop/go signals. The game shall begin at a manageable pace, introduce overlapping and higher-priority services over time, and end with a performance summary.

The implementation shall use a coherent set of authored visual assets for the railway board, trains, stations, signals, switches, interface panels, title screen, and result screen. Gameplay-critical objects shall not be presented solely as default Godot controls, untextured primitive geometry, or debug wireframes.

## Game Purpose

The game shall create a control-room puzzle centered on quiet mastery under mounting time pressure. The player's goal is to deliver each train to its assigned destination as close to schedule as possible while preventing unsafe section conflicts. Holding a train at a red signal shall provide planning time but increase that service's delay; releasing a train and setting a switch shall commit routing decisions whose effects continue as the train moves.

# Functional Requirements

## 1. Application Flow and Game States

- **FR-1.1 — Title state:** On launch, the game shall display a styled title screen named **Signal Rail Dispatcher** with railway signal-box or control-room visual theming and a clearly operable control to start a shift.
- **FR-1.2 — Shift transition:** Starting a shift shall transition into the playable dispatch board without restarting the executable or exposing a debug/test scene.
- **FR-1.3 — Active shift:** The active shift shall include moving trains, operable signals and switches, a readable timetable or equivalent schedule display, a shift timer or deadline, and performance/status feedback.
- **FR-1.4 — Shift completion:** The shift shall end after a defined completion condition, such as the schedule expiring or all scheduled services being resolved. The game shall then transition to a result screen.
- **FR-1.5 — Results navigation:** The result screen shall offer both **Retry**, which starts a fresh shift with all gameplay state reset, and **Title**, which returns to the title screen. Neither action shall require restarting the application.

## 2. Railway Board and Track Network

- **FR-2.1 — Network layout:** The play area shall show a compact, designed schematic railway network containing multiple named or otherwise distinct stations, multiple track sections, entry points, destination points, and at least two operable branching junctions, switches, or sidings. The network shall not be a single unbranched straight line.
- **FR-2.2 — Authored schematic:** Tracks shall use clean, intentional line work; stations shall have distinct illustrated shapes or icons; and junction geometry shall make every available branch readable. The network shall look like finished schematic-board art rather than a debug wireframe.
- **FR-2.3 — Section model:** The network shall be divided into discrete track sections used for routing, signal control, and occupancy/conflict evaluation.
- **FR-2.4 — Route visibility:** The currently selected branch at every operable switch shall be visible through an animated blade position, route arrow, illuminated route, highlighted rail segment, or equivalent styled indicator.
- **FR-2.5 — Occupancy visibility:** Occupied, reserved, blocked, or unsafe sections shall be distinguishable from clear sections through themed occupancy lights, track illumination, or another persistent visual state.

## 3. Trains and Services

- **FR-3.1 — Continuous movement:** Trains shall enter from defined entry points and move smoothly along connected rails over time. They shall remain constrained to the track geometry and shall not teleport between network nodes.
- **FR-3.2 — Service identities:** The schedule shall contain at least three mechanically distinct service identities, such as local, express, and freight. Each identity shall differ in priority, required station stops or destination requirements so that services create genuine routing trade-offs.
- **FR-3.3 — Visual distinction:** Each service identity shall have an authored train sprite or icon with a distinct silhouette and/or illustrated details, supported by consistent color coding. Identity shall not rely only on text, a color-swapped primitive, or identical dots/squares.
- **FR-3.4 — Train information:** For every active or upcoming train, the interface shall communicate its identity, service type, priority, destination, scheduled requirement, and current on-time/delayed status.
- **FR-3.5 — Destination resolution:** A train reaching its required destination shall be removed from active routing, recorded as arrived, and scored against its schedule. Reaching a wrong destination or missing a required station shall not count as a successful on-time completion and shall produce clear feedback.

## 4. Switch Operation and Routing

- **FR-4.1 — Player operation:** The player shall be able to click or otherwise directly operate each switch control during the active shift.
- **FR-4.2 — State change:** Operating a switch shall toggle it between its available branches and immediately update the visible switch blade, route arrow, or highlighted route.
- **FR-4.3 — Movement consequence:** A train subsequently entering that junction shall follow the branch selected by the switch rather than a fixed or previously selected route.
- **FR-4.4 — Committed path:** Once a train has entered or committed to a junction/section, changing the switch shall not teleport it or redirect it discontinuously. The new setting shall apply only when the train can safely take that route.
- **FR-4.5 — Switch feedback:** A switch change shall include a brief, readable animation or transition and may include a concise sound cue, while preserving an unambiguous final state.

## 5. Signal Operation

- **FR-5.1 — Signal states:** Controllable signals shall have visibly distinct red/stop and green/go states using styled signal artwork.
- **FR-5.2 — Player operation:** The player shall be able to toggle controllable signals during the active shift.
- **FR-5.3 — Stop behavior:** A train approaching a red signal shall decelerate or stop before passing the signal and remain waiting without entering the protected section.
- **FR-5.4 — Release behavior:** Changing the signal to green shall release a waiting train when the protected route is safe, and the train shall visibly resume movement.
- **FR-5.5 — Protected entry:** A green signal shall not permit silent unsafe entry into an occupied or otherwise blocked section. The safety system shall retain the stop state, reject the release, or create an explicit incident response.
- **FR-5.6 — Signal feedback:** Signal changes shall include a visible lamp transition or animation. Train stopping and restarting shall be observable on the board.

## 6. Section Safety, Conflicts, and Incidents

- **FR-6.1 — Conflict detection:** Before or while trains enter shared sections, the game shall evaluate occupancy/reservation conflicts so that two trains cannot silently overlap on the same section.
- **FR-6.2 — Safe blocking:** Under normal operation, an occupied section shall block another train's entry, with the affected train stopping at the protecting signal or boundary.
- **FR-6.3 — Warning:** An imminent or attempted conflict shall draw attention through a visible warning, occupancy-light change, route highlight, and/or concise alert. The warning shall identify the relevant location without obscuring the board.
- **FR-6.4 — Gameplay consequence:** Unsafe dispatch decisions shall have a gameplay consequence beyond text alone, such as an enforced stop, additional delay, a recorded incident, a score penalty, or an incident state.
- **FR-6.5 — Incident accounting:** The game shall track incidents caused and/or conflicts avoided for display on the result screen.

## 7. Timetable, Delay, and Escalation

- **FR-7.1 — Visible schedule pressure:** The active shift shall show a shift timer, train deadlines, a timetable, or a combination of these. The player shall be able to determine whether each service is on time or delayed.
- **FR-7.2 — Dynamic lateness:** A service's displayed lateness shall update as time passes while it waits or travels, and its final punctuality shall be evaluated when it arrives or the shift ends.
- **FR-7.3 — Holding trade-off:** Holding a train at red shall prevent its movement while time continues to advance, causing delay when the service exceeds its schedule.
- **FR-7.4 — Priority trade-off:** At least one higher-priority or more time-sensitive service, such as an express, shall impose a stricter scheduling cost or priority than another service, forcing the player to choose sequencing rather than treating all trains identically.
- **FR-7.5 — Escalation:** The shift shall contain multiple routing decisions and increase dispatch pressure over time. Later play shall introduce more simultaneous trains, tighter arrival spacing, an urgent service, delayed arrivals, a blocked section, or an equivalent distinct escalation that creates additional conflicts.
- **FR-7.6 — Escalation readability:** New phases, urgent services, or blocked-section events shall receive visual presentation that is distinguishable through authored icons, train art, board treatment, or styled alerts rather than text alone.

## 8. HUD and Player Feedback

- **FR-8.1 — Decision information:** During play, the HUD and board together shall clearly expose active route settings, signal states, occupied/unsafe sections, station goals, train identity and priority, destinations, and on-time/delay status.
- **FR-8.2 — Styled interface:** HUD panels, controls, typography, indicators, and icons shall use the same railway control-room art direction as the game screens. Raw default Godot widgets shall not dominate the presentation.
- **FR-8.3 — Arrival feedback:** A successful arrival shall produce an immediate visual cue and update the timetable/status display and performance counters. A late or incorrect arrival shall be visibly differentiated.
- **FR-8.4 — Conflict feedback:** Conflict warnings and incidents shall use attention-getting animation, illumination, and/or sound while keeping tracks, trains, and controls readable.
- **FR-8.5 — Persistent clarity:** Critical state shall not depend solely on transient animation or sound; the final switch position, signal color, occupancy state, and train status shall remain visibly readable.

## 9. Results and Performance Reporting

- **FR-9.1 — Summary content:** At shift end, the result screen shall report at minimum on-time arrivals, delays or late arrivals, and incidents avoided and/or caused.
- **FR-9.2 — Overall performance:** The result screen shall present an overall performance measure, such as a score, rating, or rank, derived from punctuality and safety outcomes.
- **FR-9.3 — Complete accounting:** Every scheduled service shall be reflected in the end-of-shift outcome as arrived on time, arrived late, unresolved, misrouted, or otherwise explicitly accounted for.

## 10. Presentation and Technical Quality

- **FR-10.1 — Cohesive art direction:** Title, dispatch board, tracks, stations, trains, signals, switches, HUD, alerts, and results shall share a deliberate palette, typography, iconography, line weight, and signal-box/control-room theme.
- **FR-10.2 — Authored assets:** Gameplay mechanics and information shall be presented with real illustrated, pixel-art, or otherwise authored assets. Programmatic shapes and solid fills may support layout or effects but shall not be the sole representation of tracks, trains, controls, service variants, or major screens.
- **FR-10.3 — Animation:** Trains shall move smoothly; switch and signal changes shall animate or transition; and arrivals and warnings shall have short, legible feedback animations.
- **FR-10.4 — Legibility:** Animation and warnings shall not conceal the route network or prevent operation of nearby signals and switches.
- **FR-10.5 — Runtime:** The Godot 4 project shall launch from `/workspace/game/` using `godot --headless --path /workspace/game --quit-after 5`, exit successfully, and emit no fatal errors.

# Acceptance Criteria

- **AC-M1 — Railway network and motion (M1):** During a shift, the player can observe authored schematic art containing multiple stations and sections, at least two branch/siding controls, and at least one train moving continuously along the rails.
- **AC-M2 — Effective switches (M2):** When the player changes a switch before a train reaches its junction, the indicated route visibly changes and the train takes the newly selected branch.
- **AC-M3 — Effective signals (M3):** A train approaching red stops before the protected section and waits; after the player changes the signal to green and the route is safe, that same train resumes travel.
- **AC-M4 — Conflict handling (M4):** Attempting to route two trains into the same section produces a visible occupancy/conflict response and a gameplay consequence; the trains never overlap silently.
- **AC-D1 — Schedule pressure (D1):** The shift/timetable display changes over time, waiting increases a train's lateness, and the interface distinguishes on-time from delayed services.
- **AC-D2 — Service variety (D2):** At least three services can be identified at a glance by distinct authored train art, and their priority or stopping/destination rules differ enough to affect dispatch order.
- **AC-D3 — Escalating shift (D3):** A single playthrough requires multiple routing decisions, and a later portion visibly increases pressure through additional density, urgency, delay, blockage, or an equivalent mechanic.
- **AC-D4 — End summary (D4):** Completing the shift displays punctuality, delay, and safety/incident results plus overall performance; Retry and Title both work without relaunching the executable.
- **AC-V1 — Informed decisions (V1):** Without guessing, the player can determine each active train's identity, priority, destination, and timing state, plus the relevant route, signal, and occupancy states, from the styled board and HUD.
- **AC-V2 — Complete flow (V2):** A tester can traverse title → shift → active routing → results → retry or title as a cohesive game flow with no broken or debug-only transitions.
- **AC-V3 — Action feedback (V3):** Switch clicks visibly alter the route, signal clicks visibly change lamps, trains visibly stop/start in response, and arrivals and conflicts each produce an immediate cue.
- **AC-A1 — Unified presentation (A1):** All major screens and gameplay elements visibly share one authored railway control-room art direction, with no screen dominated by default widgets or mismatched placeholders.
- **AC-A2 — Designed schematic (A2):** Tracks, stations, and junctions have clean, styled, readily distinguishable artwork and do not read as raw rectangles, single-pixel debug lines, or an unthemed wireframe.
- **AC-A3 — Distinct train art (A3):** Each of the three or more service types uses a recognizable authored sprite/icon silhouette or illustrated detail set, not merely identical geometric markers with different labels or colors.
- **AC-A4 — Animated legibility (A4):** Trains move smoothly; switches and signals transition visibly; arrivals provide feedback; and warnings attract attention without obscuring the playable map.
- **AC-BUILD — Launch gate:** Running `godot --headless --path /workspace/game --quit-after 5` exits with code 0 and reports no fatal errors.
