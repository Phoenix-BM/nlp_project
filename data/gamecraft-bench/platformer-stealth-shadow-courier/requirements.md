# Overview

**Shadow Courier** is a compact, complete top-down stealth infiltration game for Godot 4. The player is a lone courier infiltrating a guarded archive to obtain a sealed document and escape unseen. Play centers on observing patrol rhythms, reading visible fields of view, using cover and darkness, acquiring access to a locked route, and choosing safe moments to move. Combat is not part of the player fantasy or required interaction.

The game shall be implemented as a polished, self-contained vertical slice in `/workspace/game/`. It shall support an uninterrupted player-facing flow from title screen to briefing, infiltration, and a success or failure result, with replay controls that do not require restarting the executable.

## Game Purpose

The game shall create tension through incomplete safety: the player can see guard vision cones, shadowed areas, cover, and locked routes, but must expose the courier to advance. Each mission milestone shall alter the player's situation: the key opens a previously blocked route, darkness changes detection coverage, stealing the document changes the objective to escape, and post-theft security shall become more dangerous through changed patrol timing or increased alert/security behavior.

The intended successful play sequence is:

1. Start the game and read the mission briefing.
2. Enter the facility and avoid security observation.
3. Find and collect a key or credential.
4. Use it to pass through at least one locked door.
5. Use environmental stealth affordances, including a light or shadow control, to reduce exposure.
6. Interact with and steal the sealed document.
7. Reach the exit while carrying the document.

Being continuously observed shall escalate from warning or suspicion to capture and failure. Reaching the exit before taking the document shall not complete the mission.

# Functional Requirements

## Application and Screen Flow

- **FR-01 — Runtime:** The deliverable shall be a Godot 4 project located at `/workspace/game/` and shall launch without fatal errors using `godot --headless --path /workspace/game --quit-after 5`. [BUILD]
- **FR-02 — Title screen:** Launch shall display a styled title screen rather than starting directly in gameplay. It shall show the name **Shadow Courier**, a clearly actionable Start control, and a non-default covert background containing a shadowy facility motif or silhouette. [V1, A1]
- **FR-03 — Briefing:** Activating Start shall open a brief mission briefing which states that the archive contains a sealed document, guards patrol the facility, and the courier must enter, steal the document, and escape unseen. It shall provide a clear control to begin the infiltration. [V2]
- **FR-04 — Complete flow:** The connected flow shall be title → briefing → playable infiltration → success or failure result. No major screen may require an executable restart or a developer-only scene change. [V2]
- **FR-05 — Result-state pause:** Success and failure shall each halt player movement, guard/security simulation, detection, and objective processing beneath the result screen. [D5]
- **FR-06 — Replay navigation:** Both result screens shall offer a Retry control that resets the mission to its initial state and a Return to Title control that opens the title screen, without restarting the application. [D5, V2]

## Player Movement and Collision

- **FR-07 — Top-down control:** During infiltration, keyboard input shall move the courier smoothly in at least four top-down directions. Held input shall produce continuous multi-frame movement rather than teleportation. Diagonal input, if supported, shall be normalized so it is not faster than cardinal movement. [M1]
- **FR-08 — Physical boundaries:** Collision shall prevent the courier from passing through exterior map boundaries, walls, closed doors, and solid furniture or cover objects. [M1]
- **FR-09 — Readable courier:** The courier shall use a visually authored sprite or illustrated asset, remain distinguishable from guards and scenery, and provide visible movement animation or equivalent smooth multi-frame movement feedback. [M1, V4, A1, A4]
- **FR-10 — No combat dependency:** Mission completion shall rely on evasion and environmental interaction; the player shall not be required to attack or defeat guards.

## Facility and Level Design

- **FR-11 — Authored layout:** The playable facility shall contain multiple distinct rooms or zones connected by corridors, including an entry/exit area, a locked route, a guarded document room, and spaces containing the key and light/shadow control. [D1]
- **FR-12 — Meaningful topology:** Walls, doors, furniture, cover, and alternate paths shall constrain movement and line of sight so that patrol timing and route choice affect success. The level shall not be a single room, empty arena, or collection of purely decorative props. [D1]
- **FR-13 — Gameplay objects:** The map shall visibly contain walls, floors, doors, cover objects, lights, a key or credential, the sealed document, and an exit. Each interactable or obstacle shall occupy an intentional gameplay location. [D1, V4]
- **FR-14 — Environmental art:** Walls, floors, doors, cover, and lighting shall use recognizable sprite, tile, texture, or illustrated art rather than untextured primitives or uniform solid-color rectangles. Different environment categories shall have visually distinct assets or silhouettes. [D1, A2]

## Guards and Security

- **FR-15 — Patrolling guards:** At least two guards shall autonomously follow authored, visible patrol routes without player input. Each shall reverse direction or turn to follow the next route segment at endpoints and continue patrolling. Guards shall not wander randomly. [M2]
- **FR-16 — Guard readability:** Each guard shall use authored character art with a readable body and facing direction. Patrol motion and turns shall be visibly animated or smoothly tweened. [M2, V4, A1, A4]
- **FR-17 — Vision cones:** Every guard that detects by sight shall have a visible cone attached to its position and facing direction. The cone shall translate and rotate with the guard during movement and turns. [M3]
- **FR-18 — Detection validity:** A courier within an active vision cone and unobstructed line of sight shall accumulate detection. A courier outside all active cones, or whose sight line is blocked by an applicable wall, closed door, or cover object, shall not accumulate visual detection from that source. [M3, D4]
- **FR-19 — Warning before capture:** Detection shall first enter a visible warning/suspicion state. Continued exposure shall then cause capture; leaving observation before the capture threshold shall prevent immediate capture and allow suspicion to subside. [M3]
- **FR-20 — Escalation feedback:** Normal, suspicious/warning, and capture states shall have distinct visible feedback through the HUD and in-world security presentation; transitions shall be animated or tweened rather than changing silently. [M3, V3, A4]
- **FR-21 — Security variety:** The level shall contain at least three distinct security behaviors that materially affect route or timing decisions. Acceptable implemented behaviors include route-following patrol guards, stationary rotating sentries, cameras, search movement following suspicion, widened alert cones, or an alarm-driven security mode. The three behaviors shall differ functionally, not solely by label or color. [D2]
- **FR-22 — Visual distinction of security types:** Each distinct security behavior shall be recognizable through different authored art, silhouette, equipment, animation, or environmental installation; text labels or color swaps alone are insufficient. [D2, V4, A1]
- **FR-23 — Post-theft pressure:** After document theft, patrol timing shall change or security/alert behavior shall increase in a way that affects the escape route. This change shall not instantly capture the player and shall preserve a viable path to the exit. [D2]

## Key and Locked Door

- **FR-24 — Key placement and pickup:** A visible key or credential shall exist in the facility and require the player to approach and collect or interact with it. Collection shall remove or visibly deactivate the world pickup and play visible pickup feedback. [M4, A4]
- **FR-25 — Inventory state:** Collecting the key shall set a persistent mission-state flag and visibly update a styled HUD icon or inventory indicator to show possession. [M4, V3, A3]
- **FR-26 — Locked state:** At least one locked door shall physically block its route while the player lacks the key. Attempting to use it without the key shall leave it closed and give clear locked feedback. [M4]
- **FR-27 — Unlock state:** Using the locked door while carrying the key shall visibly unlock and open it, change its collision so the courier can pass, and provide animated and/or audiovisual unlock feedback. [M4, A4]

## Light, Shadow, and Stealth Affordances

- **FR-28 — Light interaction:** The facility shall contain a visible light switch, fuse box, or equivalent shadow-control device that the player can deliberately activate. [M5]
- **FR-29 — Observable blackout effect:** Activating the device shall visibly dim or extinguish lights in a defined facility section, alter the affected lighting/shadow presentation, and update the HUD blackout/light-state indicator. [M5, V3, A4]
- **FR-30 — Mechanical blackout effect:** The light-state change shall reduce exposure by shortening affected guard vision cones, expanding mechanically safe shadow areas, reducing detection accumulation in darkness, or an equally explicit detection change. It shall not be cosmetic only. [M5]
- **FR-31 — Multiple stealth affordances:** Besides movement, the game shall demonstrate at least two stealth tools or environmental affordances with visible gameplay effects. One shall be the light/shadow control. At least one additional affordance—such as line-of-sight cover, a vent route, crouching, camera disabling, a noisemaker, a shadow zone, or closing/locking a door—shall change detection risk or route access during normal play. [D4]
- **FR-32 — Cover behavior:** If cover is used to satisfy FR-31, appropriately placed cover shall block guard line of sight when it lies between guard and courier; merely standing near a decorative object shall not count. [D4]
- **FR-33 — Affordance legibility:** Each stealth affordance shall have distinct authored visual treatment and visible state feedback. Its effect shall be demonstrable in the main level rather than only described in instructions. [D4, V4, A1]

## Document and Exit Objectives

- **FR-34 — Visible document:** The sealed document shall be a distinct authored object visible in the guarded objective room before collection. It shall not exist only as briefing or HUD text. [D3, V4]
- **FR-35 — Deliberate theft:** The courier shall steal the document through a deliberate proximity interaction. Entering the room alone shall not automatically complete the theft. [D3]
- **FR-36 — Objective transition:** On theft, the world document shall be removed or visibly change state, pickup feedback shall play, the persistent document flag and HUD document indicator shall update, and the active objective shall change from stealing the document to reaching the exit. [D3, V3, A4]
- **FR-37 — Exit gating:** The exit shall be visibly identifiable in the level. Reaching or interacting with it before stealing the document shall not win and shall provide feedback that the document is still required. [D3, V4]
- **FR-38 — Success condition:** Reaching the exit while carrying the document shall trigger the success result exactly once. [D3, D5]
- **FR-39 — Failure condition:** Remaining exposed through the warning period until capture shall trigger the failure result exactly once. [M3, D5]

## HUD, Feedback, and Presentation

- **FR-40 — Gameplay HUD:** At 1280×720, a readable, non-overlapping HUD shall show the current objective, key possession, document possession/state, light or blackout state, and current alert level. [V3]
- **FR-41 — Context prompts:** When the courier is in range of an actionable key, door, light control, document, or exit, the game shall provide a readable interaction prompt or equivalent clear affordance. Prompts shall disappear when the action is unavailable or completed.
- **FR-42 — Visual language:** During normal play, the courier, guards, vision cones, walls, doors, cover, active lights/shadows, key, document, and exit shall be distinguishable without relying primarily on text labels. Silhouette, iconography, authored texture, lighting, and color may be combined to achieve this. [V4]
- **FR-43 — Styled interface:** Title, briefing, HUD panels, mission/objective panels, alert indicators, inventory icons, menu buttons, and result screens shall use one coherent covert-themed visual system and styled widgets, not default Godot controls or raw debug labels. [V1, V3, A1, A3]
- **FR-44 — Success presentation:** Success shall display a styled, themed result screen that clearly communicates mission completion and contains the controls from FR-06. [D5, A3]
- **FR-45 — Failure presentation:** Capture shall display a visually distinct but stylistically coherent failure screen that clearly communicates capture and contains the controls from FR-06. [D5, A3]
- **FR-46 — Animation coverage:** Feedback shall include smooth or multi-frame treatment for courier movement, guard patrol and turning, cone movement/sweeps, pickup collection, door unlocking/opening, light-state transition, detection escalation, and result-screen appearance. [A4]
- **FR-47 — Art-direction consistency:** Title, briefing, facility, characters, lighting, cones, pickups, HUD, controls, and result screens shall consistently evoke a dark, shadowy courier infiltration. Placeholder shapes, raw `ColorRect` compositions, and unthemed default widgets shall not dominate any player-facing screen. [A1, A2, A3]

## Mission State and Reset Rules

- **FR-48 — Required mission state:** The game shall track at minimum the current screen, key possession, locked-door state, light/blackout state, document possession, current objective, alert/suspicion state, security post-theft state, and terminal result.
- **FR-49 — State persistence:** Key, door, light, and document changes shall persist for the remainder of the active mission unless the mechanic explicitly supports reversal. Screen transitions to success or failure shall not erase the state before the result is shown.
- **FR-50 — Retry reset:** Retry shall restore the courier, guards, security devices, pickups, locked door, lights, objective, alert meter, and exit gating to their initial mission states before play resumes.
- **FR-51 — Input/state isolation:** Inputs on title, briefing, success, and failure screens shall not move the courier or advance the hidden gameplay simulation.
- **FR-52 — Simultaneous terminal events:** Once success or failure is triggered, the mission shall reject further terminal transitions so that success and failure screens cannot stack or replace one another.

# Acceptance Criteria

## Build and Full Flow

- **AC-01 [BUILD]:** Running `godot --headless --path /workspace/game --quit-after 5` exits with status 0 and reports no fatal error.
- **AC-02 [V1, V2]:** A fresh launch shows the themed **Shadow Courier** title and Start control; Start leads to the briefing; the briefing leads to the playable level.
- **AC-03 [D5, V2]:** From either terminal outcome, Retry begins a fully reset infiltration and Return to Title returns to the title, all within the same application process.
- **AC-04 [D5]:** While either result screen is open, no courier, guard, detection, or mission-state activity continues underneath it.

## Play and Detection

- **AC-05 [M1]:** Keyboard input visibly moves the courier smoothly across multiple frames; walls, closed doors, furniture/cover, and every map edge prevent passage.
- **AC-06 [M2]:** At least two guards can be observed moving autonomously on authored routes, turning or reversing at endpoints, with their facing direction always readable.
- **AC-07 [M3]:** Guard cones remain attached to and aligned with guard facing while guards move and turn. Entering an unobstructed active cone produces a warning before capture; leaving it in time avoids capture; staying outside cones does not trigger visual detection.
- **AC-08 [D2]:** A play session visibly demonstrates at least three functionally distinct security behaviors, each capable of changing a route or timing decision and each visually distinguishable by more than a text label or simple recolor.
- **AC-09 [D2]:** Stealing the document causes an observable patrol/security escalation or timing change while leaving at least one viable escape route.

## Objectives and Affordances

- **AC-10 [M4]:** Before key collection, the locked door blocks the courier and reports that it is locked. After collection, the HUD shows the key and the same door can visibly unlock/open and be crossed.
- **AC-11 [M5]:** Activating the light/shadow control visibly changes facility lighting and HUD state and measurably changes cone reach, shadow safety, or detection behavior.
- **AC-12 [D4]:** The playable level demonstrates the light/shadow control plus at least one other non-movement stealth affordance; both produce visible, mechanically observable effects on detection risk or route access.
- **AC-13 [D3]:** The document is visible in the facility and requires deliberate interaction. Collecting it removes or changes the object, updates the HUD and objective, and permits subsequent escape completion.
- **AC-14 [D3]:** Reaching the exit without the document does not trigger success and visibly communicates the unmet document objective.
- **AC-15 [D5]:** Reaching the exit with the document opens a styled success screen; allowing warning to escalate to capture opens a styled failure screen.

## Content, Visuals, and Polish

- **AC-16 [D1]:** The level visibly contains multiple rooms/zones, corridors, walls, doors, cover, a key area, a guarded document area, and an exit route arranged so at least two route or timing choices exist.
- **AC-17 [V3]:** At 1280×720, the HUD simultaneously exposes current objective, key state, document state, blackout/light state, and alert level without clipping or overlap.
- **AC-18 [V4]:** In an ordinary gameplay screenshot without explanatory labels, a reviewer can distinguish the courier, guards and facing, active vision areas, obstacles, cover, lights/shadows, locked door, key, document, and exit by their visual treatment.
- **AC-19 [A1, A2]:** Title, briefing, level, characters, objectives, lighting, and results share a coherent shadow-infiltration art direction; environment construction uses recognizable authored sprite/tile/texture art rather than uniform fills or default primitives.
- **AC-20 [A3]:** HUD chrome, inventory and alert icons, mission panels, buttons, and both result screens are themed consistently and are not visibly raw default Godot widgets or debug labels.
- **AC-21 [A4]:** Normal play visibly includes smooth feedback for movement, patrols/turns, cone sweeps, pickups, unlocking, blackout transition, warning escalation, and result appearance; none of these required state changes occurs only as a silent instantaneous text update.
