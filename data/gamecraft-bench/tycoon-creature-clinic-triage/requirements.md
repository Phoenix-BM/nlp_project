# Overview

Creature Clinic Triage is a compact, complete fantasy veterinary-clinic simulation built in Godot 4. The game presents one busy clinic shift in which creatures arrive with visible ailments, worsen while waiting, and must be inspected and routed to suitable treatment stations. The experience must be a polished, replayable vertical slice rather than a prototype or a sequence of static demonstrations.

The primary play loop is: observe the waiting queue, select and inspect a patient, interpret its symptoms and urgency, choose a treatment station, then respond to the resulting treatment outcome while other patients continue to wait. The shift escalates from simple cases to emergencies, compound conditions, crowded stations, and limited resources. Decisions determine patient survival, clinic reputation, and the end-of-shift result.

## Game Purpose

The game must make the player feel responsible for a small fantasy infirmary under operational pressure. Its central challenge is prioritization: the player cannot treat every patient immediately and must balance urgent stabilization against clearing easier cases and preserving station capacity or supplies. The intended emotional tone is warm and caring, while the mechanics visibly communicate the costs of delay and error.

The finished game must:

- teach the inspect-decide-route loop through straightforward early cases;
- require symptom-based diagnosis rather than random or automatic treatment;
- create consequential choices among at least three simultaneously waiting patients;
- introduce meaningful mechanical variety through multiple conditions, creature identities, and stations;
- escalate pressure during the shift; and
- end with a summary derived from the player's actual performance, including meaningfully different success and failure outcomes.

# Functional Requirements

## 1. Application Flow and Shift Lifecycle

- The game shall open on a themed clinic entrance/title screen bearing the game title and an obvious control that begins a shift. [Trace: A4]
- Starting a shift shall initialize the queue, shift timer or equivalent finite progression state, clinic reputation, patient outcome counters, station state, and supplies. It shall then transition smoothly to the clinic floor. [Trace: D3, D4, A4]
- The shift shall have a definite ending condition, such as expiration of a visible shift clock or completion of a finite scheduled arrival sequence. The player shall be able to reach this ending through normal play. [Trace: D3, D4]
- At shift end, active play and new arrivals shall stop and a results screen shall appear. [Trace: D4, A4]
- The results screen shall offer an obvious way to start another shift or return to the title screen, with navigation styled consistently with the rest of the game. [Trace: A4]

## 2. Clinic Floor and Queue

- The clinic floor shall be presented as an authored fantasy infirmary with a recognizable entrance or queue area, treatment stations, tools, furnishings, and ambient clinic props. It shall not read as a spreadsheet, debug screen, or generic control grid. [Trace: A1, A3]
- Patients shall arrive over time and join a visible waiting queue. Queue membership and order shall change as patients arrive, are assigned, recover, or are lost. [Trace: M1]
- Normal play shall produce moments with at least three patients waiting simultaneously, each available for player selection, so the player must choose whom to attend first. [Trace: M1]
- Every queued patient shall visibly expose its creature identity, symptom clues, current health or condition, and urgency tier. These data shall update as the patient's state changes. [Trace: M1, V1]
- Patient identity shall be communicated with authored illustrated or pixel-art creature assets, including distinct silhouettes, portraits, expressions, colors, or condition overlays. Plain text rows, identical rectangles, primitive shapes, and recolors alone shall not be the primary patient representation. [Trace: M1, A1, A2]
- Selecting a patient shall create an immediate and unmistakable highlight on that patient and populate or focus an inspection view. Only one patient may be the active routing target at a time. [Trace: V1, V2]
- When the selected patient leaves the queue, the selection shall clear or move only through an explicit, visible rule; a station assignment must never silently apply to a different patient. [Trace: V1, V2]

## 3. Patients, Symptoms, and Diagnosis

- The game shall implement at least four mechanically distinct patient conditions or patient archetypes. Each shall differ in symptom presentation, treatment need, and at least one decision-relevant property such as deterioration rate, initial urgency, treatment duration, required station sequence, or response to an incorrect station. [Trace: D1]
- Each condition shall have one or more visible symptom clues on the creature or patient card, such as frost, sparks, spores, wounds, fever effects, status icons, or altered expression. Clues shall consistently map to the appropriate treatment need so that the player can learn and reason from them. [Trace: M2, D1, A2]
- Early-shift cases shall have one clear condition and an obvious matching destination. Later cases shall introduce unfamiliar creature/condition combinations, more severe cases, or compound symptoms that alter the correct treatment choice or sequence. [Trace: D3]
- Inspecting a patient shall reveal or emphasize actionable diagnostic information, including its symptom clues and enough information to choose among stations. Inspection shall not automatically resolve the case. [Trace: M2]
- The diagnosis mechanic shall materially affect routing: choosing a station that matches the clues shall provide a beneficial treatment path, while a mismatch shall impose an observable penalty. Treatment must not be selected randomly or completed automatically without a player routing decision. [Trace: M2, M3]
- For compound cases, the interface shall make the multiple symptoms observable, and the required station choice or treatment order shall differ from a corresponding single-condition case. [Trace: D1, D3]

## 4. Treatment Stations and Routing

- The clinic shall contain at least four visually and mechanically distinct treatment stations or tools. Each station shall have its own named purpose and authored visual identity. [Trace: D2, A1, A3]
- Stations shall differ in one or more consequential rules: which conditions they treat, treatment duration, available capacity, cooldown, supply consumption, stabilization effect, or place in a multi-step treatment sequence. Cosmetic differences alone are insufficient. [Trace: D2]
- After selecting and inspecting a patient, the player shall be able to assign that patient to a chosen station through a clear direct interaction, such as clicking the station or using an associated routing control. [Trace: M3, V2]
- A successful assignment shall visibly move or animate the patient from the queue to the selected station, mark that station occupied, and show treatment progress. [Trace: M3, V1, V2]
- Each capacity-limited station shall reject or visibly queue an assignment when full; it shall never accept overlapping patients invisibly. Occupancy and remaining capacity shall be readable before the player commits a route. [Trace: M4, V1]
- If a required supply is exhausted or a station is cooling down, the station shall visibly indicate that it is unavailable and the attempted assignment shall not silently consume or lose the patient. [Trace: M4, D2, V1]
- Correct routing shall improve health or condition and, when treatment completes, produce a healed outcome and a reputation benefit. Wrong routing shall waste treatment time and visibly worsen health/status, consume a relevant resource, reduce reputation, or otherwise make the case harder. [Trace: M3, M4]
- A wrong route shall return the surviving patient to a decision state or require corrective treatment; it shall not behave identically to correct treatment. [Trace: M2, M3]

## 5. Time Pressure, Deterioration, and Resources

- Time shall continue to advance while the player is choosing among patients and while stations are treating them. Patients waiting in the queue shall deteriorate over time. [Trace: M4]
- Deterioration shall reduce a visible health/condition measure and may raise urgency. When health reaches its failure threshold before successful treatment, the patient shall be counted as lost or failed and removed with clear visual feedback. [Trace: M4, D4, V3, V4]
- Urgency shall have clearly distinct stable, concerning, and critical presentations. Critical patients shall be recognizable at a glance through prominent color, pulsing, warning icons, animation, or expression changes; urgency shall not rely only on small text or numbers. [Trace: V4]
- The current urgency, health, queue state, station occupancy, treatment progress, selected patient/action, shift progress, reputation, and relevant supply state shall be simultaneously legible at 1280x720 without overlap. [Trace: V1]
- At least one station shall have limited capacity, cooldown, or consumable supplies, and depletion or occupancy shall force the player to select another action or wait. These constraints shall affect actual routing decisions rather than serving as flavor text. [Trace: M4, D2]
- Delay, wrong routing, and capacity mismanagement shall each be capable of producing a visible gameplay cost, such as worsened health, increased urgency, a lost patient, reduced reputation, or unavailable treatment capacity. [Trace: M3, M4]
- The game shall avoid unwinnable ambiguity: symptom-to-treatment relationships and station availability shall be readable before assignment, even though limited time and resources may prevent a perfect outcome. [Trace: M2, V1]

## 6. Escalation and Progression

- The active shift shall progress through discernible early, middle, and late phases without requiring the player to load separate showcase scenes. [Trace: D3]
- The early phase shall use slower arrivals and straightforward single-condition cases to teach the core loop through play. [Trace: D3]
- The middle phase shall increase simultaneous queue pressure and introduce additional condition/creature types, occupied stations, combined symptoms, or tightening supplies. [Trace: D3]
- The late phase shall produce peak pressure through emergencies, faster or denser arrivals, critical or compound cases, and meaningful scarcity or capacity contention. The escalation shall alter the player's prioritization decisions, not merely change labels or scenery. [Trace: D3]
- Progression parameters shall remain tuned so that the queue can reach at least three simultaneous choices and delays have consequences, while a skilled player can still complete treatments and influence the final outcome. [Trace: M1, M4, D3]
- If harder shifts or upgrades are included, their unlock state shall be based on shift results and clearly shown on the results screen. Locked content shall not be presented as unlocked. [Trace: D4]

## 7. Outcomes, Reputation, and Results

- The game shall track at minimum the number of creatures healed, the number lost or failed, the number still waiting or unresolved when the shift ends, and reputation earned or final reputation. [Trace: D4]
- These metrics shall be updated from actual patient state transitions during the played shift; they shall never be fixed summary text. [Trace: D4]
- Correct treatment shall improve the outcome metrics and reputation. Wrong treatment, preventable loss, and unresolved cases shall produce worse results than successful care. [Trace: M3, D4]
- The results screen shall display the tracked metrics and a performance verdict. It shall support at least one success verdict and one failure verdict, selected by an explicit performance rule based on those metrics. [Trace: D4]
- Success and failure shall differ meaningfully through verdict, reputation/result presentation, and any shown unlock or upgrade outcome. Both must be reachable through normal player performance. [Trace: D4]

## 8. Feedback, Readability, and Presentation

- All player inputs shall have immediate visual acknowledgement. Selection shall highlight the patient; a valid assignment shall show movement and occupancy; an invalid assignment shall visibly explain the unavailable or incompatible state without relying solely on a scrolling log. [Trace: V2]
- Treatment in progress shall have a clearly visible progress indicator at the station and a patient animation or state that communicates active care. [Trace: V1, V2]
- Beneficial and harmful outcomes shall be distinguishable without reading prose: healing shall use health increases, relieved expressions, positive particles/icons, or recovery animation; deterioration and mismatches shall use health loss, distressed expressions, warning effects/icons, or adverse animation. [Trace: V3]
- Audio may reinforce selection, routing, warnings, healing, and failure, but no rule or outcome shall be conveyed by audio alone.
- The title screen, clinic floor, HUD, patient art, stations, transitions, and results screen shall use a coherent fantasy-clinic palette, typography, icon language, borders, spacing, and visual hierarchy. [Trace: A1, A4]
- Primary creatures, stations, clinic background/props, and major menu frames shall use authored raster, vector, or pixel-art assets. Default Godot widgets, untextured geometry, ColorRect panels, or other solid programmatic primitives shall not dominate the presentation. [Trace: M1, A1, A2, A3, A4]
- The gameplay view shall remain readable at 1280x720: text shall not clip, controls shall not overlap, icons shall have sufficient visual separation, and every interactive station and queued patient shall have a clear hit target. [Trace: V1]
- Scene changes and major state changes shall use brief, smooth transitions that do not prevent the player from understanding when the shift starts, ends, or returns to a menu. [Trace: A4]

## 9. Robustness and Boundary Behavior

- Inputs that are not valid in the current state—including routing with no patient selected, choosing an occupied/unavailable station, or selecting controls after shift end—shall be ignored safely or produce immediate explanatory feedback. They shall not corrupt counters or patient state.
- A patient shall exist in exactly one gameplay location/state at a time: waiting, assigned/in treatment, awaiting corrective action, healed, failed/lost, or unresolved at shift end.
- Treatment completion and patient failure shall each be processed once; repeated input or simultaneous timer events shall not duplicate reputation or results counts.
- When the shift ends, each unfinished patient shall be counted once as unresolved or failed according to a consistent displayed rule.
- Restarting a shift shall reset all shift-specific patients, station occupancy, timers, cooldowns, supplies, counters, selection, reputation state, and phase progression.
- The Godot 4 project shall launch from `/workspace/game/` with `godot --headless --path /workspace/game --quit-after 5`, exit successfully, and produce no fatal errors. [Trace: BUILD]

# Acceptance Criteria

1. **Build and navigation:** Launching the project with the prescribed headless command exits with code 0 and no fatal error. In an interactive run, a themed title/entrance screen starts a playable shift, the shift reaches a themed results screen, and the player can replay or return to the title screen. [Trace: BUILD, A4]
2. **Real queue choice:** During ordinary play, at least three authored creature patients are simultaneously present and selectable in the changing queue. Each visibly communicates identity, symptoms, health/condition, and urgency. [Trace: M1, A2, V1]
3. **Consequential inspection:** Selecting a patient immediately highlights it and exposes actionable symptom clues. Those clues consistently identify an appropriate station or treatment sequence; inspection alone does not cure the patient. [Trace: M2, V2]
4. **Consequential routing:** A selected patient can be visibly routed to a station. One demonstrated correct route improves and heals the patient, while one demonstrated mismatch wastes time or worsens health/status/reputation and requires a different subsequent response. [Trace: M3, V2, V3]
5. **Actual pressure:** Leaving a patient waiting causes visible deterioration and can lead to loss. At least one station constraint—occupancy, cooldown, capacity, or supplies—prevents an otherwise desired immediate assignment and forces a triage decision. [Trace: M4, V4]
6. **Patient depth:** At least four patient conditions or archetypes have distinct visible clues, priorities, treatment needs, and decision-relevant behavior; changing only a name, portrait color, or label does not satisfy this criterion. [Trace: D1]
7. **Station depth:** At least four visibly distinct stations/tools are usable, and their supported conditions, timing, supplies, capacity, stabilization effect, or sequencing rules cause different routing decisions. [Trace: D2]
8. **Escalating shift:** A single played shift demonstrably progresses from simple cases to greater queue pressure and then to emergencies, compound cases, faster arrivals, scarcity, or capacity conflict. The later phase requires different prioritization than the early phase. [Trace: D3]
9. **Performance-derived ending:** The results screen accurately reports healed, lost/failed, unresolved/waiting, and reputation metrics from that run. Strong and poor runs yield visibly different success/failure verdicts and, if present, different unlock or upgrade results. [Trace: D4]
10. **Gameplay readability:** At 1280x720, queue details, selection, urgency, health, station occupancy, treatment progress, shift state, reputation, and relevant supplies are legible at the same time without clipping or overlap. [Trace: V1]
11. **Immediate feedback:** Clicking a patient visibly selects it; routing visibly transfers it to a station; occupied or unavailable stations visibly reject invalid routing; and treatment progress is visible. No required cause-and-effect is communicated only through log text. [Trace: V2]
12. **Outcome feedback:** A viewer can distinguish healing, wrong treatment, deterioration, and patient loss from animation, expressions, bars, particles, or icons without reading descriptive logs. [Trace: V3]
13. **Scannable urgency:** Stable, concerning, and critical patients have visually distinct treatments, and a critical patient can be identified at a glance without relying on small text or numeric values. [Trace: V4]
14. **Cohesive authored art:** Creatures, stations, clinic environment, HUD, title, transitions, and results share a deliberate fantasy-infirmary art direction. Authored illustrated or pixel-art assets carry the presentation; primitive shapes and default engine UI do not dominate it. [Trace: A1, A2, A3, A4]
15. **State integrity:** Invalid or repeated inputs do not duplicate patients or result counts; no patient occupies two states at once; shift-end accounting counts every unfinished patient exactly once; and replay resets all shift-specific state.
