# Overview

Horror Tape Archive is a complete, playable Godot 4 micro-game set in a dim archive room. The player acts as a forensic tape archivist, selects surveillance recordings, searches their timelines for subtle visual anomalies, pauses at suspicious moments, and submits the current timestamp as evidence. Correct evidence advances a connected investigation while witnessing anomalies and making false reports reduce sanity. Investigation progress changes the room, unlocks further material, and ultimately exposes the facility's secret and the fate of the previous archivist.

The game shall use one coherent retro-surveillance presentation: illustrated archive-room surfaces, a convincing CRT display, VHS noise and tracking effects, grainy camera footage, styled tape-deck controls, monospace text, and a restrained dim palette with CRT-green and/or amber highlights. Primary screens and controls shall not appear as raw Godot defaults or unrelated placeholder shapes.

## Game Purpose

The game shall create forensic dread through careful observation rather than direct combat. The player must distinguish real, timeline-bound anomalies from mundane activity and sanity-induced deceptions, balancing investigation progress against mental stability. A complete session shall allow the player to move from the title screen through tape review and evidence collection to either a zero-sanity failure or the final narrative revelation without restarting the application.

# Functional Requirements

## Application and Game Flow

- **FR-01 — Runtime:** The deliverable shall be a Godot 4 project located at `/workspace/game/` and shall start without fatal errors under the specified headless launch command.
- **FR-02 — Title screen:** On launch, the game shall show a dedicated title screen before gameplay. It shall display the name “Horror Tape Archive” in a monospace/VHS style, animated tracking-line or static effects, a surveillance- or tape-themed non-default background, and an interactive Play control styled like a tape-deck button.
- **FR-03 — Start transition:** Activating Play shall use a brief multi-frame fade to enter the archive room; it shall not hard-cut or require an application restart.
- **FR-04 — Connected session:** The navigable flow shall be Title Screen → Archive Room → Tape Selection → Footage Review → Anomaly Marking and Feedback → Investigation Update → further tape review/unlocks → Conclusion. The player shall be able to traverse all required nodes in one running session.
- **FR-05 — Return navigation:** After reviewing or marking footage, the player shall be able to return to the archive room/tape selection while retaining sanity, score, discovered anomalies, tape unlocks, case-board progress, and room progression.
- **FR-06 — End states:** Reaching zero sanity shall end the current session with a clearly visible failure outcome. Completing the required investigation connections shall unlock and permit review of the final tape, after which the game shall present a conclusion revealing the facility's secret and what happened to the previous archivist.

## Archive Room and Tape Selection

- **FR-07 — Room composition:** The archive room shall visibly include a desk, a detailed CRT monitor, a shelf or equivalent selection display containing labelled tapes, a clipboard or case-board surface for notes, a visible sanity gauge, and illumination dominated by a single desk lamp.
- **FR-08 — Tape roster:** The game shall contain at least four distinct selectable surveillance tapes whose camera locations are Hallway, Lab, Storage, and Courtyard. Every tape entry shall visibly identify its location.
- **FR-09 — Distinct tape content:** Each of the four locations shall have different footage content, timeline length, anomaly count, anomaly presentation, and visual treatment appropriate to that camera/location. No two tapes shall merely replay identical footage under different labels.
- **FR-10 — Selection state:** The tape shelf or selection menu shall visibly distinguish available, locked, selected, and completed tapes. Choosing an available tape shall load its corresponding footage. Choosing a locked tape shall not start it and shall provide visible lock feedback.
- **FR-11 — Unlock progression:** At least one tape shall be gated by investigation progress. Completing the specified prior evidence connection(s) shall visibly unlock it through a multi-frame board/tape-shelf animation.

## Footage Playback and Transport

- **FR-12 — CRT footage:** Selected footage shall play inside the archive room's CRT monitor or a dedicated close-up of that CRT. The display shall combine recognizable scene activity with grain, scanlines, tracking/noise, and a shaped CRT frame rather than presenting the monitor as a plain rectangle.
- **FR-13 — Transport controls:** The review interface shall provide interactive Play, Pause, Rewind, and Fast-Forward controls styled as tape-deck controls. Play advances footage at normal speed; Pause stops timeline advancement; Rewind moves toward the beginning; Fast-Forward advances faster than normal playback.
- **FR-14 — Scrubbing boundaries:** Rewind shall not move before `00:00`, and playback or fast-forward shall not advance past the selected tape's duration. Reaching the end shall leave the footage at the final timestamp in a non-advancing state until the player rewinds or exits.
- **FR-15 — Timestamp:** A continuously visible timestamp counter shall show the selected tape's current timeline position. It shall advance during play and fast-forward, decrease during rewind, and remain unchanged while paused.
- **FR-16 — Footage activity:** Each tape shall contain visible, multi-frame scene activity during playback, including ordinary ambient movement and its location-specific anomaly events; footage shall not be a static still with only a changing timestamp.

## Anomalies and Evidence Marking

- **FR-17 — Real anomaly set:** Across the tape roster, the game shall implement at least three visually distinct real anomaly types selected from shadow movement against the light, object disappearance, background figure appearance, light flicker, and spatial distortion. Each type shall have a unique localized visual presentation and shall unfold over multiple frames.
- **FR-18 — Subtle presentation:** Real anomalies shall occupy or alter a limited part of the surveillance scene and be embedded among normal activity. They shall not be communicated solely by a full-screen warning, explicit anomaly label, or other reveal that removes the need for observation.
- **FR-19 — Marking interaction:** The review interface shall include a clearly labelled “Mark Anomaly” control. A submission records the currently displayed tape and timestamp. The intended interaction is to pause at the suspected moment before submitting; the control shall either require paused playback or automatically pause before evaluating the mark.
- **FR-20 — Correctness window:** Each real anomaly shall have an authored valid timestamp interval. A mark is correct only when its tape and submitted timestamp fall within an undiscovered anomaly's valid interval; all other submissions are false marks.
- **FR-21 — Duplicate handling:** Once an anomaly is correctly recorded, another mark in the same event interval shall not award points or board progress again. It shall receive explicit “already recorded” feedback and shall not be treated as a new discovery.
- **FR-22 — Correct feedback:** A correct mark shall award investigation points, identify the evidence as confirmed, and animate visible positive feedback. The associated case-board evidence or connection shall then fill in through a multi-frame transition.
- **FR-23 — False feedback:** A false mark shall reduce sanity and animate clearly negative feedback distinct from correct feedback. False marks shall never award investigation points or advance/unlock investigation connections.
- **FR-24 — Review-loop continuity:** Tape choice, footage playback, anomaly observation, pausing/marking, correctness feedback, and investigation-board update shall each cause a visible state change and operate as one connected repeatable loop.

## Sanity and Corruption

- **FR-25 — Sanity state:** The game shall maintain a bounded sanity value with a visible gauge in the archive room/review interface. It shall begin above zero, never display below zero, and persist across tape changes during the session.
- **FR-26 — Sanity loss:** Sanity shall decrease while the player witnesses a real anomaly during playback and shall also decrease by a discrete amount for every false mark. The gauge shall visibly animate from its prior value to its new value rather than snap instantly.
- **FR-27 — Low-sanity threshold:** Below a defined low-sanity threshold greater than zero, corruption effects shall become active and intensify as sanity approaches zero. The threshold and effect scaling shall be deterministic and consistent within a session.
- **FR-28 — Low-sanity effects:** Low sanity shall visibly distort/corrupt the archive room and CRT image, trigger phantom sound cues, introduce phantom elements into footage, and generate false visual anomalies intended to resemble suspicious events. These deceptions shall not be accepted as real anomaly timestamps and shall not grant progress.
- **FR-29 — Corruption continuity:** Screen distortion, phantom appearances, and other sanity corruption shall animate over multiple frames and preserve usability of the timestamp and essential controls.
- **FR-30 — Sanity failure:** When sanity reaches zero, active review input shall cease and the game shall transition with an audiovisual effect to the session-ending failure state.

## Investigation and Narrative Progress

- **FR-31 — Investigation display:** A visible case board or case file shall track confirmed anomalies across tapes. It shall show evidence nodes and connections between related events, not only a numeric score.
- **FR-32 — Progress updates:** Confirming related anomalies shall reveal their evidence nodes, draw or illuminate their connections, increase investigation progress, and visibly advance the narrative. Undiscovered nodes shall remain visibly incomplete.
- **FR-33 — Investigation points:** The current investigation score or progress total shall be visible from the archive room or case-board view and shall increase only for first-time correct marks.
- **FR-34 — Final progression:** Completing the required pre-final connections shall visibly complete the relevant board path and unlock the final tape. Correctly resolving/reviewing that tape shall lead to the conclusion described in FR-06.

## Progress-Driven Environment Changes

- **FR-35 — Room stages:** The archive room shall have an initial state plus at least three distinct, increasingly unsettling state changes tied to investigation milestones. The milestones shall be based on confirmed evidence/progress rather than elapsed real time alone.
- **FR-36 — Required change variety:** Across the three progress stages, the environment shall include all of the following observable change classes: one or more existing objects shift position, one or more new items appear, and lighting changes. Later stages shall preserve or build upon earlier unsettling changes.
- **FR-37 — Animated changes:** Object movement, item appearance, and lighting transitions shall use smooth multi-frame animation or tweening. Investigation milestones shall not make the room snap to a new state in one frame.

## Presentation, Audio, and Feedback

- **FR-38 — Visual coherence:** The title, archive room, CRT, shelf, board, footage, controls, meters, and feedback shall share the same retro analog-surveillance language and dim palette with CRT-green and/or amber accents. Bright colors may appear only as restrained semantic feedback and shall not clash with the overall treatment.
- **FR-39 — Styled interface:** All primary controls and status displays shall have purpose-built themed frames, labels, hover/pressed states, and readable contrast. Default unstyled Godot widgets shall not be visible in the shipped presentation.
- **FR-40 — Animation coverage:** Playback motion, anomaly events, correct/false marking feedback, sanity corruption, room changes, case-board updates, and scene transitions shall each be presented as smooth multi-frame effects. Screen changes shall use brief fades or equivalent analog transitions rather than hard cuts.
- **FR-41 — Audio feedback:** Playback and transport actions shall have tape/CRT-appropriate audio cues. Correct and false marks shall have distinguishable cues, and low sanity shall introduce phantom sounds. Audio shall support feedback without obscuring required visual information.

# Acceptance Criteria

- **AC-01 [FR-01]:** Running `godot --headless --path /workspace/game --quit-after 5` exits with code 0 and reports no fatal error.
- **AC-02 [FR-02–FR-04, FR-40]:** A fresh launch shows the styled VHS title first; activating Play works and fades into the archive room. The tester can subsequently reach selection, review, marking, progress, and a conclusion in the same application run.
- **AC-03 [FR-07, FR-38–FR-39]:** The archive view visibly contains the desk, detailed framed CRT, tape shelf, clipboard/case board, sanity gauge, and desk lamp, all rendered in a coherent dim retro-surveillance style with no raw default primary UI.
- **AC-04 [FR-08–FR-11]:** The selection interface contains labelled Hallway, Lab, Storage, and Courtyard tapes. Loading each produces observably different content, length, anomaly configuration, and location treatment; locked/available/completed states behave and render distinctly.
- **AC-05 [FR-12–FR-16]:** During any tape review, visible footage activity plays on the CRT, the timestamp tracks timeline direction/state, and Play, Pause, Rewind, and Fast-Forward all function. Timeline movement is clamped to the tape's beginning and end.
- **AC-06 [FR-17–FR-18]:** Reviewing the full tape set reveals at least three different localized anomaly types with distinct multi-frame visuals, embedded subtly in ordinary scene activity rather than announced by full-screen alerts.
- **AC-07 [FR-19–FR-23]:** Pausing within a real anomaly interval and selecting Mark Anomaly yields animated positive confirmation, awards points once, and updates the board. Marking outside a valid undiscovered interval yields animated negative confirmation, reduces sanity, and grants no points or progress.
- **AC-08 [FR-21]:** Re-marking an already confirmed anomaly reports that it was already recorded and does not duplicate its score, evidence node, connection, or unlock effect.
- **AC-09 [FR-25–FR-30]:** Playing through a real anomaly and making a false mark each visibly lower sanity. Below the low-sanity threshold, room/CRT distortion, phantom sounds, phantom footage elements, and non-scoring false anomalies occur. Reaching zero ends the session and disables further review interaction.
- **AC-10 [FR-31–FR-34]:** First-time correct marks visibly add evidence and connections to the case board. Completing related evidence advances the story and unlocks the final tape; resolving/reviewing it presents the facility secret and previous archivist outcome.
- **AC-11 [FR-35–FR-37]:** Advancing through the investigation triggers at least three distinct room transformations. Across them, an existing object shifts, a new item appears, and lighting changes; every transformation is visibly tied to progress and animated over multiple frames.
- **AC-12 [FR-05, FR-24]:** The player can repeat the complete select → watch/scrub → spot → pause/mark → feedback → board-update loop across tapes while all accumulated sanity, score, evidence, unlock, and room-state changes persist.
- **AC-13 [FR-38–FR-41]:** Tape playback, anomaly appearances, marking feedback, sanity effects, room changes, board updates, and screen transitions animate continuously rather than snapping. Transport, marking, and corruption audio cues are audible and semantically distinguishable.
- **AC-14 [FR-06]:** Both terminal paths are testable: zero sanity produces a clear failure ending, while completed investigation progress leads through the final tape to a clear narrative conclusion without restarting the application.
