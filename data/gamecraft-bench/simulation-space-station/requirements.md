# Overview

Space Station is a complete, playable 2D space-station management micro-game for Godot 4. The player commands a remote station across a run of at least 30 cycles, balancing limited power, crew skills and fatigue, system integrity, life support, resources, construction, research, and escalating random events. The game must be launchable as a Godot project at `/workspace/game/` and must present a polished vertical slice rather than a prototype or disconnected demonstration.

The primary play space is a readable cross-section of connected station modules. The starting layout contains the bridge, life support, power core, crew quarters, cargo bay, and docking port. Additional functional modules—including weapons and shields—become available through construction. Each module creates a distinct operational benefit, staffing demand, power demand, and potential point of failure.

## Game Purpose

The intended experience is sustained command pressure. The player must decide which crew members are best suited to each job, which systems deserve scarce power, when tired crew should rest, and how to respond to threats and opportunities. Decisions must create visible and mechanical tradeoffs: assigning a skilled engineer to weapons can improve defense while leaving repairs understaffed; powering shields can force another system offline; accepting a rescue can gain crew or morale while consuming supplies.

A run ends in victory when the player survives the configured target of no fewer than 30 cycles with the station intact. A run ends in defeat when life support fails completely or every crew member is incapacitated. Both outcomes lead to a summary rather than abruptly terminating the application.

# Functional Requirements

## 1. Application Flow and Game States

- **FR-1.1 — Startup:** Normal startup shall display a title screen before gameplay. It shall show the title “Space Station,” a station silhouette, an animated or layered starfield, and a clearly styled control that starts a run.
- **FR-1.2 — Continuous flow:** The application shall transition without an executable restart through title screen, station overview, crew and power management, event response dialogs, cycle results, and the final victory or defeat summary.
- **FR-1.3 — Paused decisions:** When a modal event choice or build/research decision requires input, cycle progression shall pause so that the event cannot resolve before the player responds.
- **FR-1.4 — New run:** The final summary shall provide a way to begin a fresh run and a way to return to the title screen. A fresh run shall reset cycle count, station state, resources, crew state, event history, research, and construction.

## 2. Station Overview and HUD

- **FR-2.1 — Cross-section:** The main view shall depict connected module interiors as a coherent station cross-section, not as a text-only list. Each module type shall have distinct authored sprite or illustrated art that communicates its function.
- **FR-2.2 — Module status:** Every module shall visibly expose its name, powered/unpowered state, integrity, staffing assignment, and whether it is functioning, impaired, or failed. Status regions shall remain readable and non-overlapping at the target window size.
- **FR-2.3 — Global status:** The overview shall continuously display the current cycle and victory target, available/used power, resources used for trade and construction, life-support state, and crew condition. Additional tracked values such as morale or supplies shall be labeled consistently wherever shown.
- **FR-2.4 — Crew roster:** Crew portraits shall line the lower HUD. Each portrait shall display the crew member’s identity, skill icons or ratings, fatigue bar, health/incapacitation state, and current assignment or resting state.
- **FR-2.5 — UI styling:** HUD panels, buttons, dialogs, tooltips, and menus shall use a consistent sci-fi console treatment, such as holographic frames, textured panels, custom icons, and themed typography. Raw default Godot controls shall not be the dominant presentation.

## 3. Modules, Staffing, and Performance

- **FR-3.1 — Starting modules:** A new run shall contain six connected modules: bridge, life support, power core, crew quarters, cargo bay, and docking port.
- **FR-3.2 — Distinct functions:** Module functions shall differ mechanically. At minimum: the bridge supports command/station efficiency; life support preserves crew health; the power core supplies the station’s power budget; crew quarters allow rest and fatigue recovery; the cargo bay stores or supports resources/trade; the docking port enables ship interactions; weapons counter hostile targets; and shields absorb or reduce incoming damage.
- **FR-3.3 — Staffing need:** Each operational module shall define its staffing requirement and relevant skill. A powered module without sufficient eligible staff shall be inactive or measurably impaired, and the UI shall identify understaffing.
- **FR-3.4 — Drag assignment:** The player shall assign or reassign a crew member by dragging the member’s portrait to a module. Valid drops shall update the assignment; invalid drops shall preserve the previous state and show rejection feedback. A crew member may have only one assignment at a time.
- **FR-3.5 — Skill effects:** Crew shall have differentiated skill ratings. The rating relevant to the assigned module shall measurably affect outcomes such as output, repair rate, defense effectiveness, event success probability, or failure risk. The interface shall preview or report the effect so skill is not cosmetic.
- **FR-3.6 — Assignment feedback:** Successful assignment shall show the crew member moving toward or appearing within the destination module and shall immediately update the portrait and module status. Reassignment shall visibly remove the member from the prior module.
- **FR-3.7 — Incapacitation:** Incapacitated crew cannot be assigned, contribute skills, or staff modules. Their portrait and station representation shall clearly show the unavailable state.

## 4. Power Distribution

- **FR-4.1 — Limited budget:** The power core shall provide a finite power budget, and the combined demand of all available modules shall be capable of exceeding it. This constraint shall prevent all systems from remaining active simultaneously under at least some normal gameplay conditions.
- **FR-4.2 — Allocation interface:** A persistent or directly accessible allocation panel shall list modules, their power costs, their current allocation, and total power used versus available. The player shall be able to power modules on/off or adjust their allocation within the budget.
- **FR-4.3 — Enforcement:** An allocation that exceeds available power shall not silently succeed. The interface shall reject it or require the player to depower another system before confirming.
- **FR-4.4 — Operational dependency:** A module without its required power shall cease or reduce its function even when staffed. Restoring sufficient power shall restore function subject to integrity and staffing.
- **FR-4.5 — Feedback:** Power changes shall immediately update module lighting and status indicators. Power fluctuations and transitions shall use visible animation or effects, and any forced shutdown shall issue an alert.

## 5. Crew Fatigue, Health, and Morale

- **FR-5.1 — Fatigue accumulation:** Assigned crew shall accumulate fatigue as cycles pass or work is performed. More demanding conditions may increase the rate, but the active rate shall be represented by the fatigue bar or a tooltip.
- **FR-5.2 — Rest:** Unassigned crew, or crew assigned to powered and functioning crew quarters, shall recover fatigue. Crew quarters shall provide a stronger or otherwise explicit rest benefit than continued work.
- **FR-5.3 — Fatigue consequences:** High fatigue shall reduce performance and increase the chance of a visible work mistake. A mistake shall have a gameplay consequence such as integrity damage, lost output, resource loss, or a system malfunction; it shall be reported to the player rather than applied silently.
- **FR-5.4 — Incapacitation:** Health shall be able to decrease due to life-support failure, attacks, accidents, or event outcomes. Reaching the incapacitation threshold shall remove that crew member from active duty.
- **FR-5.5 — Morale:** Crew morale shall be tracked and shall respond to relevant choices and outcomes. Morale shall affect at least one observable crew result, such as fatigue gain, recovery, or work performance.

## 6. Integrity, Life Support, and Failure

- **FR-6.1 — Integrity:** Modules shall have integrity that can be reduced by malfunctions, mistakes, attacks, and event outcomes. Damage shall visibly degrade the module through changed art, sparks, warning effects, and status indicators.
- **FR-6.2 — Repair:** Damaged modules shall be repairable through an explicit crew response, resource expenditure, or both. Repair effectiveness shall depend on an applicable crew skill and shall restore integrity by a visible amount.
- **FR-6.3 — Life-support operation:** Life support shall require adequate integrity, power, and staffing to maintain a safe station environment. Its current operational level and any unsafe state shall be continuously visible.
- **FR-6.4 — Health degradation:** While life support is impaired or offline, crew health shall degrade at a defined rate and the HUD shall show warnings and health changes. More severe or prolonged failure shall produce greater danger.
- **FR-6.5 — Defeat checks:** The game shall enter defeat when life support reaches its complete-failure condition or when all crew are incapacitated. The player shall receive a prominent reason for defeat.

## 7. Cycles and Escalation

- **FR-7.1 — Cycle loop:** Gameplay shall advance through discrete cycles. Each cycle shall provide a management interval for assignments, power, rest, repair, construction, or research, followed by event resolution and a cycle result/update.
- **FR-7.2 — Run length:** The configured victory target shall be at least 30 completed cycles and shall be shown to the player. Completing the target without meeting a defeat condition shall trigger victory.
- **FR-7.3 — Escalation:** Event severity shall increase by cycle band. Later cycles shall use measurably greater damage, costs, staffing/skill demands, hostile strength, compound problems, or shorter margins than early cycles. Late-cycle survival shall require effective use of staffing, power, repairs, and upgrades.
- **FR-7.4 — Fair signaling:** Threat severity, relevant system requirements, and likely or bounded choice costs shall be visible before confirmation when knowledge of them is part of the command decision.

## 8. Event System

- **FR-8.1 — Periodic events:** Random events shall occur periodically during the cycle loop. Event selection shall vary across a run and shall respect escalation so the same event can have stronger later variants where appropriate.
- **FR-8.2 — Event dialog:** Each event shall use a themed choice dialog containing a title, distinct event illustration, situation text, at least two meaningful responses where applicable, relevant requirements/costs, and an alert animation or visual entrance.
- **FR-8.3 — Consequences:** Choices shall cause visible state changes and a result message. Consequences may alter resources, morale, crew health/fatigue, module integrity, staffing demands, research, power pressure, crew roster, or threat state. Different choices within an event shall not resolve identically.
- **FR-8.4 — Event breadth:** The game shall implement at least eight mechanically distinct event types spanning all of the following categories:
  - a supply ship with a resource trade;
  - a distress signal with a rescue-or-ignore decision;
  - a system malfunction requiring repair, staffing, or resource sacrifice;
  - a pirate attack whose outcome depends on powered and staffed weapons and/or shields;
  - a meteor shower that threatens module integrity or tests shields;
  - a discovery or research opportunity;
  - a medical, morale, or crew emergency;
  - a docking, cargo, power, or environmental incident with its own requirement and consequence.
- **FR-8.5 — Mechanical distinction:** The eight event types shall differ in more than wording. Across the set, they shall use different prerequisites, choice costs, skill/system checks, risks, or state outcomes. Event categories shall use visually distinct authored illustrations rather than text labels or color swaps alone.
- **FR-8.6 — Combat readability:** During pirate attacks, the game shall clearly show whether weapons and shields are powered, staffed, and effective, animate the alert/attack, and report station damage or successful defense.

## 9. Resources, Construction, and Research

- **FR-9.1 — Resource economy:** Resources shall be gained and spent through events, trades, cycle outcomes, construction, repairs, and research. Every transaction shall update the HUD and identify the amount and resource affected.
- **FR-9.2 — Construction access:** Between event resolutions, the player shall be able to open a build interface showing each available addition’s distinct art, function, resource cost, power demand, staffing need, and valid connection location.
- **FR-9.3 — Buildable additions:** At least three additions beyond the six-module starting layout shall be constructible with accumulated resources. The set shall include weapons and shields plus at least one other functionally distinct module or module addition.
- **FR-9.4 — Station expansion:** Confirming an affordable valid build shall deduct its cost and add the new module to the station cross-section at a connected location. The addition shall then participate in power, staffing, integrity, damage, repair, and event rules. Unaffordable or invalid builds shall not alter state and shall explain why.
- **FR-9.5 — Distinct additions:** Buildable module types shall have different functions and staffing needs and shall use distinct authored sprites or illustrations; names or palette swaps alone are insufficient.
- **FR-9.6 — Research:** Between event cycles, the player shall be able to spend resources on persistent upgrades for the current run. Each upgrade shall state its cost and concrete effect before purchase and shall visibly affect a mechanic such as power output, module efficiency/integrity, repair, life support, crew recovery, or defense.

## 10. Feedback, Animation, and Art Direction

- **FR-10.1 — Authored assets:** Primary presentation elements—including the station silhouette, module interiors, crew portraits, skill/resource/equipment icons, event illustrations, and buildable additions—shall use authored sprite, pixel-art, or illustrated assets. Programmatic rectangles, flat fills, untextured geometry, and default widgets may support layout but shall not represent the primary game elements.
- **FR-10.2 — Cohesion:** Title screen, station view, characters, events, menus, and summaries shall share one consistent sci-fi visual language and palette. Art scale, outline/detail treatment, and UI framing shall remain consistent.
- **FR-10.3 — Ambient animation:** The active station view shall include multiple simultaneous forms of life, including starfield parallax, crew movement between modules, power/light fluctuation effects, event alert animation, and sparks or degradation effects on damaged modules.
- **FR-10.4 — Action feedback:** Crew drops, rejected actions, power changes, resource transactions, construction, research, repairs, damage, event outcomes, cycle advancement, victory, and defeat shall each produce immediate visual feedback. Critical warnings shall remain visible long enough to identify the affected system.

## 11. Cycle and End Summaries

- **FR-11.1 — Cycle result:** At the end of a cycle, the game shall present or log the event handled and the material changes caused during that cycle before the next cycle begins.
- **FR-11.2 — Final summary:** Victory and defeat shall both show a styled summary containing outcome and reason, cycles survived, number of events handled, final status of every crew member, number or list of modules built, and resources remaining.
- **FR-11.3 — Summary consistency:** Summary values shall reflect the completed run and use the same names and units as the in-game HUD.

# Acceptance Criteria

- **AC-BUILD:** Running `godot --headless --path /workspace/game --quit-after 5` exits with code 0 and reports no fatal error.
- **AC-M1:** From the overview, dragging crew portraits successfully assigns and reassigns crew to modules; invalid drops are rejected; module output or risk changes according to relevant skill; movement and authored portrait/module art make the result visible. Traces to FR-2.4 and FR-3.3–FR-3.7.
- **AC-M2:** The visible power panel shows demand exceeding supply in a reachable state, prevents or resolves over-allocation, and powering a module off disables or impairs its function while updating its indicators and effects. Traces to FR-4.1–FR-4.5.
- **AC-M3:** During repeated play, periodic illustrated dialogs present supply, distress, malfunction, and pirate events; selecting different choices produces visibly different state consequences. Traces to FR-8.1–FR-8.6.
- **AC-M4:** Working increases fatigue, rest reduces it, and high fatigue can cause a reported mistake with an actual system/resource consequence. Traces to FR-5.1–FR-5.3.
- **AC-M5:** Disabling or critically damaging life support causes visible crew-health loss, and complete life-support failure or incapacitation of all crew leads to a defeat summary. Traces to FR-6.3–FR-6.5 and FR-11.2.
- **AC-D1:** The playable station contains at least six distinct functional module types and includes bridge, life support, power core, crew quarters, cargo bay, weapons, and shields across starting and constructed layouts; module types differ in function, staffing, and authored art. Traces to FR-3.1–FR-3.3 and FR-9.3–FR-9.5.
- **AC-D2:** At least eight event types can occur, cover trade, combat, repairs, rescue, and discovery, and differ in requirements/consequences and authored illustrations rather than text alone. Traces to FR-8.4–FR-8.5.
- **AC-D3:** The player can accumulate resources and construct at least three distinct additions beyond the starting station; each appears as a connected module and becomes fully operational under normal station rules. Traces to FR-9.1–FR-9.5.
- **AC-D4:** A full run lasts at least 30 cycles, later-cycle threats are measurably harder than early threats, and surviving the target triggers victory. Traces to FR-7.1–FR-7.3.
- **AC-D5:** The final screen reports cycles survived, events handled, crew status, modules built, and resources remaining for both victory and defeat. Traces to FR-11.1–FR-11.3.
- **AC-V1:** Normal startup first shows a styled title screen containing the game name, station silhouette, starfield imagery/animation, and a start control. Traces to FR-1.1 and FR-10.1–FR-10.3.
- **AC-V2:** One executable session can move from title through overview, management, event response, cycle results, and final summary, then start a new run or return to title without broken transitions. Traces to FR-1.2–FR-1.4.
- **AC-V3:** At the target resolution, module status, power allocation, crew assignments, fatigue/health, cycle progress, and resource levels are simultaneously discoverable in readable, non-overlapping regions. Traces to FR-2.1–FR-2.5.
- **AC-V4:** Assignment animates crew movement, power changes update module indicators, events animate alerts, and damage visibly degrades affected modules. Traces to FR-3.6, FR-4.5, FR-6.1, and FR-10.3–FR-10.4.
- **AC-A1:** Title, station, modules, crew, events, menus, and summaries maintain a coherent authored sci-fi palette and visual treatment; mismatched placeholders and raw defaults do not dominate. Traces to FR-2.5 and FR-10.1–FR-10.2.
- **AC-A2:** Modules, crew portraits, event scenes, resources, equipment, and additions use distinct real sprite/pixel/illustrated artwork rather than unstyled rectangles, text-only variants, or simple color swaps. Traces to FR-2.1, FR-8.2, FR-8.5, FR-9.5, and FR-10.1.
- **AC-A3:** The station view visibly includes crew movement, power fluctuation, event alerts, damage sparks, and starfield parallax; animation is not limited to a single element. Traces to FR-10.3–FR-10.4.
- **AC-A4:** All major HUD panels, dialogs, controls, build/research screens, and summaries use consistent sci-fi themed widgets and frames instead of raw Godot defaults. Traces to FR-2.5 and FR-10.2.
