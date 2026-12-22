# Overview

**Last Signal** is a complete, shippable micro visual novel for Godot 4. It is set during one night at a powered radio station in a post-apocalyptic world. The player is the station's night watch operator and must respond to survivor calls while managing scarce resources and deciding whom to trust.

The playable flow is: styled title screen → authored opening → a sequence of distinct radio calls and decisions → a state-dependent ending → replay or return to title. Dialogue is player-paced, decisions have visible costs and consequences, and choices made early in the night affect later options, returning callers, and the ending. The game must feel like a polished survival drama rather than a linear script, prototype, or debug interface.

## Game Purpose

The game shall deliver the fantasy of maintaining a fragile lifeline while it runs out. Its core loop is **listen, weigh, decide, live with it**:

1. Listen to an authored plea from a distinct caller.
2. Compare the caller's needs and credibility with the station's remaining resources.
3. Select a materially different response, such as helping, refusing, questioning, talking the caller down, or opening the station.
4. See the response, resource cost, and narrative consequence register immediately.
5. Carry the resulting resource and decision state into subsequent calls and the conclusion at dawn.

The intended emotional outcome is sustained tension between generosity and survival. Helping can exhaust the station; refusing can preserve it while harming others; investigation or trust can expose danger or reveal a darker truth. The final outcome must reflect the player's accumulated conduct.

# Functional Requirements

## 1. Application and Playable Flow

- **FR-1.1:** The game shall be implemented as a Godot 4 project that launches successfully from `/workspace/game/` using `godot --headless --path /workspace/game --quit-after 5` without fatal errors.
- **FR-1.2:** On launch, the game shall display a styled title screen identifying the game as **Last Signal** and providing an in-game control to begin the night watch.
- **FR-1.3:** Beginning a watch shall initialize all resources, decision flags, caller states, and narrative progress to their starting values, then transition into an authored opening that establishes the radio station, the silent world outside, and the resources under the player's care.
- **FR-1.4:** The complete loop shall be connected through in-game controls without requiring the executable to restart: title → opening → calls and decisions → ending → take the watch again or return to title.
- **FR-1.5:** Narrative progression shall eventually reach an ending for every valid play path. Once an ending is reached, normal dialogue/call progression shall halt until the player chooses replay or return to title.
- **FR-1.6:** Starting a replay shall reset the night fully so the player can make different choices and reach different content.

## 2. Player-Paced Narrative

- **FR-2.1:** Opening narration, call dialogue, consequence text, and inter-call narration shall be presented as paced, readable units rather than an entire scene dumped at once or an uncontrolled auto-scroll.
- **FR-2.2:** The player shall advance to the next narrative unit with a visible click target and/or a documented keyboard control.
- **FR-2.3:** Each dialogue unit shall identify its speaker or clearly identify it as narration. Callers shall use stable, distinguishable names or call signs.
- **FR-2.4:** Text shall reveal progressively. If the player activates advance while a line is still revealing, the current line shall complete; a subsequent activation shall advance the story.
- **FR-2.5:** Advancing a line shall create visible feedback by changing at least one of the dialogue text, speaker, portrait/radio state, scene treatment, resource state, or available choices.
- **FR-2.6:** The station and calls shall remain visually grounded in recognizable radio-station imagery; the experience shall not consist only of an empty background and dialogue box.

## 3. Calls and Choices

- **FR-3.1:** The night shall contain several distinct calls or chapters, not a repeated version of one encounter.
- **FR-3.2:** Callers shall differ in voice, circumstances, requested help, credibility, and dilemma. The authored cast shall cover the described dramatic roles: a family obstructed at a roadblock, a stranger with suspicious knowledge, and a voice that may be bait, or clearly equivalent situations.
- **FR-3.3:** At least one character shall recur or call back, and the content or availability of that return shall depend on a prior player decision.
- **FR-3.4:** Each principal call shall culminate in a choice among at least two distinct responses. Across the night, available response types shall include equivalents of sending supplies, opening the door, talking someone down, refusing assistance, and probing for the truth.
- **FR-3.5:** Choice labels shall communicate the intended action. Any resource cost shall be shown on or adjacent to the option before selection.
- **FR-3.6:** Selecting a choice shall visibly highlight or otherwise acknowledge the selected option before or during the resulting transition.
- **FR-3.7:** Distinct choices shall lead to distinct authored consequences observable through caller reaction, consequence dialogue, resource changes, later content, or ending eligibility. Choices shall not all converge immediately to identical content and state.
- **FR-3.8:** The writing shall sustain a survival-drama tone through scene texture, pressure, escalating stakes, moral uncertainty, and explicit consequences. Helping, refusing, risky trust, and cruelty shall be felt in subsequent prose rather than represented only as numerical changes.

## 4. Resources and Persistent State

- **FR-4.1:** The player shall manage at least two limited resources representing supplies, generator power, station trust, or equivalent constraints. Resource names and units shall remain consistent throughout the game.
- **FR-4.2:** Current resource totals shall remain readable throughout active gameplay, including dialogue and choice phases.
- **FR-4.3:** Choices shall change resources according to defined costs or consequences. Helping shall cost a relevant resource, and totals shall never silently remain unchanged when a displayed cost is paid.
- **FR-4.4:** A resource change shall be communicated immediately through an animated meter or counting value and a visible indication of the amount gained or lost.
- **FR-4.5:** Resource values shall obey defined bounds. A costly action shall never reduce a resource below its minimum or be performed for free.
- **FR-4.6:** If the player cannot afford an action, that option shall be disabled or the attempted action shall produce a clear explanation that it is unavailable; its promised outcome shall not occur.
- **FR-4.7:** The game shall persist resource totals, consequential decision flags, and relevant caller states for the duration of the watch.
- **FR-4.8:** Later content shall inspect accumulated state, not merely the immediately preceding choice. State shall gate at least two observable later outcomes among response availability, altered dialogue/scene beats, caller returns, rescue possibilities, or endings.
- **FR-4.9:** Low resources shall materially restrict what the player can do. A generous, depleted path and a cautious, well-stocked path shall diverge by more than one substituted sentence.
- **FR-4.10:** At least one early decision shall have an explicit, visible consequence later in the night, such as a changed callback, newly enabled or blocked action, changed reputation, or ending condition.

## 5. Night Progression and Endings

- **FR-5.1:** The narrative shall visibly progress through the night toward dawn, using framed inter-call transitions, chapter/call identifiers, time cues, or equivalent presentation.
- **FR-5.2:** The game shall implement multiple materially distinct authored endings determined by accumulated resources and decisions. At minimum, two different endings must be reachable through ordinary play; the target content set should represent the source outcomes of a beacon that saved many, a cold survivor who outlasted others, a station that gave until nothing remained, and a darker truth uncovered.
- **FR-5.3:** Ending selection shall evaluate the full watch state and apply unambiguous conditions or priorities so every reachable state resolves to exactly one ending.
- **FR-5.4:** Each ending shall have its own conclusion text and outcome, name what the player's watch became, and explain the fate or legacy produced by the player's conduct. Endings shall not be the same conclusion with only a different title.
- **FR-5.5:** Endings shall appear on a dedicated, styled result screen that is unmistakably different from an active call and includes controls to take the watch again and/or return to title.

## 6. Interface, Art, and Presentation

- **FR-6.1:** At a 1280×720 viewport, all dialogue/narration, speaker identification, choice options, resource totals, and navigation controls shall be legible, fully visible, and free of critical overlap or clipping.
- **FR-6.2:** The interface shall make the current phase unambiguous: title, opening/narration, active call, decision, inter-call transition, or ending.
- **FR-6.3:** Title, opening, calls, choices, transitions, and endings shall share a coherent tense post-apocalyptic art direction using a deliberate muted palette, consistent typography, and weathered emergency-radio framing.
- **FR-6.4:** The station and narrative scenes shall use authored illustrated or pixel-art backdrops. Callers shall be evoked through portraits, atmospheric scene imagery, and/or a visually emphasized radio presence. Flat primitives, empty backgrounds, bare waveform lines, or untextured rectangles shall not serve as the primary scene art.
- **FR-6.5:** Dialogue frames, speaker name plates, resource meters/readouts, choice controls, title treatment, and ending panels shall use a consistent custom theme with illustrated/weathered frames, fitting icons or gauges, and styled typography. Raw default Godot controls shall not be visibly used as the primary interface.
- **FR-6.6:** Scene and call changes shall use atmospheric transitions such as fades, radio-static interference, or signal tuning rather than only instantaneous hard cuts.
- **FR-6.7:** Active scenes shall include restrained ambient motion beyond text reveal, such as flickering station light, drifting static/noise, or a pulsing signal indicator.
- **FR-6.8:** Motion and effects shall preserve text readability and shall not obscure choices, resource values, or navigation controls.

## 7. Feedback and Boundary Behavior

- **FR-7.1:** During narrative text, only progression input shall advance the current narrative unit; during a decision, progression shall pause until the player selects an enabled choice.
- **FR-7.2:** Repeated input shall not apply a choice or its resource cost more than once.
- **FR-7.3:** After a choice is committed, the choice controls shall become inactive while the consequence is presented.
- **FR-7.4:** A transition between calls shall clearly acknowledge the previous consequence and establish the next call, preventing an unexplained jump between speakers or scenes.
- **FR-7.5:** All interactive controls shall have clear normal, hover/focus, pressed/selected, and disabled states as applicable, with sufficient visual distinction to make input results apparent.

# Acceptance Criteria

- **AC-1 (BUILD; FR-1.1):** Running `godot --headless --path /workspace/game --quit-after 5` exits with code 0 and reports no fatal errors.
- **AC-2 (M5; FR-1.2–FR-1.6, FR-5.5):** A tester can use only in-game controls to start at the title, begin the watch, complete all calls, reach a halted ending screen, and replay or return to title without relaunching.
- **AC-3 (M1; FR-2.1–FR-2.6):** Dialogue and narration appear in player-paced units over recognizable radio-station presentation; the player controls advancement, text reveals progressively, and every unit has a readable speaker or narration identity.
- **AC-4 (M2; FR-3.4–FR-3.7):** During calls, a tester is offered distinct responses. Selecting different responses produces visibly different authored consequences in dialogue, caller reaction, resources, later content, or ending path.
- **AC-5 (M3; FR-4.1–FR-4.6):** Limited resources are continuously visible, costly choices visibly deduct their displayed costs, and an unaffordable choice is disabled or clearly rejected without applying its outcome or taking a value below the allowed minimum.
- **AC-6 (M4, D2; FR-3.3, FR-4.7–FR-4.10):** In two playthroughs using different early decisions and spending patterns, at least two later differences can be observed in available options, dialogue/scenes, returning callers, rescue possibilities, or endings. At least one difference depends on state accumulated before the immediately preceding choice.
- **AC-7 (D1, D4; FR-3.1–FR-3.3):** One completed watch contains several calls/chapters with distinct voices and dilemmas, including the family-at-a-roadblock, suspiciously informed stranger, and possible-bait roles or clear equivalents, plus at least one state-dependent returning character.
- **AC-8 (D3; FR-5.2–FR-5.4):** At least two ordinary play paths reach endings with materially different named outcomes and conclusion prose. The endings are selected from accumulated choices/resources and are not debug-only screens or retitled copies.
- **AC-9 (D5; FR-3.8, FR-5.4):** Across the opening, calls, consequences, and endings, authored prose establishes the setting, differentiates caller voices, escalates pressure, and explicitly conveys the human cost of helping, refusing, trusting, or exploiting callers; no placeholder prose remains.
- **AC-10 (V1; FR-6.1):** At 1280×720, speaker names, dialogue, choices, resource readouts, and required controls remain readable, distinguishable, unclipped, and non-overlapping in every phase.
- **AC-11 (V2; FR-2.4–FR-2.5, FR-3.6, FR-4.4, FR-7.2–FR-7.5):** Advancing text changes the presentation; selecting a response gives an immediate selected/acknowledged state; resource changes animate visibly; controls expose hover/focus/pressed/disabled states; and a choice cannot be charged twice.
- **AC-12 (V3; FR-5.1, FR-5.5, FR-6.2, FR-7.4):** Title, calls, decisions, inter-call transitions, and endings are visually distinguishable, and the player can identify the current phase and progression toward dawn without relying on external instructions.
- **AC-13 (A1–A3; FR-6.3–FR-6.5):** All phases use a coherent muted post-apocalyptic visual language, real illustrated or pixel-art scene assets, atmospheric caller representation, and a custom themed interface. The presentation is not dominated by default widgets, flat primitive shapes, empty panels, or placeholder art.
- **AC-14 (A4; FR-2.4, FR-4.4, FR-6.6–FR-6.8):** A normal playthrough visibly demonstrates progressive text reveal, animated resource updates, atmospheric scene/call transitions, and persistent ambient motion, without compromising readability.
- **AC-15 (Traceability/completeness):** Every rubric criterion is covered by at least one acceptance criterion: BUILD→AC-1; M1→AC-3; M2→AC-4; M3→AC-5; M4→AC-6; M5→AC-2; D1→AC-7; D2→AC-6; D3→AC-8; D4→AC-7; D5→AC-9; V1→AC-10; V2→AC-11; V3→AC-12; A1–A3→AC-13; A4→AC-14.
