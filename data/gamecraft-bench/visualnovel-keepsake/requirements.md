# Overview

Keepsake is a complete, shippable micro visual novel for Godot 4. The player sorts the belongings of a deceased stranger and reconstructs that person's life from memories attached to keepsakes. The experience must be quiet, tender, and melancholy, and must allow the player to form more than one defensible understanding of the deceased person's ambiguous choices and buried secret.

The core loop is: select a keepsake, examine it, reveal a paced memory, record the resulting fragment, connect that fragment with earlier discoveries, make an interpretation, and reach a closing understanding. Keepsakes may be examined in a player-chosen order; the game must not behave like a fixed slideshow.

The game is designed for a 1280×720 viewport and must provide a continuous in-game flow from title through an ending and into replay without requiring the executable to be restarted.

## Game Purpose

The game must make the player feel that they are piecing together a life from the physical things it left behind. Its authored narrative must reveal multiple episodes or relationships from the deceased person's life, build toward a consequential secret, and let the player's discoveries and interpretations determine how that life is ultimately remembered.

# Functional Requirements

## 1. Game States and Complete Flow

- **FR-1.1 — Title:** On launch, show a styled title screen identifying the game as **Keepsake** and offering an obvious control to begin. The title must use the same memorial visual language as the rest of the game. [Source: Authored Opening; Rubric: M5, V3, A1, A3]
- **FR-1.2 — Opening:** Beginning the game must present an authored illustrated room scene and player-paced narration establishing that someone has died, the player has been asked to sort their belongings, and a box or room of objects remains. [Source: Authored Opening; Rubric: M1, M5, D5]
- **FR-1.3 — Selection state:** After the opening, show the room or belongings box with several recognizable keepsakes placed within the scene. The player must be able to select any currently available keepsake directly from this visually grounded arrangement. [Source: Examining the Keepsakes; Rubric: M2, D1, V1, A2]
- **FR-1.4 — Examination state:** Selecting a keepsake must transition to a distinct examination view that prominently illustrates the selected object and presents its associated narration or memory. A return control must take the player back to the selection state after the examination sequence. [Source: Examining the Keepsakes; Rubric: M2, V2, V3]
- **FR-1.5 — Interpretation state:** Once the implemented discovery condition for a decision point is met, present a distinct interpretation-choice state. Each offered choice must express a materially different reading of the deceased person's conduct, secret, or responsibility. [Source: Choice of Understanding; Rubric: M4, D4, V3]
- **FR-1.6 — Ending state:** A completed path must stop on a styled conclusion screen that clearly names the player's closing understanding and provides authored reflective prose explaining that reading of the life. No normal story advancement may continue beyond this screen. [Source: More Than One Way to Remember; Rubric: M5, D3, V3]
- **FR-1.7 — Replay:** Every ending must offer an in-game action to begin again or return to the title. Replay must reset run-specific examined-object, fragment, choice, and ending state so a different discovery order and ending can be pursued without relaunching the application. [Source: More Than One Way to Remember; Rubric: M5]

## 2. Player-Paced Narrative

- **FR-2.1:** Opening narration, object memories, connective reflections, and ending prose must be divided into readable lines or short passages. Clicking or pressing a supported advance key must reveal or advance the current passage; the game must neither dump an entire sequence at once nor auto-scroll it beyond the player's control. [Source: Core Vision, Authored Opening; Rubric: M1]
- **FR-2.2:** Text must reveal progressively. An advance input while a passage is still revealing must complete that passage; a subsequent advance input must move to the next passage. [Rubric: M1, A4]
- **FR-2.3:** Each text advance must create an immediate visible change in the text, illustrated scene, object presentation, or recorded-fragment state. [Rubric: V2]
- **FR-2.4:** Narrative text must remain over or alongside recognizable room, object, or memory imagery. The primary story experience must not reduce to an empty screen containing only a text box. [Rubric: M1, A1, A2]

## 3. Keepsake Selection and Examination

- **FR-3.1:** Include at least four distinct keepsakes, including the source-described categories of a faded photograph, folded letter, worn ring, and diary with a torn-out page. Each must have a visibly distinct illustration and its own specific memory content rather than a renamed or recolored generic item. [Source: Core Vision; Rubric: D1, A2]
- **FR-3.2:** From the selection state, the player must control which unexamined keepsake to inspect next. Examining one object must not force the next object or lock the run into a fixed examination order. [Source: Examining the Keepsakes; Rubric: M2]
- **FR-3.3:** Selecting an object must visibly lift, fade, or softly zoom that object into its examination presentation before or as its memory begins. [Rubric: V2, A4]
- **FR-3.4:** The selection scene must visibly distinguish examined from unexamined keepsakes while keeping the player's remaining options understandable. Previously examined content may be revisited, but revisiting it must not duplicate its fragment or corrupt progression. [Source: room worked through at player's pace; Rubric: M3, V1]
- **FR-3.5:** Every keepsake memory must contain specific authored details about a different episode, relationship, or period in the deceased person's life. Across the collection, the text must cover more than one of youth, love, estrangement, regret, grief, or reconciliation and must build emotional escalation toward the buried secret. [Source: Core Vision; Rubric: D4, D5]

## 4. Fragment Collection and Connections

- **FR-4.1:** Completing a keepsake's memory for the first time must permanently mark that object examined for the current run and add one corresponding fragment to the player's gathered knowledge. [Source: Fragments That Connect; Rubric: M3]
- **FR-4.2:** Provide an always-accessible or clearly accessible journal/memory-board view listing every gathered fragment in readable form. The display must visibly grow when a fragment is added and make the distinction between found and not-yet-found knowledge clear. Undiscovered entries must not reveal their story content. [Rubric: M3, V1]
- **FR-4.3:** Adding a fragment must produce immediate confirmation through a quiet visual flourish, such as a fade-in, placement animation, highlight, or equivalent themed acknowledgement. [Rubric: V2, A4]
- **FR-4.4:** At least one pair of fragments must explicitly connect so that the later-discovered fragment recontextualizes an earlier object or resolves a prior question—for example, a date explaining a photograph or an absence answering a claim. The resulting narration must acknowledge the connection rather than leaving it as two unrelated facts. [Source: Fragments That Connect; Rubric: D2]
- **FR-4.5:** Connection text must be state-aware: when a newly examined fragment relates to one already gathered, show connective or revised reflection appropriate to that combination. If the objects are discovered in the opposite order, the acknowledgement must still make narrative sense and must not refer to knowledge the player has not obtained. [Source: order and existing knowledge color new pieces; Rubric: M4, D2]

## 5. Interpretation, Gating, and Endings

- **FR-5.1:** The game must remember each interpretation choice for the duration of the run and provide immediate visible acknowledgement of the selected option before continuing. [Source: Choice of Understanding; Rubric: V2]
- **FR-5.2:** Fragment state must gate later content. At least one interpretation option, line of reflection, or ending route must be available only when a defined prerequisite fragment or fragment combination has been gathered. Locked knowledge must not be presented as though discovered. [Source: Choice of Understanding; Rubric: M4]
- **FR-5.3:** Interpretation options must ask the player to take genuinely different positions, such as judging versus forgiving an ambiguous decision, believing versus doubting an account, or preserving versus exposing a secret. Options must not be cosmetic paraphrases leading through identical prose. [Source: Choice of Understanding; Rubric: D4]
- **FR-5.4:** Provide at least two meaningfully distinct authored endings. Each ending must differ in its explanation and emotional understanding of the deceased person's life, not merely in title, and must be determined by both gathered-fragment conditions and at least one remembered interpretation choice. [Source: More Than One Way to Remember; Rubric: M4, D3]
- **FR-5.5:** A player taking a different valid discovery path and interpretation on replay must be able to reach a different ending. All endings must be reachable through normal in-game actions rather than debug controls. [Source: More Than One Way to Remember; Rubric: D3, M5]

## 6. Interface, Art, and Presentation

- **FR-6.1:** At 1280×720, narration, keepsake targets, navigation controls, choice text, and fragment entries must be fully visible, legible, and non-overlapping. No critical content or control may be clipped. [Rubric: V1]
- **FR-6.2:** Title, opening, selection, examination, interpretation, journal, and ending states must each have a recognizable layout or heading so the player's current phase is unambiguous. [Rubric: V3]
- **FR-6.3:** Use a coherent quiet memorial art direction throughout: a deliberate muted palette, gentle readable typography, soft illustrated framing, and consistent treatment of panels and controls. Primary UI must be themed and must not visibly use raw default Godot widgets. [Source: Core Vision; Rubric: A1, A3]
- **FR-6.4:** Use authored illustrated or pixel-art assets for the room/box background and for every selectable keepsake. Objects must be recognizable from their imagery rather than relying on text labels or primitive geometric placeholders. [Rubric: A1, A2]
- **FR-6.5:** Style the narration frame, fragment journal/board, object-selection interface, interpretation choices, title, and endings as parts of the same intimate memory interface. Controls must have visible normal, hover/focus, and selected states where applicable. [Rubric: A3, V2]
- **FR-6.6:** Use soft fades between major states and gentle atmospheric motion such as drifting dust or shifting warm light. State changes must be unhurried but must leave controls responsive and make the result of input immediately apparent. [Rubric: V2, V3, A4]

## 7. Runtime and State Integrity

- **FR-7.1:** The delivered Godot 4 project must launch at `/workspace/game/` using `godot --headless --path /workspace/game --quit-after 5`, exit successfully, and produce no fatal errors. [Rubric: BUILD]
- **FR-7.2:** The player must not enter an interpretation or ending before its configured prerequisites are satisfied, become stranded without a usable navigation/advance control, or lose gathered fragments while moving among the room, examination, and journal views. [Rubric: M3, M4, M5]
- **FR-7.3:** Repeated input during text reveal or transitions must not skip an interpretation without selection, add duplicate fragments, trigger multiple simultaneous transitions, or bypass the ending state. [Derived boundary condition for M3, M5, V2]

# Acceptance Criteria

- **AC-1 (BUILD):** Running `godot --headless --path /workspace/game --quit-after 5` returns exit code 0 with no fatal errors. [FR-7.1]
- **AC-2 (M1):** Starting a run displays an illustrated opening with progressively revealed narration. A player can complete the current line and advance subsequent lines by click or supported key; the sequence does not dump or auto-scroll all prose. [FR-1.2, FR-2.1–FR-2.4]
- **AC-3 (M2, D1, A2):** In the room/box scene, at least the photograph, letter, ring, and torn-page diary appear as distinct recognizable illustrated objects. The player can choose any available object, see it presented in an examination view with its unique memory, return, and choose another in a different order. [FR-1.3–FR-1.4, FR-3.1–FR-3.3]
- **AC-4 (M3):** Completing an object's memory marks it examined and adds exactly one readable entry to the journal/memory board. The entry persists through other examinations; revisiting the same object does not duplicate it; undiscovered story text remains hidden. [FR-3.4, FR-4.1–FR-4.3]
- **AC-5 (M4, D2):** Following two different examination orders demonstrates state-aware connective prose, and at least one later option, line, or route appears only after its required fragment combination has been gathered. No branch refers to an unfound fact. [FR-4.4–FR-4.5, FR-5.2]
- **AC-6 (D4, D5):** Reading all object memories reveals multiple distinct life episodes or relationships, an emotionally consequential secret, and sustained authored prose with specific details, escalation, and reflection. Interpretation options articulate meaningfully different judgments of the deceased person's actions. [FR-3.5, FR-5.3]
- **AC-7 (D3):** Two normal playthroughs using different discoveries and interpretations can reach at least two endings whose titles and conclusion prose express genuinely different understandings. Each route depends on both fragment state and a remembered interpretation choice. [FR-5.1, FR-5.4–FR-5.5]
- **AC-8 (M5):** One uninterrupted session can traverse title → opening → free-order selection/examination → interpretation → styled ending → title or new run. The ending halts ordinary advancement, and replay resets run state without relaunching the game. [FR-1.1–FR-1.7]
- **AC-9 (V1, V3):** At 1280×720, all critical text and controls are readable, non-overlapping, and unclipped. Title, selection, examination, interpretation, journal, and ending states are visually distinguishable, and the ending is unmistakable. [FR-6.1–FR-6.2]
- **AC-10 (V2, A3, A4):** Object selection, fragment acquisition, choice selection, text advancement, and state transitions each produce immediate visible feedback. The interface uses themed frames and controls, progressive text, object lift/fade/zoom, fragment flourish, soft scene fades, and gentle atmospheric motion rather than default widgets and hard cuts. [FR-3.3, FR-4.3, FR-6.3–FR-6.6]
- **AC-11 (A1, A2):** Title, room, objects, and endings share a coherent muted illustrated or pixel-art style. The room and all keepsakes use recognizable authored imagery and are not predominantly flat primitives, bare labels, or placeholder geometry. [FR-6.3–FR-6.5]
- **AC-12 (State integrity):** Rapid or repeated advance/selection input does not duplicate fragments, skip an unmade decision, initiate overlapping transitions, strand the player, erase current-run knowledge, or continue the story past its ending. [FR-7.2–FR-7.3]
