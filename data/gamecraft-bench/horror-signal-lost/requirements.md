# Overview

**Horror Signal Lost** shall be a complete, playable Godot 4 micro-game set in a remote radio station. The game shall present a continuous investigation in which the player tunes distress frequencies, reads transmissions, plots their coordinates on a map, triangulates source locations, manages limited battery power, and resists an increasingly aggressive jamming entity. The experience shall begin at a title screen and end with a story climax that reveals the threat hunting the operator.

The implementation shall run as a Godot 4 project at `/workspace/game/`. All primary gameplay states and transitions shall be reachable in one application session without requiring a restart.

## Game Purpose

The game shall make the player feel isolated and increasingly unsafe while performing understandable radio-operator tasks. Progress shall come from assembling related signals into location discoveries. Tension shall come from the tradeoff between keeping the radio powered for investigation and conserving battery to delay darkness, combined with timed jamming events that punish slow retuning. Each completed triangulation shall advance a connected horror narrative and visibly worsen the room and interference until the final signal identifies the entity.

# Functional Requirements

## 1. Application Flow and Game States

- **FR-1.1 — Launch:** The project shall launch without fatal errors in Godot 4 and initially display the title screen rather than entering gameplay directly.
- **FR-1.2 — Title screen:** The title screen shall display the name **Horror Signal Lost**, an interactive Play control styled as part of a radio (such as a dial), animated title flicker, and animated static or dark radio imagery in the background. It shall not use a plain solid-color or default Godot background.
- **FR-1.3 — Start transition:** Activating Play shall use a brief multi-frame fade to transition into the radio station.
- **FR-1.4 — Playable sequence:** A single session shall support the complete sequence: title screen, radio station, frequency scanning, signal lock, transcript reading, coordinate plotting, triangulation, battery management, jamming resistance, story escalation, final signal, and conclusion.
- **FR-1.5 — Progress:** The station interface shall contain a persistent investigation-progress indicator. It shall visibly update after story-advancing triangulations and communicate how much of the investigation remains.
- **FR-1.6 — Ending:** The game shall enter a distinct conclusion state only after the required signal groups have been triangulated in sequence. The conclusion shall communicate the final revelation and clearly distinguish completion from ongoing play.

## 2. Radio Station Interface and Presentation

- **FR-2.1 — Room composition:** The main gameplay view shall depict one operator room containing a functional-looking radio console, frequency control and display, transcript area, coordinate map, battery gauge, investigation-progress indicator, and a window onto exterior darkness.
- **FR-2.2 — Lighting:** The radio shall be a visible source of glow in the otherwise dim room. Changes in radio power mode and battery state shall visibly affect the room lighting.
- **FR-2.3 — Cohesive style:** Radio equipment, room surfaces, map, pins, UI panels, typography, and noise effects shall share a dark, isolated analog-radio visual language with restrained radio-glow highlights. Bright or stylistically unrelated assets shall not be used.
- **FR-2.4 — Finished assets:** The room shall use illustrated or textured surfaces; the radio shall include recognizable controls and displays; the map shall resemble a physical document; and primary controls and panels shall be custom-themed rather than raw Godot defaults or unthemed primitive shapes.
- **FR-2.5 — Readability:** Frequency, battery, coordinates, transcripts, progress, power mode, and current action feedback shall remain legible against distortion and low lighting during normal play.

## 3. Frequency Scanning and Signal Lock

- **FR-3.1 — Continuous tuning:** The player shall manually tune a horizontal slider or dial across a continuous frequency range. Distress signals shall occupy predefined frequencies within that range and shall not be discovered automatically without player tuning.
- **FR-3.2 — Static feedback:** While the tuner is away from a signal, the radio shall present visual static and an audible or visibly represented static/noise state. Feedback shall vary continuously as the tuner approaches or moves away from an available signal so the player can search intentionally.
- **FR-3.3 — Lock condition:** Holding or settling the tuner within the lock tolerance of an available target frequency shall lock that signal. Already resolved signals shall not incorrectly advance the story again.
- **FR-3.4 — Lock response:** A successful lock shall visibly clear or reduce static, play a multi-frame crackle/lock effect, identify the received signal, and reveal its transcript and coordinates. The lock shall never be communicated solely through hidden state.
- **FR-3.5 — Transcript state:** The current transcript and its coordinate data shall remain available long enough for the player to read and use them when plotting the associated map pin.
- **FR-3.6 — Scan limitation:** Reduced-power operation shall visibly narrow the usable scanning range or otherwise limit the range of frequencies currently reachable. The interface shall show that this limitation is caused by low-power mode.

## 4. Distress Signal Content and Story Order

- **FR-4.1 — Signal count:** The game shall contain at least five distinct distress signals.
- **FR-4.2 — Unique content:** Every signal shall have a unique frequency, transcript, coordinate pair, speaker or audio character, and situation. Differences shall be apparent to the player rather than existing only in internal data.
- **FR-4.3 — Connected narrative:** The signals shall describe parts of one connected incident involving ships and/or outposts and the encroaching jamming threat. Their ordered discoveries shall establish a beginning, an escalation, and a climax.
- **FR-4.4 — Sequential progression:** Story-critical triangulations shall require multiple signals to be found and plotted in the intended sequence. Later story stages and the ending shall remain unavailable until their prerequisite triangulations are complete.
- **FR-4.5 — Final revelation:** The final signal shall explicitly reveal the nature or identity of what has been jamming the radio and hunting the player.

## 5. Map, Pin Placement, and Triangulation

- **FR-5.1 — Coordinate delivery:** Each locked signal shall provide an unambiguous pair of map coordinates in its transcript or adjacent signal readout.
- **FR-5.2 — Player placement:** After receiving coordinates, the player shall use the coordinate information to place that signal's pin on the visible map. Pins shall not all be placed automatically without a player plotting action.
- **FR-5.3 — Placement validation:** The game shall accept a pin when it corresponds to the active signal's coordinates. An invalid placement shall provide visible rejection or correction feedback and shall not count toward triangulation.
- **FR-5.4 — Persistent map state:** Every accepted pin shall remain visibly present, be distinguishable as a plotted signal, and cause a smooth multi-frame pin-placement animation. The map shall accumulate pins over the investigation.
- **FR-5.5 — Related sets:** Signals shall be assigned to related story groups. Once at least three valid pins belonging to the required related group have been plotted, the game shall connect them visually and reveal the group's source location.
- **FR-5.6 — Triangulation result:** A successful triangulation shall use a multi-frame line/reveal effect, label or otherwise highlight the source location, update investigation progress, unlock the next story stage, and trigger the associated environmental escalation.
- **FR-5.7 — No false advancement:** Fewer than three related valid pins, unrelated pin combinations, duplicate plotting, and rejected pin placements shall not reveal a source or advance the story.

## 6. Battery and Power Management

- **FR-6.1 — Battery gauge:** A continuously visible gauge shall show the current battery level during gameplay.
- **FR-6.2 — Consumption:** Battery shall deplete over time whenever the radio is operating. Gauge movement shall be smoothly animated rather than updated by abrupt visual jumps.
- **FR-6.3 — Power control:** The player shall be able to switch between normal and reduced-power operation while battery remains. Reduced-power mode shall lower the battery drain rate, dim the room through a smooth lighting change, and impose the scan-range limitation described in FR-3.6.
- **FR-6.4 — Battery rewards:** Solving designated signal/triangulation puzzles shall replenish battery power. The reward shall be visibly announced and reflected by a smooth increase in the gauge.
- **FR-6.5 — Clamping:** Battery level shall not display above its defined maximum or below zero.
- **FR-6.6 — Blackout:** At zero battery, the radio shall cease normal scanning, the room shall transition visibly into darkness, and the interface shall show a blackout/entity-approach consequence. Zero power shall not leave normal gameplay appearing unaffected.
- **FR-6.7 — Blackout outcome:** The blackout shall resolve into a clear failure or terminal horror outcome unless a recovery explicitly earned through prior play is available. It shall not silently reset progress or restart the application.

## 7. Jamming Entity

- **FR-7.1 — Periodic attacks:** During active investigation, jamming events shall occur periodically. Their timing shall allow the player to experience normal scanning between attacks.
- **FR-7.2 — Attack presentation:** A jamming event shall simultaneously produce animated screen distortion/corruption, intensified visual radio noise, and unsettling radio sound or an equivalent clearly indicated audio event.
- **FR-7.3 — Escape objective:** Each attack shall provide a short response window in which the player must move the frequency tuner away from the jammed band or onto a displayed safe/escape frequency. The required retuning action and whether the player has escaped shall be visibly communicated.
- **FR-7.4 — Successful escape:** Completing the retune within the response window shall end the attack, reduce distortion through a smooth effect, and return control to the current investigation without erasing valid progress.
- **FR-7.5 — Failure penalty:** Failing to escape before the response window expires shall apply an additional, visible battery loss and increase persistent or temporarily lingering screen corruption. The penalty may contribute to blackout.
- **FR-7.6 — Escalation:** Jamming intensity shall increase as investigation progress rises. At minimum, later attacks shall alter one or more measurable parameters such as response-window duration, battery penalty, distortion strength, or occurrence frequency, while also becoming visibly more severe.
- **FR-7.7 — Interaction safety:** A jamming interruption shall not duplicate a signal reward, invalidate correctly plotted pins, or bypass story prerequisites. Once the event ends, the current valid investigation state shall remain available.

## 8. Environmental Horror Escalation

- **FR-8.1 — Progress-driven room changes:** Completed story triangulations shall change the station environment, with at least three distinct changes occurring before the conclusion.
- **FR-8.2 — Required change types:** Across those stages, the window shall show increasingly disturbing exterior shapes, one or more room objects shall shift position between signals, and the room lighting shall change.
- **FR-8.3 — Persistence:** Environmental changes shall remain consistent with the current story stage and shall not revert when opening a transcript, plotting a pin, changing power mode, or surviving a jam.
- **FR-8.4 — Animated transitions:** Shape appearances or movement, object shifts, and story-driven lighting changes shall use visible multi-frame animation, tweening, or distortion rather than single-frame swaps.
- **FR-8.5 — Climax state:** The final stage shall present the strongest combined environmental and interference state before or during the threat revelation.

## 9. Feedback, Animation, and Continuity

- **FR-9.1 — Visible loop feedback:** Every link in the investigation loop—tuning, locking, transcript reveal, coordinate plotting, pin placement, triangulation, and story advancement—shall produce a visible state change.
- **FR-9.2 — Required smooth effects:** Dial movement, changing proximity static, signal lock, static animation, jamming distortion, pin placement, triangulation reveal, battery movement, power dimming, environmental horror changes, blackout, and scene transitions shall each unfold across multiple rendered frames.
- **FR-9.3 — Control continuity:** Controls shall remain responsive whenever player input is expected. Modal feedback shall either preserve access to the next required action or provide an explicit control to continue.
- **FR-9.4 — State consistency:** UI labels, enabled controls, map contents, battery level, investigation progress, environment stage, and available signals shall reflect the same underlying game state after every transition.

# Acceptance Criteria

## Build and Complete Flow

- **AC-BUILD:** Running `godot --headless --path /workspace/game --quit-after 5` exits with code 0 and produces no fatal errors.
- **AC-V2:** From a fresh launch, a tester can activate Play, enter the station through a fade, scan frequencies, triangulate the required signal groups, manage power, encounter and resist jamming, and reach the final revelation and conclusion without restarting the application.

## Core Mechanics

- **AC-M1:** Moving the continuous frequency control is required to find a predefined signal. Static visibly changes with tuning; entering the signal's lock tolerance produces a crackle/lock animation, reduced static, and a visible unique transcript with coordinates.
- **AC-M2:** A tester can read signal coordinates, perform a map-placement action for each, see every valid pin accumulate, and—only after plotting at least three related valid pins—see connecting graphics, a revealed source, updated progress, and story advancement.
- **AC-M3:** With the radio active, battery visibly decreases over time. Selecting reduced power lowers the observed drain rate, dims the room, and limits scanning. A puzzle reward restores power. Reaching zero causes a visible blackout and entity-approach consequence.
- **AC-V1:** For one story group, a tester can observe every connected state in order: manual tune → signal lock → transcript and coordinates → valid map pin → three-pin triangulation → source reveal and story advancement.

## Content and Progression

- **AC-D1:** At least five discoverable signals can be enumerated, and each has visibly different frequency, transcript, coordinates, speaker/audio character, and scenario. Reading them in progression order communicates one connected incident.
- **AC-D2:** Multiple periodic jamming events occur during a full playthrough. Each produces animated distortion and radio noise, exposes a timed retuning response, penalizes failure with extra battery drain and corruption, and becomes measurably or visibly stronger at later progress stages.
- **AC-D3:** During one completed investigation, a tester can identify at least three progress-triggered room changes. Collectively these include increasingly disturbing window shapes, shifted room objects, and changed lighting, all presented through multi-frame effects.
- **AC-D4:** The investigation indicator advances as required triangulations are completed; progression has recognizable beginning, escalation, and climax stages; later stages require earlier signal groups; and the last signal reveals the threat before a distinct ending state.

## Visual Quality and Polish

- **AC-A1:** The initial screen shows the flickering game title, animated static/dark radio imagery, and a functional radio-styled Play control; it does not show default Godot gray or immediately enter gameplay.
- **AC-A2:** Inspection of the title, room, radio, map, pins, panels, and effects shows one consistent dim analog-horror palette with radio-glow accents and no conspicuously unrelated visual style.
- **AC-A3:** The station has detailed or textured surfaces, recognizable functional radio hardware, a document-styled map, and themed UI widgets; the primary environment and equipment are not uniform fills, raw primitives, or default controls.
- **AC-A4:** Frame-by-frame observation confirms multi-frame motion or transitions for tuning, signal lock, static, jamming, pin placement, triangulation, battery changes, power dimming, environmental changes, blackout, and scene changes; none of these required moments is presented as a hard one-frame snap.

## Boundary and State Checks

- **AC-S1:** Invalid, duplicate, unrelated, or fewer-than-three-pin map states do not reveal a source or advance investigation progress, and invalid placement produces visible feedback.
- **AC-S2:** Battery display remains within zero and its maximum; low-power mode cannot eliminate its stated scan limitation; and zero battery cannot leave the radio scanning normally.
- **AC-S3:** Surviving or failing a jam preserves previously validated pins and completed story progress and does not grant duplicate signal or battery rewards.
- **AC-S4:** Signals and the ending cannot be used to skip required story triangulations, while all required content remains reachable through valid play.
