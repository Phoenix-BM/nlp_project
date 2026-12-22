# Overview

**Debate Club** is a complete, playable Godot 4 academic-thriller visual novel. The player is a student investigator who explores school locations, collects evidence, and uses that evidence during formal debates to expose contradictions. The game must form one uninterrupted, replayable flow from the title screen through investigation, multiple suspect debates, a final culprit accusation, and a styled result screen.

The game is designed for a 1280×720 presentation. Its visual identity must consistently combine illustrated school environments, distinct character portraits, case-file evidence design, and formal debate staging. Core information and interactions must remain readable and usable at that resolution.

## Game Purpose

The player's goal is to gather enough reliable evidence to recognize lies, present the one item that directly disproves each contradictable statement, preserve their reputation by avoiding unsupported objections, and use information accumulated across all debate rounds to identify the true culprit.

The intended experience alternates observation and deduction with brief moments of timing pressure. Investigation teaches the facts; debates require the player to read several plausible claims, notice a specific conflict, select the matching proof, and object while the relevant statement is available. Correct objections reveal new case information and lead to harder claims. Incorrect or poorly timed objections reduce reputation, and depletion of reputation loses the debate.

# Functional Requirements

## 1. Application and Game Flow

- The project shall run as a Godot 4 game and launch without a fatal error.
- Normal startup shall open a styled title screen rather than entering gameplay directly. The title screen shall communicate the game title, school setting, investigation theme, and academic-thriller tone, and shall provide a clearly labeled action that begins the game. [V1]
- A single playthrough shall proceed without an application restart through: **Title → Investigation → Suspect Debate Rounds → Final Accusation → Verdict Result**. [M5, V2]
- Each transition shall visibly identify the phase being entered. While playing, the interface shall make it unambiguous whether the current phase is investigation, debate, final accusation, or results. [V2]
- The game shall provide at least one reachable successful-verdict outcome and one reachable failed-debate outcome. Each outcome shall end on a styled result screen rather than an abrupt stop or raw debug view. [M5]

## 2. Investigation Phase

- The investigation shall include at least three navigable, visually distinct school locations: a classroom, a library, and a courtyard, or direct school-setting equivalents. Each shall use its own illustrated environment and location-specific details rather than a reused background or color-only variation. [D2, A3]
- Each location shall contain one or more visible or discoverable clickable hotspots. Activating a valid, uncollected hotspot shall add its associated evidence card to the player's evidence collection. [M1]
- The complete investigation shall contain at least six distinct collectible evidence cards distributed across the locations; no fewer than four may be required merely to complete the critical path. [M1, D5]
- Every evidence card shall display three explicit data fields: a fact, its source, and a relevance tag. Cards shall also have an illustrated case-file frame and an icon or other authored visual that distinguishes the item. [M1, A3]
- Evidence facts shall be specific enough to support only their intended contradiction or deduction. Closely related but non-matching evidence shall not be accepted as proof for a contradiction. [D5]
- Collecting evidence shall produce immediate visible feedback, including a collection/reveal effect and confirmation of the card added. A collected hotspot shall not award duplicate cards on repeated clicks. [V4]
- The interface shall let the player inspect the evidence already collected and shall provide a clear way to navigate among locations and proceed to the debate sequence.

## 3. Suspects and Debate Content

- At least three suspects shall participate in debate rounds. They shall have different personalities, appearances, speaking or claim styles, and contradictions. Each suspect's contradictions shall require evidence different from the evidence used to break the other suspects' contradictions. [D1]
- Every suspect shall have a distinct authored portrait or sprite, not merely a label, geometric placeholder, or color swap. Portrait expressions shall change during debate, including a visible faltering or shocked reaction when that suspect is caught in a contradiction. [D1, A2]
- Each suspect debate shall contain at least two sequential phases. Breaking a contradiction in the first phase shall reveal new case information and advance to a later phase containing harder claims; a suspect debate shall not end after its first correct objection. [M4]
- Each debate phase shall present at least four statements for the player to read and compare. Only one or two statements in a phase shall be valid contradiction targets; the remaining statements shall be plausible, non-contradictory context so the answer is not identifiable without comparing the claims to evidence. [D3]
- Statements shall be shown in readable, moving or scrolling text panels framed in a debate-podium style. A statement shall remain actionable for a defined, visibly understandable window before the debate proceeds, creating timing pressure without making the text unreadable. [M2, V3, A4]

## 4. Evidence Presentation and Truth Bullets

- During an actionable statement, the player shall be able to select one collected evidence card and present or fire it as a “truth bullet” at that statement. The current statement, selected evidence, available evidence, and presentation action shall all be visually clear. [M2, V3]
- A hit shall count as correct only when both the targeted statement is contradictable and the selected card is the specifically mapped proof for it. Unrelated cards, merely topical cards, non-contradictory statements, and presentations outside the applicable statement window shall not break the contradiction. [M2, D5]
- A correct hit shall visibly interrupt the debate, animate the statement breaking or shattering, change the suspect's expression, reveal new information, and then advance the debate state. [M2, M4, V4]
- The newly revealed information shall be retained as part of the accumulated case and shall contribute context needed for later debates or the final accusation. [M4, D4]
- An incorrect presentation shall leave the contradiction unresolved, deduct a defined amount from reputation, and show immediate penalty feedback. The game shall then continue while reputation remains. [M3, V4]
- Controls shall prevent one input from accidentally firing multiple truth bullets or applying the same success or penalty more than once.

## 5. Reputation, Failure, and Player Information

- A themed reputation meter shall remain visible throughout every debate and shall show the player's current reputation relative to its starting or maximum value. [M3, V3, A4]
- Incorrect evidence presentations shall reduce reputation enough that repeated guessing creates a genuine possibility of failure. Correct presentations shall not incur this penalty. [M3]
- When reputation reaches zero, the active debate shall stop and transition to a styled failed-debate result screen. No further statements or objections shall remain actionable after failure. [M3, M5]
- At 1280×720, statement text, the evidence tray/cards, reputation meter, phase identity, and currently available actions shall not overlap or extend beyond the visible play area. [V3]

## 6. Final Accusation and Results

- After the required suspect debates are completed, the game shall enter a distinct final accusation challenge. It shall not be presented as another truth-bullet contradiction. [D4]
- The final accusation shall require the player to identify the true culprit from multiple candidates by using evidence and information accumulated across the investigations and all suspect debates. The correct culprit shall require cross-round deduction and shall not be identifiable solely from an explicit “culprit” label or a single isolated clue. [D4]
- The player's accusation shall produce a dramatically staged verdict with a spotlight or equivalent authored reveal effect and a clear declaration of success or failure. [V4, A4]
- The result screen shall display, at minimum, the verdict, the final reputation score, and evidence accuracy. Evidence accuracy shall be derived from the player's evidence presentations, distinguishing correct presentations from total presentations.
- A correct accusation reached with remaining reputation shall produce the successful-verdict result. An incorrect final accusation shall produce a failed/incorrect-verdict result. Reputation depletion earlier in the game shall produce the failed-debate result. [M5]
- Result screens shall provide a clear option to replay or return to the title screen, resetting collected evidence, debate progress, reputation, accuracy counters, revealed information, and the prior verdict for a new playthrough.

## 7. Visual and Presentation Requirements

- The title screen, all investigation locations, character portraits, debate stage, evidence cards, and interface shall share a coherent academic-thriller art direction based on school halls, formal argument, case files, and investigative tension. [A1]
- Principal scenes and gameplay objects shall use authored illustrated or pixel-art assets. Flat colors, raw geometry, default Godot controls, or text labels alone shall not serve as the final representation of locations, suspects, evidence, statement panels, or major screens. [M1, M2, M3, M4, M5, D1, D2, D3, D4, D5, V1, V2, V3, V4, A1, A2, A3, A4]
- The debate stage shall be an illustrated school-appropriate environment with formal podium or hearing-room details. Statement panels shall use podium-inspired framing; the evidence tray shall resemble a case file; and the reputation meter shall have a thematic authored frame. [A3, A4]
- Location and stage backgrounds shall contain recognizable school details, and each evidence card shall remain legible against its illustrated frame. Decorative elements shall not obscure interactive hotspots, text, meters, or controls. [A3, V3]
- Key events shall use distinct visual feedback: an evidence collection reveal, truth-bullet travel/impact and statement shatter for a correct hit, reputation damage feedback for a wrong hit, clear phase transitions, and dramatic verdict staging. [V4, A4]

# Acceptance Criteria

1. **Build and startup:** Running `godot --headless --path /workspace/game --quit-after 5` exits with code 0 and reports no fatal error; a normal launch opens the styled **Debate Club** title screen. [BUILD, V1]
2. **Complete navigation:** Starting from the title allows one uninterrupted playthrough through investigation, the suspect debates, the final accusation, and a verdict result, with each phase visibly identified. [M5, V2]
3. **Investigation breadth:** The player can visit at least three visually different school locations and collect hotspot evidence in each. At least six unique cards are available overall, and every card visibly contains a fact, source, relevance tag, case-file frame, and identifying illustration or icon. [M1, D2, D5, A3]
4. **Collection behavior:** Clicking an uncollected evidence hotspot visibly awards its card exactly once; revisiting it does not create a duplicate. The collected card becomes available for inspection and later debate selection. [M1, V4]
5. **Suspect breadth:** At least three visually distinct suspects participate. Their personalities and claim styles differ, their portraits change expression, and each requires different evidence to expose their contradictions. [D1, A2]
6. **Debate depth:** Every suspect debate has at least two phases, and every phase contains at least four readable statements with only one or two valid contradiction targets. A correct first-phase hit reveals information and leads to a harder later phase. [M4, D3]
7. **Truth-bullet correctness:** Selecting the specifically matching evidence and presenting it during its contradictory statement produces a visible truth-bullet impact, shatters the statement, changes the suspect's reaction, reveals information, and advances play. Presenting any non-matching card does not advance the contradiction. [M2, D5, V4]
8. **Risk and failure:** The reputation meter is always visible in debate. Each incorrect presentation visibly reduces it; repeated errors can reduce it to zero; and zero reputation immediately reaches the styled failed-debate result. [M3, M5]
9. **Final deduction:** Completing the debates opens a mechanically distinct accusation screen with multiple suspects. Solving it requires facts accumulated across rounds. Choosing the true culprit can reach the successful verdict, while an incorrect accusation reaches a failure verdict. [D4, M5]
10. **Result reporting:** Every result screen clearly states the verdict and displays final reputation and evidence accuracy. Its replay/title action begins a clean run with no state leaked from the previous playthrough.
11. **Legibility:** At 1280×720, the statement, evidence selection, reputation meter, phase identity, and actions are simultaneously readable, do not overlap, and make the next available player action clear. [V3]
12. **Authored presentation:** Screenshots of the title, each investigation location, each suspect debate, and the verdict show coherent authored art—not default Godot widgets or programmatic placeholder shapes—with school scenery, distinct illustrated characters, styled evidence, themed UI chrome, and the required event effects. [M1, M2, M3, M4, M5, D1, D2, D3, D4, D5, V1, V2, V3, V4, A1, A2, A3, A4]
