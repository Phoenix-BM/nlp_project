# Overview

Courtroom Clue Trial is a compact, complete courtroom-deduction visual novel built in Godot 4. The player acts as a junior advocate who must identify contradictions in a witness's testimony by reading statements, pressing for details, inspecting evidence, and presenting the correct exhibit against the relevant statement. Incorrect accusations reduce the court's tolerance; exhausting that tolerance causes a mistrial. Solving the first contradiction must open a second interactive deduction phase before the final verdict.

The game must present a polished, self-contained vertical slice rather than a prototype: a themed title screen, an informative case brief, a connected trial sequence, authored success and failure endings, readable controls, and coherent courtroom art and feedback are all part of the playable experience.

## Game Purpose

The game should deliver the fantasy of carefully reading a witness, recognizing a false account, and changing the course of a trial with a well-timed objection. Success depends on matching facts from the evidence folder to specific testimony, not on selecting arbitrary dialogue choices. The intended emotional arc is orientation, scrutiny, rising courtroom tension, a first breakthrough, a deeper rebuttal, and either a decisive case-closed victory or a consequential mistrial.

# Functional Requirements

## 1. Runtime and Presentation Baseline

- **FR-1.1:** The deliverable must be a Godot 4 project located at `/workspace/game/` and must launch without fatal errors using `godot --headless --path /workspace/game --quit-after 5`.
- **FR-1.2:** The primary layout must be designed for 1280x720. At that resolution, dialogue, statement progress, evidence facts, credibility, and all currently available actions must remain legible and must not overlap or clip.
- **FR-1.3:** All major screens must share a coherent courtroom/case-file visual language, including a consistent palette, typography, iconography, spacing, panel hierarchy, and treatment of backgrounds, portraits, evidence, HUD, and result screens.
- **FR-1.4:** Major visual content must use authored illustrated or pixel-art assets. Courtroom backgrounds, character depictions, evidence objects, and ending variants must not be represented solely by flat fills, primitive programmatic shapes, default Godot controls, or text labels.

## 2. Title Screen and Case Brief

- **FR-2.1:** Normal startup must display a styled title screen before gameplay. It must show the game or case name, a clearly identifiable start action, a courtroom seal, a case number, and an authored courtroom or case-file background composition.
- **FR-2.2:** Activating the start action must transition to a case brief without restarting or leaving the playable flow.
- **FR-2.3:** The case brief must identify the charge, the suspect or defendant, the victim and/or incident location, and the basic situation needed to understand the testimony.
- **FR-2.4:** Before testimony begins, the brief must preview the available evidence folder with enough factual detail to let the player form deductions. It must be more substantial than a title card or single-sentence synopsis.
- **FR-2.5:** The brief must provide a clear action to enter the trial and begin testimony.

## 3. Courtroom Staging and Roles

- **FR-3.1:** The trial scene must visibly stage multiple courtroom roles. At minimum, the judge, witness, and player-side advocate/defense must be represented; at least one additional role such as prosecutor, clerk, defendant, or gallery must also appear or contribute.
- **FR-3.2:** Roles must matter beyond name labels. The witness must deliver and react to testimony challenges, the judge must issue penalties or rulings, and the advocate must initiate presses and evidence presentations. Any additional role must have visible staging, a reaction, or role-specific dialogue.
- **FR-3.3:** At least two characters must use authored portrait/sprite variants, expression changes, cut-ins, or pose changes in response to key events such as pressing, a correct objection, a penalty, or the verdict.

## 4. Testimony Navigation

- **FR-4.1:** Each deduction phase must contain multiple discrete testimony statements. Across a phase, there must be at least three statements to read and compare, with only one or two valid contradiction targets rather than every statement being equally challengeable.
- **FR-4.2:** The trial interface must always display the current testimony statement and a visible statement index or equivalent progress indicator, such as `2 / 4`.
- **FR-4.3:** The player must be able to advance to the next statement and review earlier statements. Navigation must not permanently skip an unresolved statement.
- **FR-4.4:** The player must be able to press the current statement. Pressing must reveal statement-specific new information, clarification, or a changed witness response; it must not merely repeat the original line.
- **FR-4.5:** Pressing must produce visible feedback, such as a changed portrait, a marked/expanded statement, a panel transition, or another persistent indication that new detail was revealed.
- **FR-4.6:** The interface must make the current decision state clear by visibly exposing the relevant actions: navigate statements, press, open/close evidence, and present evidence when an item is selected.

## 5. Evidence Folder

- **FR-5.1:** The case must contain at least four distinct evidence items. Each must have a unique identity and readable facts drawn from useful categories such as timestamp, location, object condition, fingerprints, map position, or witness relationship.
- **FR-5.2:** Evidence items must appear as designed physical exhibits or case materials using cards, tabs, stamps, icons, photographs, or diagrams; they must not be plain unstyled text rows.
- **FR-5.3:** Opening the evidence tray must allow the player to browse and select items without losing the current testimony statement. The tray must be closable so testimony navigation can resume.
- **FR-5.4:** Inspecting or selecting an evidence item must display its name, visual identity, and deduction-relevant facts in readable form before presentation.
- **FR-5.5:** Evidence must have differentiated logical roles. At least two different evidence items must be required for different deductions or testimony phases; no single exhibit may function as a universal solution.
- **FR-5.6:** Presenting evidence must evaluate the pair of the currently displayed statement and the selected evidence item. A valid exhibit presented against the wrong statement, or an invalid exhibit against any statement, counts as an incorrect presentation.

## 6. Contradictions, Objections, and Penalties

- **FR-6.1:** Each deduction phase must define at least one specific valid statement/evidence pairing. The authored testimony and evidence facts must make the contradiction logically explainable to the player.
- **FR-6.2:** A correct presentation must trigger a distinct objection sequence before ordinary play resumes. The sequence must visibly identify the objection and use authored dramatic feedback such as an objection banner or cut-in, screen flash, shake, portrait reaction, audio/fanfare, timed pause, or case-board update.
- **FR-6.3:** After a correct objection, the game must explain why the evidence contradicts the statement and visibly update testimony, case progress, the active phase, or another persistent case-state indicator.
- **FR-6.4:** An incorrect presentation must trigger a judge response and reduce a persistent, visible credibility/tolerance meter. All evidence choices must not succeed equally.
- **FR-6.5:** The penalty response must clearly communicate what happened through a judge warning plus visible meter loss and at least one additional reaction or effect. A temporary generic message without lasting state change is insufficient.
- **FR-6.6:** Credibility must begin above zero, decrease by a defined amount per incorrect presentation, never display below zero, and persist across both deduction phases until victory, mistrial, or a full retry.
- **FR-6.7:** When credibility reaches zero, the active trial must immediately transition to the mistrial outcome. No further testimony or evidence actions may resolve that failed run.

## 7. Second Deduction Layer and Verdict

- **FR-7.1:** Resolving the first contradiction must not end the case. It must unlock a second layer presented as a rebuttal, revised testimony, new clue, or challenged alibi.
- **FR-7.2:** The transition to the second layer must be visible and narratively explained. It must update the case state and introduce either new evidence, a newly revealed fact, or meaningfully revised testimony.
- **FR-7.3:** The second layer must require player-controlled testimony navigation and a further evidence presentation decision. It must not be resolved through text-only exposition or an automatic sequence.
- **FR-7.4:** The second deduction must use a different logical role or evidence item from the first. The final verdict becomes available only after its correct statement/evidence pairing is presented.
- **FR-7.5:** Resolving the second contradiction must transition through a courtroom ruling into the successful verdict without restarting the application.

## 8. Outcomes and Replay

- **FR-8.1:** A successful run must end on a styled, case-specific victory screen communicating the favorable verdict and that the case is closed. It must include celebratory visual/audio feedback or fanfare and a concise summary of the decisive contradictions.
- **FR-8.2:** A failed run must end on a styled, case-specific mistrial screen explaining that the case collapsed because credibility was exhausted.
- **FR-8.3:** Victory and mistrial must be visually distinct authored outcomes, using different illustrated elements, character reactions/sprites, or compositions rather than only different text or color swaps.
- **FR-8.4:** The mistrial screen must offer a retry action. Retry must reset credibility, testimony phase, statement position, pressed-state changes, evidence selection, and solved contradictions, then return the player to a defined fresh starting point such as the case brief or beginning of testimony.
- **FR-8.5:** Both outcome screens must offer navigation back to the title screen. Returning to title must leave no stale trial state that affects the next start.

## 9. Feedback, Motion, and Timing

- **FR-9.1:** Screen and panel transitions must communicate changes among title, brief, trial, evidence interaction, objection/penalty sequences, second phase, and outcomes; these states must not appear as disconnected debug menus.
- **FR-9.2:** Important dramatic beats must use authored motion or timing, including at least text reveal or dialogue pacing, panel movement or fades, and a pronounced objection/verdict effect.
- **FR-9.3:** During non-interactive dramatic sequences, unavailable controls must be disabled or ignored so repeated input cannot skip required state updates, apply duplicate penalties, or trigger multiple transitions.
- **FR-9.4:** After every press, presentation, phase change, or ruling, the interface must leave the player able to identify the current statement, current credibility, current phase/progress, and next available action.

# Acceptance Criteria

- **AC-1 (BUILD, FR-1.1):** From `/workspace/game/`, the prescribed headless Godot command exits with code 0 and reports no fatal errors.
- **AC-2 (V1, FR-2.1):** A fresh launch displays a themed, authored title composition containing the case/game name, start action, seal, and case number before any trial gameplay.
- **AC-3 (D5, FR-2.2–FR-2.5):** Starting the case opens a brief that identifies the charge, suspect/defendant, victim or location, and previews actionable evidence facts before offering entry to testimony.
- **AC-4 (M1, D3, FR-4.1–FR-4.6):** In a testimony phase, the evaluator can navigate forward and backward among at least three indexed statements, press one, and observe statement-specific new information or a changed witness response.
- **AC-5 (M2, D1, A2, FR-5.1–FR-5.5):** The evaluator can open the evidence tray, inspect at least four visually distinct exhibit cards, and read deduction-relevant facts; at least two exhibits serve different required deductions.
- **AC-6 (M3, V4, FR-5.6, FR-6.1–FR-6.3):** Presenting the correct exhibit while its contradictory statement is current produces a visible objection sequence, explains the contradiction, and persistently advances or changes the case.
- **AC-7 (M4, V4, FR-6.4–FR-6.7):** Presenting a wrong exhibit/statement pair produces a judge warning, visible dramatic feedback, and persistent credibility loss; repeated errors reaching zero lead to mistrial.
- **AC-8 (M5, FR-7.1–FR-7.4):** Solving the first contradiction unlocks a visibly introduced second testimony/rebuttal layer, and the player must navigate and solve another distinct evidence-based contradiction before a verdict is possible.
- **AC-9 (V2, FR-2.2, FR-7.5, FR-8.1–FR-8.5):** One uninterrupted session can flow from title to brief, testimony, evidence interaction, feedback, second deduction, and verdict; a separate normal run can reach mistrial and retry successfully.
- **AC-10 (D2, A3, FR-3.1–FR-3.3):** The courtroom visibly includes judge, witness, advocate, and at least one additional role with role-specific behavior, and at least two characters visibly change expression, pose, sprite, or cut-in during key events.
- **AC-11 (D4, FR-8.1–FR-8.5):** Victory and mistrial each contain case-specific text, replay/title navigation, and materially different authored illustration, character reaction, or composition.
- **AC-12 (V3, FR-1.2, FR-4.2, FR-4.6, FR-9.4):** At 1280x720, no essential UI is clipped or overlapping, and the current dialogue, statement position, evidence detail, credibility, phase, and actions are readable whenever relevant.
- **AC-13 (A1, FR-1.3–FR-1.4):** Every major screen uses consistent authored courtroom/case-file art direction; none is dominated by raw default controls, primitive shapes, or unstyled labels.
- **AC-14 (A4, V4, FR-9.1–FR-9.3):** Pressing, penalties, objections, phase changes, and verdicts have visible reactions or transitions, while objection and verdict beats use deliberate animation/timing and cannot be double-triggered by repeated input.
- **AC-15 (Boundary behavior, FR-5.3, FR-5.6, FR-6.6, FR-8.4–FR-8.5):** Closing evidence preserves the current statement; presentation is evaluated against that statement; credibility does not fall below zero; and retry or title navigation clears all transient and solved-case state.
