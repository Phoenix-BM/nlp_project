# Overview

Horror Dollhouse is a complete, shippable Godot 4 micro-game in which the player explores a dark, full-size house and manipulates its miniature counterpart. Changes made to the dollhouse visibly alter the real house, allowing the player to overcome blocked routes and escape. The experience must form one uninterrupted progression from title screen to one of at least two endings, with escalating puzzles and autonomous dollhouse changes providing the horror.

The game uses two distinct but connected modes:

- **Real House mode:** side-view movement and room exploration at full scale.
- **Dollhouse mode:** a zoomed-in, clickable view for manipulating miniature furniture, doors, and switches.

The terms **real house**, **dollhouse**, **mirror action**, **anomalous room**, and **investigated anomalies** are used consistently below. A mirror action is a miniature interaction whose effect is visibly reflected in the corresponding real-house location.

## Game Purpose

The player must discover the dollhouse, learn that it controls the real house, and alternate between both scales to solve increasingly complex puzzles. The intended fantasy is uncanny scale: small, deliberate changes cause consequential full-size events, while the dollhouse gradually behaves as though it is observing and responding to the player. The player's goal is to open the real front door and escape; the outcome changes according to whether the player investigated the anomalous dollhouse rooms encountered during play.

# Functional Requirements

## 1. Application and Title Screen

- **FR-1.1:** The deliverable shall be a Godot 4 project located at `/workspace/game/` and shall launch without fatal errors.
- **FR-1.2:** Launching the game shall display a title screen before gameplay begins.
- **FR-1.3:** The title screen shall show the name **Horror Dollhouse** in a childlike, unsettling handwritten treatment with a visible dripping effect.
- **FR-1.4:** The title screen shall use a composed, non-default horror background that presents the dollhouse and its real-house counterpart as a split view or an equivalently clear creepy miniature scene. It shall not be a plain engine background or single solid-color fill.
- **FR-1.5:** The title screen shall include a visually themed Play button. Activating it shall begin the playable sequence through a brief fade transition.

## 2. Real House Exploration

- **FR-2.1:** Real House mode shall present side-view player movement through a dark, full-size house.
- **FR-2.2:** The real house shall contain at least four visually distinct explorable rooms selected from or including the attic, bedroom, kitchen, basement, and hallway. The attic shall contain the dollhouse and be reachable during the progression.
- **FR-2.3:** Each real-house room shall use identifying environmental details, surfaces, props, and lighting so that it is visually distinguishable from every other room; rooms shall not be uniform color fills.
- **FR-2.4:** Every included real-house room shall contain at least one locked or blocked passage or puzzle element connected to a dollhouse interaction.
- **FR-2.5:** The house layout shall initially feel spatially wrong through illogical room connections or blocked routes, while still exposing a deterministic, completable route as puzzles are solved.
- **FR-2.6:** Collision and traversal boundaries shall prevent the player from walking through locked doors, blocking furniture, walls, or unrevealed passages.

## 3. Dollhouse Interaction Mode

- **FR-3.1:** After finding the dollhouse in the attic, the player shall be able to enter Dollhouse mode through a clearly indicated interaction.
- **FR-3.2:** Entering Dollhouse mode shall use a smooth zoom/fade transition and shall display a composition visually distinct from Real House mode, with miniature scale conveyed by the model framing, construction, and details.
- **FR-3.3:** Dollhouse mode shall expose clearly identifiable clickable miniature elements and provide visible hover, focus, or selection feedback for elements that can currently be manipulated.
- **FR-3.4:** The player shall be able to perform all three interaction types: move at least one piece of miniature furniture, open or lock at least one miniature door, and flip at least one miniature switch or lamp control.
- **FR-3.5:** Each successful miniature interaction shall visibly animate its local response: furniture changes position, a door opens/closes or locks/unlocks, and a switch or lamp changes state and illumination.
- **FR-3.6:** The player shall be able to exit Dollhouse mode and return to Real House mode. The return shall use a smooth zoom/fade transition and preserve all persistent puzzle state.
- **FR-3.7:** Controls for entering, operating, and leaving Dollhouse mode shall be visible when relevant and shall not require restarting the application.

## 4. Mirror Mechanics and Puzzles

- **FR-4.1:** The game shall include at least three distinct mirror-mechanic puzzles, each linking a miniature manipulation to an observable change in the corresponding real-house location.
- **FR-4.2:** One mirror puzzle shall require moving a miniature bookcase; the corresponding real-house bookcase shall animate aside or otherwise visibly move to reveal a traversable hidden passage.
- **FR-4.3:** One mirror puzzle shall require switching on a miniature lamp; the corresponding dark real-house room shall visibly become illuminated, enabling the player to identify or use its route or puzzle element.
- **FR-4.4:** One mirror puzzle shall require locking a miniature door; the corresponding real-house passage shall visibly become blocked so that the threatening presence is trapped and the player's safe route or next objective becomes available.
- **FR-4.5:** A mirror action shall provide feedback at both scales: an animated change in the dollhouse and an animated environmental change, sound cue, camera cue, or status cue that makes the real-house consequence legible.
- **FR-4.6:** The core puzzle loop shall be repeatable and connected: explore a real-house area, encounter a blocked path, enter Dollhouse mode, manipulate the relevant miniature, return to or observe the real house, and traverse the newly available route.
- **FR-4.7:** Puzzle state shall persist across mode and room transitions. A solved gate shall not silently revert unless an explicitly presented autonomous horror event is part of the intended progression and leaves a valid alternative path.

## 5. Progression and Gating

- **FR-5.1:** Not all real-house or dollhouse rooms shall be accessible from the start. Earlier puzzle solutions shall unlock access to later rooms or miniature areas.
- **FR-5.2:** The first mirror puzzle shall teach a single direct miniature-to-real-world relationship. Later puzzles shall require multiple ordered actions and alternation between Real House and Dollhouse modes.
- **FR-5.3:** At least one later puzzle shall depend on a state established in the real house and then on a dollhouse manipulation; the player must return to the real house to complete or exploit the resulting change.
- **FR-5.4:** Progression shall be deterministic: at every non-ending state, the player shall retain access to the location, interaction, or clue needed to advance and shall not become permanently trapped by an allowed input sequence.
- **FR-5.5:** Newly opened rooms, solved puzzle elements, and the next actionable objective shall be communicated through visible environmental changes and concise themed prompts or cues.

## 6. Autonomous Horror Responses

- **FR-6.1:** The dollhouse shall perform at least three autonomous changes at distinct progression points; these changes shall occur without the player directly manipulating the affected element.
- **FR-6.2:** After the player leaves an eligible room, a miniature figure shall appear in that room when it is next shown, making it clear that the figure was not present before.
- **FR-6.3:** At a later progression point, previously moved miniature furniture shall visibly animate back toward its original position without player input. This event shall not make the game unwinnable.
- **FR-6.4:** At least one new anomalous dollhouse room that has no real-house counterpart shall visibly appear after a progression trigger.
- **FR-6.5:** Autonomous changes and their reveals shall use multi-frame animation, camera, lighting, and/or sound feedback sufficient for the player to notice the change; they shall not occur solely as an unannounced instantaneous state swap.
- **FR-6.6:** The player shall be able to investigate the anomalous room through an explicit, available interaction. Doing so shall set and preserve the **investigated anomalies** state; continuing toward escape without performing that interaction shall preserve the ignored state.

## 7. Final Puzzle and Endings

- **FR-7.1:** The final objective shall be a dedicated puzzle that opens the locked real-house front door and requires coordinated actions across both scales.
- **FR-7.2:** The final puzzle shall require at least one action in Real House mode and at least one manipulation in Dollhouse mode, with the required states maintained long enough for the player to alternate modes and complete the sequence.
- **FR-7.3:** Completing the final sequence shall visibly animate the real front door opening and allow the player to trigger the escape ending.
- **FR-7.4:** Escaping shall select between at least two visibly distinct outcomes based on the preserved **investigated anomalies** state: one outcome when the anomalous room was investigated and a different outcome when it was ignored.
- **FR-7.5:** Each outcome shall clearly communicate completion using distinct ending imagery and/or text, and shall provide a functional way to return to the title screen or replay.
- **FR-7.6:** The entire sequence from title screen through either ending shall be completable in one application session without a restart.

## 8. Visual, UI, and Animation Requirements

- **FR-8.1:** Real-house environments, dollhouse miniatures, player presentation, horror effects, and UI shall share a coherent illustrated horror style and a muted, unsettling palette without unrelated or conspicuously bright assets.
- **FR-8.2:** The two scales shall remain immediately distinguishable: the real house shall feel life-sized and atmospheric, while the dollhouse shall show model-like framing, miniature construction, and small-scale object detail.
- **FR-8.3:** Primary UI elements, including buttons, prompts, mode controls, and panels, shall use styled typography, borders, textures, and state feedback appropriate to the horror theme rather than raw default Godot widgets.
- **FR-8.4:** Dollhouse manipulations, their real-house mirror effects, autonomous changes, puzzle completion reveals, the final door opening, and horror reveals shall use smooth multi-frame tween or sprite animation; none of these events shall snap from start to end in one frame.
- **FR-8.5:** Title-to-gameplay, room, scale-mode, and ending transitions shall use a brief fade or equivalent animated transition rather than a hard cut.
- **FR-8.6:** Interactive and state-changing events shall provide timely visual feedback. Audio may reinforce these events but shall not be the sole indication of a required puzzle state.

# Acceptance Criteria

- **AC-BUILD (FR-1.1):** Running `godot --headless --path /workspace/game --quit-after 5` exits with code 0 and reports no fatal error.
- **AC-A1 (FR-1.2–FR-1.5):** On launch, an evaluator sees the styled Horror Dollhouse title, dripping childlike lettering, a composed horror background connecting both scales, and a themed Play button; clicking Play fades into gameplay.
- **AC-M3 (FR-2.1, FR-3.1–FR-3.7):** During one playthrough, the evaluator moves through the side-view real house, enters the zoomed dollhouse view, manipulates it, and returns to the real house through clear animated transitions with state preserved.
- **AC-M1 (FR-3.3–FR-3.5):** In Dollhouse mode, the evaluator can click navigable elements to move furniture, operate a door, and flip a switch/lamp; every action visibly animates the selected miniature element.
- **AC-M2 (FR-4.1–FR-4.5):** The evaluator completes three distinct mirror puzzles and observes (1) a miniature bookcase revealing a real hidden passage, (2) a miniature lamp illuminating a real room, and (3) a miniature locked door blocking a real passage and trapping the threat.
- **AC-D1 (FR-2.2–FR-2.6):** The evaluator can identify at least four visually distinct real-house rooms, including access to the attic containing the dollhouse; every included room contains a blocked/locked route or puzzle element linked to the dollhouse.
- **AC-D2 (FR-6.1–FR-6.5):** Across progression, the evaluator observes at least three unprompted dollhouse events: a figure appears in a room just left, furniture moves back, and a new room with no real-house counterpart appears. Each reveal is visibly animated and the game remains completable.
- **AC-D3 (FR-5.1–FR-5.5):** At game start, later areas are inaccessible. Solving earlier puzzles opens them, and later progression demonstrably requires a multi-step sequence across both modes rather than a single independent click.
- **AC-D4 (FR-6.6, FR-7.1–FR-7.6):** The evaluator completes a cross-scale final puzzle, sees the real front door open, and reaches an ending. Separate playthroughs that investigate and ignore the anomalous room produce two distinguishable outcomes.
- **AC-V1 (FR-4.5–FR-4.7):** At least one uninterrupted puzzle sequence visibly demonstrates the complete loop: find a real blocked path, switch scales, manipulate its miniature counterpart, observe the real-world change, and enter the newly accessible area.
- **AC-V2 (FR-1.2–FR-1.5, FR-3.1–FR-3.7, FR-6.1–FR-6.6, FR-7.1–FR-7.6):** Without restarting, the evaluator can proceed from title screen to real-house exploration, find and use the dollhouse, alternate scales, solve the gated puzzles, witness autonomous horror changes, and reach an ending.
- **AC-A2 (FR-8.1–FR-8.2):** All visible environments, miniatures, UI, and effects use one muted illustrated horror language, and the real and miniature scales are visually distinguishable without relying only on labels.
- **AC-A3 (FR-2.3, FR-8.2–FR-8.3):** Rooms contain illustrated surfaces and atmospheric props, the dollhouse has convincing miniature detail, and all primary UI controls are themed rather than visibly default engine widgets.
- **AC-A4 (FR-3.2, FR-3.5–FR-3.6, FR-4.2–FR-4.5, FR-6.3–FR-6.5, FR-7.3, FR-8.4–FR-8.5):** Frame-by-frame observation shows continuous animation for miniature manipulation, corresponding real-house effects, scale and scene transitions, autonomous changes, puzzle solutions, horror reveals, and the final door; no listed event is a one-frame snap or hard cut.
