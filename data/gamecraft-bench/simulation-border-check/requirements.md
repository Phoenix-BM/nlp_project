# Overview

**Border Check** shall be a complete, playable 2D document-inspection micro-game built in Godot 4 and runnable as a single continuous application. The player serves as a border checkpoint inspector in a fictional authoritarian state. During timed workdays, the player examines travelers and their documents, consults the current rulebook, and chooses whether to approve or deny entry. Correct and rapid processing earns money; incorrect decisions produce citations and fines. Between workdays, the player pays for the family's survival and makes moral choices whose accumulated consequences determine the story and ending.

The game shall provide at least 10 playable days. Rules and inspection workload shall escalate across the campaign, progressing from simple identity checks to simultaneous cross-checking of multiple document types, permit data, vaccination data, and physical discrepancies. The complete loop—from title screen through daily play, reports, story events, and a final ending—shall be accessible without restarting the executable.

## Game Purpose

The game shall create tension among three competing priorities:

- **Accuracy:** apply the day's published rules correctly and detect invalid or inconsistent information.
- **Speed:** process as many travelers as possible before the workday timer expires because compensation is based on throughput.
- **Conscience and survival:** decide whether to obey the state or help sympathetic people while preserving enough money to support the player's family.

The intended player outcome is to complete the campaign and reach one of several endings determined by inspection performance, finances, family survival, and accumulated narrative choices.

# Functional Requirements

## 1. Application Flow and Game States

- On normal startup, the game shall display a styled title screen showing the name **Border Check**, bleak checkpoint-booth imagery, and a control that begins a new campaign.
- Starting a campaign shall enter the Day 1 briefing rather than placing the player directly at the desk. Every day-start briefing shall identify the day and clearly summarize all rules active that day, including newly introduced or changed rules.
- The application shall support this continuous state flow: title screen → day-start briefing → timed inspection workspace → end-of-day report and expense allocation → story event when scheduled → next day briefing. After the final day or an earlier terminal failure, it shall show the applicable ending.
- All transitions shall occur within the running application and shall preserve campaign state, including current day, funds, family status, citations, and narrative-choice flags.
- The campaign shall contain at least 10 distinct playable days. Completing one day shall unlock the next until an ending condition is reached.

## 2. Inspection Workspace

- The gameplay screen shall depict a checkpoint desk divided into readable, non-overlapping regions for the traveler portrait, document inspection area, rulebook, APPROVE and DENY stamps, remaining-time display, and queue/throughput indicator.
- Travelers shall approach one at a time and visibly present their documents by having the documents slide onto the desk.
- The player shall be able to drag each presented document within the inspection area so that multiple documents can be arranged and compared. Documents shall remain legible while being manipulated and shall not become permanently inaccessible outside the usable desk area.
- The player shall be able to open and close the rulebook during inspection. It shall show the complete rule set for the current day and support page navigation when the rules occupy multiple pages.
- The inspection view shall allow the player to compare the traveler's visible face and stated details with document photos and fields.
- The player shall be able to mark or highlight a suspected discrepant field or document. Highlighting is inspection assistance and shall not itself resolve the traveler.
- At later campaign stages, a traveler may present as many as five documents simultaneously. The desk interactions and layout shall continue to support comparison at that load.

## 3. Documents and Verification Data

- The game shall include at least these four functionally distinct document types, each with its own illustrated design and relevant field layout:
  - **Passport:** photograph, full name, nationality, passport number, date of birth, sex, expiration date, and other identity data needed by active rules.
  - **Work permit:** holder name, work purpose or occupation, permit number, expiration date, and a passport/reference number for cross-checking.
  - **Vaccination card:** holder name, required vaccination or vaccine status, administration/validity information, and a passport/reference number for cross-checking.
  - **Entry ticket:** holder name or identifying reference, entry date, permitted destination/purpose, and ticket/authorization number.
- Document types shall differ in more than title or color: their artwork, field arrangement, and verification purpose shall be visibly distinct.
- Generated traveler cases shall include both valid cases and cases with deliberate discrepancies. Possible checks shall include name matching, nationality restrictions, face/photo matching, expiration dates, permit validity, permit/reference-number matching, required vaccination status, entry authorization, declared purpose, contraband status, and weight discrepancies.
- Every traveler shall have a determinate correct outcome under the rules active for that day. The information necessary to derive that outcome shall be visible in the traveler presentation, presented documents, rulebook, or an explicit inspection result.
- Invalid cases shall contain at least one observable rule violation. Valid cases shall satisfy every active rule; the game shall not penalize a player based on hidden information.

## 4. Rule Progression and Daily Content

- The active rules shall change across the campaign, with at least 10 day-specific rule sets of increasing complexity. Each day shall retain, remove, or add rules explicitly rather than relying on the player to infer changes.
- Early play shall teach basic identity comparison, such as matching names. Later days shall introduce photo matching, expiration checks, work permits, vaccination records, entry tickets, permit/reference-number cross-checks, weight discrepancies, contraband inspection, and rule exceptions.
- New document types and checks shall be introduced through the day briefing and rulebook before they are required for a decision.
- The later campaign shall require the player to cross-reference several rules and up to five simultaneously presented documents.
- Travelers shall vary in illustrated appearance, name, nationality, document set, validity state, and personal story. Variants shall not consist solely of text-label or palette swaps.
- At least three named story-event characters shall recur on different days. Their later dialogue, circumstances, or outcomes shall visibly acknowledge the player's earlier treatment or choices.

## 5. Approval, Denial, and Case Resolution

- The player shall resolve each traveler by using either the APPROVE stamp or the DENY stamp on the designated document or decision area.
- A stamp action shall produce a visible press animation and ink impression identifying the decision. Once accepted, the decision shall be final for that traveler and repeated stamping shall not create duplicate rewards or penalties.
- The game shall compare the player's decision with the correct outcome implied by the day's rules.
- A correct decision shall increase the processed count and contribute the configured per-person pay to gross earnings.
- An incorrect decision shall increase the processed count and citation count, display an emphasized citation warning explaining the violated rule or mistaken denial, and apply a monetary fine that reduces end-of-day net pay.
- After resolution, the traveler shall visibly react to approval or denial and then leave before the next traveler approaches.
- The next traveler shall not become actionable until the prior case is resolved and its departure feedback has begun or completed sufficiently to avoid input ambiguity.

## 6. Time, Queue, and Earnings

- Every workday shall have a visible countdown timer and a finite queue or clearly displayed remaining/processed traveler count.
- The timer shall run during active inspection and shall not run while the game is on title, briefing, end-of-day, story-event, or ending screens.
- When time reaches zero, the current workday shall end; unresolved and unprocessed travelers shall not earn pay.
- Gross daily earnings shall be based on the number of travelers processed, so processing more people within the time limit can increase earnings.
- Citation fines shall be deducted from gross earnings when calculating net daily pay. The end-of-day report shall show this calculation rather than silently changing the player's balance.
- The time limit, queue size, case complexity, or a combination of these shall maintain speed-versus-accuracy pressure as the campaign advances.

## 7. End-of-Day Finances and Family

- At the end of every completed workday, the game shall display a styled report containing the day number, people processed, correct and incorrect decisions, citations received, gross earnings, citation fines, net earnings, available funds, expense results, family status, and a short narrative summary.
- The family expense system shall include rent, heat, food, and medicine. Each expense shall display its cost, whether it is currently required, and whether it has been paid.
- The player shall allocate limited available funds among required expenses. Payment shall deduct the displayed amount and shall be disabled when insufficient funds remain.
- Unpaid expenses shall have visible gameplay consequences reflected in family status and later reports or events. Examples of explicit state consequences include hunger from unpaid food, illness or worsening illness without medicine or heat, and housing loss from unpaid rent.
- Family members shall have persistent status across days. Paying necessary expenses shall maintain or improve applicable status; failing to meet needs shall worsen it according to disclosed game rules.
- If family-survival conditions fall below the defined terminal threshold, the campaign shall end with the family-loss ending.

## 8. Moral Choices and Narrative Consequences

- Between selected days, the game shall present interactive moral dilemmas, including at minimum choices concerning a bribe, helping a refugee or rebel, and reporting or concealing corruption.
- Each dilemma shall offer at least two mutually exclusive choices and shall record the selected choice in persistent campaign state.
- Choices shall affect later play or narrative through visible consequences such as changed funds, citations or suspicion, modified traveler encounters, altered dialogue, family effects, unlocked events, or ending eligibility.
- When a recurring character returns, the game shall expose the relevant consequence through dialogue, visual state, or changed case conditions rather than only through an invisible score.
- Narrative events shall not erase mechanical results from the preceding day unless the event explicitly states and displays the change.

## 9. Endings

- The game shall implement at least four distinct endings: **compliance**, **resistance**, **escape**, and **family loss**.
- Ending selection shall be derived from persistent, accumulated state rather than from a single disconnected final prompt:
  - The compliance ending shall require a campaign history dominated by state obedience and insufficient resistance/escape commitment.
  - The resistance ending shall require accumulated actions that aid refugees, rebels, or resistance activity.
  - The escape ending shall require the player to preserve the family and satisfy the campaign's disclosed escape preparation conditions.
  - The family-loss ending shall occur when financial and family-care failures reach the defined terminal threshold.
- If multiple ending conditions are eligible, the game shall apply a fixed documented priority so that the same campaign state always produces the same ending.
- Each ending shall have its own illustrated presentation and narrative text that references relevant player choices, financial/family outcome, or alliances. The player shall be able to return to the title screen afterward.

## 10. Visual, UI, Animation, and Feedback Requirements

- The visual direction shall be coherent across the title, checkpoint, travelers, documents, rulebook, briefings, reports, story events, and endings: a bleak bureaucratic palette, authoritarian checkpoint motifs, and consistent illustrated or pixel-art rendering.
- Core visible elements—including checkpoint scenery, desk, documents, traveler portraits, rulebook pages, stamp tools, reports, and story screens—shall use authored visual assets. Primary gameplay presentation shall not rely on plain solid rectangles, untextured geometry, raw default Godot widgets, or text labels as substitutes for artwork.
- Documents and portraits shall remain readable against the desk. UI text shall have sufficient contrast, and no required field, control, timer, or status indicator shall overlap another required element at the target game resolution.
- Buttons, panels, counters, and dialogs shall use a consistent custom theme with bureaucratic framing and period-appropriate/typewriter-style typography; interactive and disabled states shall be visually distinguishable.
- Animation shall include document arrival, weighted stamp press, traveler approach and departure, rulebook page turns, and emphasized citation arrival. Animations shall not prevent completion of required input for longer than their visible transition.
- Player actions shall produce immediate visible feedback: dragged documents follow the pointer, selected discrepancies appear highlighted, stamps leave ink, citations flash or arrive prominently, expense payments update funds and status, and travelers react to decisions.
- All authored screens and content variants shall maintain the same art style; distinct documents, travelers, days, reports, events, and endings shall use meaningful illustrated differences rather than only color changes or text substitutions.

## 11. Reliability and Boundary Conditions

- The Godot 4 project shall launch successfully from `/workspace/game/` using `godot --headless --path /workspace/game --quit-after 5`, exit with code 0, and emit no fatal errors.
- The game shall prevent decisions when no active traveler is present, prevent payments that exceed available funds, and prevent progression from a report until required expense choices have been resolved or explicitly left unpaid.
- The game shall keep documents within a recoverable inspection area and shall provide usable controls even when the maximum document count is present.
- State transitions shall not duplicate travelers, daily rewards, citations, expense deductions, story choices, or day advancement.
- When the timer expires during a drag or other inspection interaction, the game shall cancel or safely conclude that interaction and proceed to the end-of-day report without resolving or paying for the unfinished case.

# Acceptance Criteria

1. **[BUILD] Launch:** Running `godot --headless --path /workspace/game --quit-after 5` exits successfully with no fatal error.
2. **[V1, A1, A4] Startup presentation:** Normal startup displays a styled **Border Check** title screen with authored bleak checkpoint imagery, consistent custom typography/panels, and a working new-game control.
3. **[V2] Complete loop:** A player can move from title to briefing, gameplay, end-of-day report, expense allocation, a scheduled story event, and the following day's briefing without restarting; persistent values survive every transition.
4. **[M1, V3] Document inspection:** During an active case, documents visibly slide onto an illustrated desk, can be dragged and rearranged, remain recoverable, and can be compared with the traveler and the open current-day rulebook.
5. **[M2, V4] Decisions and errors:** APPROVE and DENY both resolve cases. Correct decisions add throughput/pay; an intentionally incorrect decision produces a visible ink stamp, traveler reaction, explanatory citation warning, and a fine shown in the daily calculation.
6. **[M3] Time and throughput:** Each day displays a working countdown. Processing additional travelers increases gross pay, and expiration of the timer ends the day without rewarding unresolved or queued travelers.
7. **[M4] Consequential expenses:** The report offers rent, heat, food, and medicine allocations, deducts paid costs, prevents overspending, carries family status forward, and visibly worsens family state when a required expense is left unpaid.
8. **[M5] Consequential dilemmas:** The campaign includes bribe, refugee/rebel-help, and corruption-reporting dilemmas with selectable alternatives; at least one later screen or encounter visibly changes in response to each recorded category of choice.
9. **[D1] Ten escalating days:** At least 10 playable days have explicit day-specific rule sets. Inspection expands from basic name comparison to include photos, expirations, permits, vaccinations, entry authorization, number cross-checking, weight/contraband checks, and exceptions, with late cases supporting up to five documents.
10. **[D2, A2] Distinct documents:** Passport, work permit, vaccination card, and entry ticket each use distinct authored artwork, field layouts, and verification data; a case can require cross-referencing fields between them.
11. **[D3] Traveler and story variety:** Travelers visibly differ in illustrated appearance, nationality, identity, documents, and stories; at least three named characters recur on later days and acknowledge prior encounters or decisions.
12. **[D4] Branching endings:** Playable campaign states can produce compliance, resistance, escape, and family-loss endings. Each is selected from accumulated state and has distinct illustrated presentation and consequence-aware narrative text.
13. **[D5] Complete daily report:** Every completed day reports processed people, correctness, citations, gross earnings, fines, net earnings, paid/unpaid expenses, current funds, family status, and narrative context before advancing.
14. **[V3, A4] Readable workspace:** At the target resolution, the traveler, documents, rulebook, stamp controls, timer, and queue indicator occupy clear non-overlapping regions and use styled controls with legible states.
15. **[V4, A3] Feedback and motion:** Demonstrable feedback includes document slide-in, dragging, discrepancy highlight, rulebook page turn, stamp press and ink, emphasized citation, traveler approach/reaction/departure, and immediate financial/status updates.
16. **[A1, A2] Authored cohesion:** Title, desk, documents, travelers, reports, events, and endings share one bleak bureaucratic illustrated or pixel-art style. Core content is not represented primarily by programmatic shapes, solid fills, default controls, or text-only variants.
17. **Boundary behavior:** No input can award or deduct money twice for one case or expense; documents cannot be lost outside the desk; insufficient funds cannot pay an expense; and timer expiration during inspection leads safely to one end-of-day report.
