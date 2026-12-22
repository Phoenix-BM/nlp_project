# Overview

**Submarine Pressure Rescue** is a compact, complete submarine damage-control and rescue simulation for Godot 4. The player commands a damaged rescue submarine descending toward crush depth while managing flooding, hull pressure, oxygen, limited electrical power, crew availability, injuries, and navigation toward a rescue beacon.

The game shall present a coherent, authored industrial-survival experience rather than a prototype or abstract dashboard. Its title screen, briefing, playable submarine cross-section, transitions, and outcome screens shall use a consistent dark maritime palette, warning-light language, blue sonar effects, typography, icons, and visual hierarchy. Illustrated or pixel-art assets shall be used for the vessel, compartments, machinery, crew, water, alarms, sonar, HUD, and results; critical presentation shall not rely primarily on default Godot controls, plain solid rectangles, or untextured geometry.

The required player journey is: title screen, mission briefing, active mission with escalating failures, and either rescue success or defeat, followed by an option to navigate away from the result screen and play again or return to the title screen.

## Game Purpose

The game shall create the fantasy of desperate but competent leadership under constrained resources. The player must repeatedly identify the most urgent threat, assign limited crew, operate or power systems, and accept that solving one problem can worsen another. The objective is to keep the submarine and as many crew members as possible alive until it reaches the rescue beacon and is stabilized. The player loses if the hull collapses, oxygen is depleted, or evacuation fails.

# Functional Requirements

## Screens and Mission Flow

- The title screen shall identify the game as **Submarine Pressure Rescue** and include themed submarine hull artwork, an emergency-signal treatment, and a clear control for starting the mission flow.
- Starting from the title shall open a mission briefing before active play. The briefing shall state the rescue objective, introduce the crew roster, summarize the initial damage state, and provide a clear control to begin the mission.
- Beginning the mission shall enter the active damage-control view. The simulation shall not require the player to infer that it has started: mission status and live indicators shall visibly update.
- The active mission shall end in exactly one of two outcome classes: rescue success or defeat. Success occurs after the vessel reaches the beacon and is stabilized. Defeat occurs after hull collapse, oxygen depletion, or failed evacuation.
- Both result types shall be styled consistently with the rest of the game and shall provide working navigation to retry the mission or return to the title screen.

## Active Mission Interface

- The primary play view shall depict an authored side-on or cutaway submarine interior with connected compartments, bulkheads, operable doors, pipes, lights, meters, and room-specific machinery. It shall read spatially as a working submarine rather than as an empty grid or list of labels.
- At least five mechanically distinct compartments or vessel systems shall be present. They shall draw from roles such as bridge, engine or reactor, pump room, med bay, ballast, sonar, and airlock. Each represented role shall differ in function, hazards, available orders, or consequences when disabled; labels alone do not satisfy this distinction.
- Every compartment shall expose its relevant live state, including water level, pressure, oxygen, and damage or hull condition. Where a value does not apply to a room, the interface shall clearly communicate that rather than showing a misleading value.
- The HUD shall show vessel-wide hull integrity, oxygen, available or allocated power, mission status, and rescue-beacon progress. Crew location, condition, and current assignment shall also be visible.
- A sonar or navigation panel shall visibly ping or sweep, show the changing distance or progress to the rescue beacon, and reveal or communicate route hazards that affect player priorities. Beacon progress shall be tied to mission progress rather than being a decorative animation.
- All critical damage-control information—compartments, crew assignments, flooding, pressure, oxygen, power, and sonar/navigation—shall remain simultaneously legible without overlap at a 1280×720 viewport.

## Crew Orders and System Controls

- The player shall be able to select or otherwise designate an available crew member and issue room or system orders. The supported order set shall include the applicable actions needed to repair leaks or hull breaches, operate pumps, close or reopen bulkhead doors, route power, and operate mission systems.
- Issuing a crew order shall visibly mark the selected crew member, destination or assignment, and current task. Crew movement or a comparably clear assignment transition shall be shown in the vessel view.
- Tasks that take time shall show visible progress. Completion shall change the relevant compartment or system state; interruption, loss of access, injury, lack of power, or another failure condition shall visibly stop or fail the task and explain the cause.
- Repairing a leak or breach shall reduce or stop its water ingress and improve the affected room's damage state. Operating a powered pump shall visibly reduce water in the room or connected section. Closing or opening a door shall immediately change the depicted door state and the connectivity of adjacent compartments.
- Power-routing controls shall show available capacity and each powered system's online/offline state. The grid shall have insufficient capacity to keep every desirable system online during stressed conditions, requiring the player to choose allocations.
- Player input shall always receive immediate on-screen feedback beyond a text log: assignment markers shall change, doors shall visibly move or change state, powered machinery shall activate or stop, and affected gauges or room visuals shall respond.

## Coupled Simulation and Tradeoffs

- Flooding shall evolve over time in breached compartments. Active leaks increase water; working pumps decrease it; repaired breaches stop or reduce further ingress; and closed bulkhead doors slow or prevent spread between connected rooms.
- Water, damage, pressure, oxygen, power, doors, and crew shall be coupled systems rather than independent meters. State changes shall be continuous or occur in readable increments during play, and their effects shall be visible in both room visuals and indicators.
- Closing a bulkhead shall control flooding but may isolate any crew inside, prevent movement through that connection, and allow oxygen in the sealed section to fall. Reopening the connection shall restore passage while again permitting relevant environmental spread.
- Routing power to pumps shall enable pumping but consume capacity that could keep sonar or another system online. An unpowered sonar shall stop supplying useful current navigation information until power is restored; an unpowered pump shall not remove water.
- Sealing or sacrificing a section shall protect the remaining vessel from at least one hazard while abandoning, isolating, or endangering crew and equipment within that section. The resulting benefit and cost shall both be observable in the play view.
- Crew are finite resources. A crew member assigned to one task shall not simultaneously perform another. Trapped or injured crew shall have reduced availability, and the med bay or an equivalent response shall matter mechanically to injury management.
- Pressure shall increase as the submarine descends or the mission advances. Rising pressure and accumulated hull damage shall increase the threat of collapse and shall be communicated through moving gauges and escalating warnings.
- Oxygen shall decrease over time, with sealed or compromised sections capable of becoming locally dangerous. Oxygen depletion must affect survival and can cause defeat rather than serving only as a score display.

## Emergencies, Escalation, and Feedback

- The mission shall begin with a manageable initial incident: one active leak and one immediately assignable crew response. This opening shall teach the cycle of finding a threat, assigning crew, observing task progress, and checking beacon distance through play and visible feedback.
- Multiple emergency types with distinct consequences and responses shall occur during a mission. The set shall include flooding from leaks or hull breaches, power loss or shortage, trapped or injured crew, rising pressure, and oxygen loss; additional fire, blocked-door, or route-hazard events may be used where they have their own response.
- Distinct emergencies shall not all be solved by the same generic action. Examples of required differentiation include repairing a breach to halt ingress, pumping to remove existing water, changing door state to control spread or free access, rerouting power to restore a system, and assigning appropriate crew or medical attention to an injury.
- Progression shall escalate from the initial incident to overlapping failures. During the middle phase, a second breach shall be able to occur while the first room is still being pumped, power shall drop or become more constrained, oxygen shall fall in sealed sections, and crew may become trapped or injured.
- The final stretch near the beacon shall present simultaneous critical failures that force rapid tradeoffs among compartment sacrifice, remaining power, pumping, crew safety, and hull survival. Escalation shall alter the player's available choices or risk, not merely change narrative text or visuals.
- Ongoing leaks, water movement, repairs, pump activity, door operation, alarms, sonar pings, pressure changes, crew movement, and impacts shall be communicated across frames through animation, indicator motion, effects, or meaningful color/state changes. A text log may supplement but shall not be the sole feedback.
- Stable, warning, and critical states shall use visibly distinct treatments. Critical rooms and systems shall be identifiable at a glance through prominent color, pulsing warning lights, icons, animation, or other non-numeric cues.
- Emergency atmosphere shall intensify with the simulated danger through warning lighting, water effects, alarm behavior, pressure feedback, sonar animation, crew motion, and/or impact transitions. Effects shall correspond to gameplay state rather than play as disconnected decoration.

## Resolution and Performance Reporting

- Reaching the beacon alone shall not instantly award success; the vessel must also satisfy a clearly displayed stabilization condition based on its active threats and/or required final rescue action.
- The success result shall indicate that rescue was achieved. Each defeat result shall identify whether the immediate cause was hull collapse, oxygen depletion, or failed evacuation.
- Result screens shall report metrics derived from the completed run. These shall include at least crew saved or survivors evacuated and at least two of: hull integrity, oxygen remaining, compartments lost, or other directly simulated survival measures.
- Reported metrics shall reflect actual prior actions and final state. Different player performance shall be capable of producing different metric values, including among successful runs and among failed runs.

# Acceptance Criteria

1. **Build and launch:** The Godot 4 project at `/workspace/game/` launches with `godot --headless --path /workspace/game --quit-after 5`, exits with code 0, and produces no fatal errors.
2. **M1 — Live compartment state:** During active play, a readable submarine layout contains rooms whose water, pressure, oxygen, and damage indicators visibly evolve in response to time, events, and player actions.
3. **M2 — Effective player orders:** The evaluator can assign crew and issue repair, pump, door, power, or system orders; each order shows progress or failure and at least one completed order observably changes the affected compartment.
4. **M3 — Visible tradeoffs:** At least one coupled cause-and-effect chain is demonstrable in the interface—for example, closing a door slows flooding while trapping crew, or powering pumps disables sonar. Both the benefit and adverse consequence are visible in live state.
5. **M4 — Gameplay-connected navigation:** Sonar or navigation visibly changes over time, communicates beacon progress and/or route hazards, and has a functional connection to player priorities and mission completion. Disabling it has a meaningful gameplay effect.
6. **D1 — Mechanical variety:** At least five named compartments or systems have distinct, observable roles that change possible orders, hazards, or failure consequences.
7. **D2 — Emergency variety:** Multiple different emergency types occur and require visibly different responses rather than a single universal repair action.
8. **D3 — Escalation:** A played mission progresses from one manageable leak to overlapping failures, tighter crew/power/oxygen constraints, and a higher-risk final stretch. The escalation materially changes choices or danger.
9. **D4 — Outcomes:** Both rescue success and each specified defeat cause are reachable. The result screen displays run-derived survival metrics whose values vary with player performance.
10. **V1 — Readability:** At 1280×720, compartment state, assignments, flooding, pressure, oxygen, power, and sonar/navigation are concurrently readable and do not overlap.
11. **V2 — Immediate feedback:** Crew assignment, door operation, pump activation, power routing, and repairs cause immediate visual feedback in the world or HUD; feedback is not limited to log text or small numeric changes.
12. **V3 — Activity over time:** Leaks, repair work, pumping, alarms, doors, sonar pings, pressure, and crew activity use animation or changing visual indicators so ongoing activity is understandable without reading a log.
13. **V4 — Scanable danger:** Stable, warning, and critical compartments are visually distinguishable without reading their numbers, and the most urgent threat can be found at a glance.
14. **A1 — Coherent art direction:** Vessel, rooms, crew, water, alarms, sonar, HUD, and result presentation share a deliberate palette, typography, icon language, spacing system, and hierarchy suitable for a polished vertical slice, using authored illustrated or pixel-art assets rather than primarily primitive shapes.
15. **A2 — Authored vessel:** The cross-section includes visibly integrated bulkheads, doors, pipes, meters, lights, and role-specific machinery and reads as an engineered submarine interior rather than generic boxes.
16. **A3 — Crisis atmosphere:** State-linked warning lights, water and impact effects, sonar sweeps, crew motion, and pressure/alarm feedback visibly reinforce increasing danger.
17. **A4 — Complete presentation:** Title, briefing, gameplay transitions, success, and defeat screens are themed consistently, visually polished, and connected by functioning navigation without exposing default unstyled controls.
