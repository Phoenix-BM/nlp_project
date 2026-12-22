# Overview

Detective Noir is a complete, shippable detective-deduction visual novel built in Godot 4. The player acts as a private investigator in a rain-soaked noir city, selects a self-contained case, searches illustrated locations for evidence, interviews suspects and witnesses, constructs connections on a deduction board, and submits a final accusation. The game must emphasize careful reading, cross-referencing, timeline analysis, and logical elimination rather than action or reflexes.

The playable flow is: **title screen → case board → investigation and interviews → deduction board → accusation → solved or failed result → return to the case board/title flow**. No restart of the application may be required between these phases.

## Game Purpose

The game shall deliver the tension of solving morally grey mysteries in which all information needed for the correct solution is obtainable, but no single clue gives away the answer. Players must distinguish relevant evidence from red herrings, test alibis against time and place, uncover contradictions by pressing dialogue statements, and connect evidence to suspects, timelines, and motives before accusing a culprit.

The intended experience is a polished vertical slice suitable for public release. Its writing, illustrated environments, character portraits, evidence art, interface, transitions, and feedback shall share a coherent classic-noir identity: rain, deep shadows, dim lighting, city silhouettes, muted tones, trench coats, fedoras, cigarette smoke where appropriate, and understated jazz-style audio.

# Functional Requirements

## 1. Application, Title, and Case Selection

- **FR-1.1** The deliverable shall be a valid Godot 4 project located at `/workspace/game/` and shall start without fatal errors using `godot --headless --path /workspace/game --quit-after 5`.
- **FR-1.2** Normal startup shall display a styled title screen rather than entering gameplay directly. The title screen shall visibly present the name **Detective Noir**, noir city imagery, rain and shadow atmosphere, and an action that opens the case board.
- **FR-1.3** The case board shall offer at least two selectable, self-contained cases and display a difficulty level for each case. Selecting a case shall initialize that case's investigation state and open its introductory crime scene.
- **FR-1.4** Each major screen shall identify the current case and phase (case selection, investigation, interview, deduction, accusation, or result) and expose the actions available in that phase.
- **FR-1.5** The player shall be able to move through the complete game loop without restarting the application. After either result outcome, the player shall be able to return to the case board and select a case again.

## 2. Case Content and Logical Structure

- **FR-2.1** Each case shall define a victim or central crime, a culprit, the method or weapon used, the time or time window of the crime, and a motive. These values shall form that case's correct accusation.
- **FR-2.2** Each case shall contain at least three suspects. Every suspect shall have a distinct name, personality, motive, alibi, relationship to the victim, dialogue content, and illustrated visual appearance; suspects shall not be interchangeable variants of the same content.
- **FR-2.3** Each case shall contain at least five collectible evidence items spanning physical, testimonial, and documentary evidence. Evidence shall play different roles in the reasoning chain, and at least one item per case shall be a red herring that is not required for the correct solution.
- **FR-2.4** Each case shall contain multiple visitable locations, including a crime scene, at least one suspect-associated location such as a home or workplace, and at least one public location. Each location shall have distinct illustrated scenery and unique investigative or interview content.
- **FR-2.5** Each case's correct conclusion shall require cross-referencing multiple clues. At minimum, the reasoning chain shall require the player to check an alibi against timeline or location evidence and identify a contradiction; neither the culprit nor the full accusation shall be established by one clue alone.
- **FR-2.6** All evidence required to derive the correct accusation shall be obtainable before the player makes an accusation. Misleading statements and red herrings may obscure the solution but shall not make it logically indeterminate.

## 3. Crime-Scene and Location Investigation

- **FR-3.1** Every crime scene shall provide at least three clickable hotspots embedded in the illustrated environment. Hotspots shall correspond to visible or contextually placed objects rather than plain menu entries.
- **FR-3.2** Activating an undiscovered hotspot shall reveal its evidence or investigative observation and provide a visible discovery effect. If it yields evidence, that evidence shall be added persistently to the case notebook.
- **FR-3.3** Activating an already discovered hotspot shall show its known information without duplicating the notebook entry.
- **FR-3.4** Locations beyond the crime scene shall contain their own discoverable evidence, observations, or characters; changing location shall update the background, available hotspots, and location label.
- **FR-3.5** The investigation interface shall provide access to the case notebook, available locations, interviews present at the current location, and the deduction board while preserving all discoveries and deductions made during the case.

## 4. Notebook and Evidence

- **FR-4.1** The notebook shall list every evidence item found in the active case and clearly distinguish undiscovered content from discovered content without revealing undiscovered details.
- **FR-4.2** Selecting discovered evidence shall display its name, evidence type, description, source/location, and relevance or investigative implication.
- **FR-4.3** Physical objects shall have illustrated object imagery; evidence variants shall not be represented solely by text labels, color swaps, or geometric placeholders.
- **FR-4.4** Newly obtained testimonial evidence and contradictions from interviews shall be recorded in the notebook using the same persistent evidence model as scene discoveries.

## 5. Interviews and Statement Pressing

- **FR-5.1** Every suspect shall be interviewable and shall present dialogue that supplies case-relevant information about motives, relationships, whereabouts, observations, or evidence.
- **FR-5.2** During an interview, the current speaker, a distinct illustrated portrait, and the current statement shall be visible. Dialogue controls shall allow the player to advance and to press eligible statements.
- **FR-5.3** Pressing a statement shall produce a meaningful response rather than merely repeat the line. Across each case, pressing shall be able to uncover at least one new evidence item or detail and at least one contradiction relevant to checking testimony.
- **FR-5.4** When pressing unlocks evidence or a contradiction, the game shall show explicit feedback and add the unlocked information to the notebook. Re-pressing shall not create duplicate evidence.
- **FR-5.5** Characters may lie, omit information, or mislead, but their statements and reactions shall remain consistent with the case's authored solution and deduction chain.

## 6. Deduction Board

- **FR-6.1** The deduction board shall display cards for discovered evidence and the case's suspects, timeline facts, and motives. Cards shall use styled case-file presentation and visually distinguish their categories.
- **FR-6.2** The player shall create a connection by dragging from a valid connection point on one card to a valid connection point on another card. At minimum, discovered evidence shall be linkable to suspects, timelines, and motives.
- **FR-6.3** A completed connection shall remain visible when the player leaves and returns to the board and shall persist until the case ends or the player removes/replaces it through an exposed board interaction.
- **FR-6.4** The board shall visibly render links between their endpoints and shall prevent or clearly reject invalid links and exact duplicate links.
- **FR-6.5** Authored correct connections shall produce visible confirmation when made. Connections shall be recorded as part of the player's deduction state and shall form the basis of the deduction-accuracy calculation and accusation readiness.
- **FR-6.6** The board shall support genuine reasoning by making the relevant evidence, alibis, timeline facts, contradictions, suspects, and motives simultaneously inspectable or reachable without erasing prior links.

## 7. Accusation, Credibility, and Outcomes

- **FR-7.1** The active case shall have a visible credibility value. Credibility shall begin above zero and shall persist across investigation, interviews, deductions, and repeated accusation attempts within that case.
- **FR-7.2** The accusation interface shall require one selection in each of three categories: **who** committed the crime, **what method or weapon** was used, and **when** it occurred. Submission shall be unavailable until all three selections are made.
- **FR-7.3** An accusation shall be correct only when all three selections match the case's authored solution.
- **FR-7.4** A correct accusation shall solve the case and trigger a dramatic, case-specific reveal sequence that explains the culprit, method, time, motive, and the multi-clue reasoning chain before showing the solved result.
- **FR-7.5** An incorrect accusation shall show explicit penalty feedback, reduce credibility by a defined positive amount, and allow the player to continue if credibility remains above zero. It shall not disclose the full correct answer.
- **FR-7.6** When an incorrect accusation reduces credibility to zero, the case shall go cold and transition to the failed result. Both the solved and failed outcomes shall be reachable through normal play.
- **FR-7.7** Credibility changes shall be immediately readable, including the amount lost or an equivalent before/after indication.

## 8. Results and Scoring Summary

- **FR-8.1** Solved and failed results shall use distinct, case-specific narrative text. The solved result shall conclude the mystery; the failed result shall describe the consequences of the case going cold without presenting a generic failure-only message.
- **FR-8.2** Both outcomes shall summarize evidence found for the active case, showing the number found and the discovered evidence names or equivalent itemized summary.
- **FR-8.3** Both outcomes shall display a deduction-accuracy rating derived from the player's board state by comparing player-created links with the case's authored correct links. The same calculation shall be used for both outcomes, and its result shall be displayed as a percentage, grade, or clearly labeled tier.
- **FR-8.4** The result screen shall provide a clear action to return to case selection and may also provide a replay action for the completed case.

## 9. Presentation, Assets, Feedback, and Audio

- **FR-9.1** Crime scenes and other locations shall use real illustrated or pixel-art environment assets with atmospheric detail such as shadows, rain streaks, and dim lighting. Flat solid-color backgrounds and untextured geometry shall not be the primary scene art.
- **FR-9.2** Each suspect shall use a distinct illustrated or pixel-art portrait/figure and suitable expressions or portrait variants for dialogue reactions. Character designs shall visibly belong to the noir setting through costume, silhouette, pose, or period styling.
- **FR-9.3** The title, case board, notebook, deduction board, dialogue, accusation, and result interfaces shall use a coherent noir visual language. The notebook shall evoke leather binding, evidence cards shall resemble case files, and controls shall not retain default Godot styling.
- **FR-9.4** Important events shall have visible, authored feedback: evidence discovery, contradiction/evidence unlock, correct deduction connection, invalid connection, wrong-accusation credibility loss, and correct-accusation reveal.
- **FR-9.5** Transitions between major phases shall use dramatic noir staging such as fades to black, spotlight reveals, shadow wipes, or equivalent authored effects. The correct reveal shall be more visually dramatic than routine navigation.
- **FR-9.6** Rain ambience and restrained jazz/noir-style music or sound design shall support the atmosphere without obscuring dialogue or evidence text.
- **FR-9.7** All screens shall remain readable at 1280×720. Evidence details, suspect dialogue, board connections, accusation choices, phase labels, and credibility shall not overlap critically or extend beyond the usable viewport, and available options shall remain selectable.

## 10. State and Boundary Behavior

- **FR-10.1** State shall be scoped to the active case. Starting or replaying a case shall reset that case's found evidence, dialogue unlocks, board links, accusation selections, credibility, and result state.
- **FR-10.2** Navigation among locations, notebook, interviews, and deduction board shall not lose collected evidence, unlocked contradictions, created links, or current credibility.
- **FR-10.3** Actions that are unavailable because of missing prerequisites shall be visibly disabled or shall return a concise explanation; they shall not silently fail. Examples include linking undiscovered evidence and submitting an incomplete accusation.
- **FR-10.4** Input during a transition or reveal shall not cause duplicate discoveries, duplicate links, multiple credibility deductions for one submitted accusation, or skipped outcome state.

# Acceptance Criteria

- **AC-1 (BUILD; FR-1.1):** Running `godot --headless --path /workspace/game --quit-after 5` exits with code 0 and reports no fatal errors.
- **AC-2 (V1; FR-1.2–FR-1.3, FR-9.1, FR-9.3):** Normal startup shows a styled Detective Noir title screen with authored rain, shadow, and city imagery; the player can open a case board containing at least two cases with displayed difficulty levels.
- **AC-3 (M5, V2; FR-1.3–FR-1.5, FR-7.4–FR-7.6, FR-8.4):** In one uninterrupted run, a tester can traverse title, case selection, investigation/interview, deduction, accusation, and result, then return. Separate playthroughs can reach both solved and failed results, and every phase is visibly identified.
- **AC-4 (M1; FR-3.1–FR-3.3, FR-4.1–FR-4.3, FR-9.4):** A crime scene contains at least three environment hotspots. Clicking each reveals information with a discovery effect, and evidence-producing hotspots create exactly one notebook entry containing description, source, and relevance.
- **AC-5 (D1; FR-2.3, FR-4.2–FR-4.4):** Inspection of each case confirms at least five collectible items across physical, testimonial, and documentary types, with distinct roles and artwork, including at least one identifiable red herring.
- **AC-6 (D2; FR-2.2, FR-5.1–FR-5.2, FR-9.2):** Each case has at least three suspects with different motives, alibis, victim relationships, personalities, dialogue, and visibly distinct authored portraits.
- **AC-7 (D3; FR-2.4, FR-3.4):** Each case permits visits to a crime scene, a suspect-associated location, and a public location; their illustrated settings and available evidence or characters differ.
- **AC-8 (M4; FR-5.1–FR-5.5):** A tester can interview suspects, advance useful dialogue, and press statements. In each case, pressing can unlock at least one evidence/detail and one contradiction, gives visible feedback, and records each unlock once.
- **AC-9 (M2; FR-6.1–FR-6.6):** On the deduction board, a tester can drag links from discovered evidence to suspect, timeline, and motive cards. Valid connections remain visible after leaving and returning; invalid and duplicate links are rejected or identified; correct links receive confirmation.
- **AC-10 (D4; FR-2.5–FR-2.6, FR-6.6):** Solving each case requires at least one alibi/timeline check, one identified contradiction, and multiple clues. No single clue states the entire correct who/method/when accusation, and all required clues can be obtained before accusation.
- **AC-11 (M3; FR-7.1–FR-7.7):** The accusation screen requires who, method/weapon, and when. The exact correct triple triggers a reveal and solved result. A wrong triple visibly reduces credibility without revealing the answer; repeated wrong submissions can reduce credibility to zero and reach failure.
- **AC-12 (D5; FR-8.1–FR-8.3):** For each case, both solved and failed result screens contain case-specific narrative conclusions, an evidence-found summary, and a deduction-accuracy rating computed from authored correct versus player-created board links.
- **AC-13 (V3; FR-4.2, FR-5.2, FR-6.4, FR-7.1–FR-7.2, FR-9.7):** At 1280×720, notebook details, dialogue, board cards and links, credibility, and accusation options are legible, do not critically overlap, remain inside the viewport, and are selectable.
- **AC-14 (V4; FR-3.2, FR-6.5, FR-7.4–FR-7.7, FR-9.4–FR-9.5):** Visible feedback is present for evidence discovery, correct deductions, invalid links, contradiction unlocks, wrong-accusation penalties, and the dramatically staged correct reveal.
- **AC-15 (A1–A4; FR-9.1–FR-9.5):** Environments, evidence objects, suspects, cards, notebook, UI chrome, and transitions use cohesive authored illustrated or pixel-art assets in a muted noir palette. Primary presentation is not composed of default Godot widgets, flat fills, programmatic shapes, text-only substitutes, or simple color-swap variants.
- **AC-16 (State integrity; FR-10.1–FR-10.4):** Evidence, unlocks, links, and credibility persist while navigating within a case; replay resets the case; incomplete or unavailable actions explain their prerequisites; repeated input cannot duplicate rewards or penalties.
