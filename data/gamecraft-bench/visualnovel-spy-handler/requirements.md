# Overview

**Spy Handler** is a complete, playable spy-operations management visual novel for Godot 4. The player acts as a command-desk handler coordinating several field agents and operations at once. Play combines real-time message triage, branching response choices, finite-resource management, and judgment of unreliable intelligence. Decisions must alter operation progress, agent trust, resource availability, and eventual mission and agent outcomes.

The game must present a polished cold-war espionage atmosphere rather than prototype or default-engine UI. Its visual language must consistently use authored illustrated or pixel-art assets: a dim command center, encrypted transmissions, geographic operations map, red location pins, physical dossier files, distinct agent portraits, classified-document controls, and static/interference effects. All required play and information must remain legible and non-overlapping at 1280×720.

## Game Purpose

The player must experience the pressure of managing more threats than can be addressed at once. They receive overlapping reports, requests, warnings, and possible disinformation; compare those messages with dossiers, trust ratings, operation context, and other reports; and issue time-sensitive instructions from two to four available responses. The intended challenge is deciding whom to trust and which operation or agent to risk when time and resources prevent every desirable action.

A complete session must progress from a styled title screen, through an operations briefing, into live message handling, and then to a detailed results screen. Both success and failure must be reachable, and different choices must produce different operation results and agent fates.

# Functional Requirements

## 1. Application and Session Flow

- **FR-1.1 [M5, V1]** Normal startup shall display a styled title screen before gameplay. It shall identify the game as **Spy Handler**, provide a clear control for starting a session, and visibly establish the cold-war setting through encrypted text, map-pin, and dossier imagery.
- **FR-1.2 [M5]** Starting a session shall open an operations briefing that introduces the active agents, the concurrent operations, their objectives and stakes, and the initial finite resource allocation before live time begins.
- **FR-1.3 [M5]** The briefing shall provide an explicit control to enter the operations room and begin message timing.
- **FR-1.4 [M5]** The live phase shall continue until all operations have resolved or a defined campaign-ending condition is reached. Operations may resolve independently while the remaining operations continue.
- **FR-1.5 [M5]** When the live phase ends, the game shall transition to a styled results screen. The player shall be able to start another playthrough or return to the title screen without restarting the application.
- **FR-1.6 [M5, D4, D5]** A playthrough shall permit successful and failed operations. Outcomes and agent fates shall be computed from player choices, elapsed deadlines, resource usage, and intelligence reliability rather than being identical or predetermined across all playthroughs.

## 2. Operations-Room Interface

- **FR-2.1 [V2]** The operations room shall present four visually distinct, non-overlapping, navigable information areas: a message terminal, an illustrated geographic agent map, physical dossier files, and a finite resource or budget indicator.
- **FR-2.2 [V2, V3]** The terminal shall expose the queued messages, selected message content, sender, associated operation, urgency or remaining response time, and the currently available response choices.
- **FR-2.3 [V2, M3]** The dossier area shall allow the player to inspect each agent's portrait, specialty, personality information, current status, and current trust rating while handling messages.
- **FR-2.4 [V2, D2]** The map or operation-status area shall show the location and current state of every active operation and agent using an illustrated map and visible pin markers. Selecting relevant operations, pins, queued transmissions, or dossiers shall expose their associated information without hiding required response controls.
- **FR-2.5 [V3]** Messages, response options, trust ratings, operation states, timers, and resource levels shall be readable at 1280×720 with no clipped or overlapping essential content.
- **FR-2.6 [V3]** Urgent transmissions shall be visually distinguishable from routine transmissions through persistent authored styling and a visible countdown or equivalent deadline indicator; urgency shall not rely on message wording alone.

## 3. Time, Incoming Messages, and Triage

- **FR-3.1 [M1]** During live play, simulation time shall advance automatically and field-agent messages shall arrive without requiring the player to trigger each one.
- **FR-3.2 [M1]** The operations room shall provide at least normal and accelerated time speeds. The current speed shall be visible, and acceleration shall affect message arrivals and operation deadlines consistently.
- **FR-3.3 [M2, D2]** At least three operations shall be active concurrently: one surveillance operation, one extraction operation, and one sabotage operation. They shall have different objectives, stakes, locations, timelines, authored visual identifiers, and possible outcomes.
- **FR-3.4 [M2]** Messages from other operations shall continue to arrive and enter a visible queue while the player is reading or answering a selected message. A new arrival shall not silently replace the selected transmission.
- **FR-3.5 [M2]** Some messages shall be urgent and have finite response windows; other messages shall tolerate a longer wait. The queue shall communicate enough priority and timing information for the player to triage them.
- **FR-3.6 [M2, M4]** If an urgent response window expires, the game shall automatically apply a defined missed-window consequence, such as losing an opportunity, increasing danger, or failing an operation. Expiration shall never be equivalent to a consequence-free response.
- **FR-3.7 [M1]** Each actionable message shall describe a concrete field situation and offer between two and four selectable responses while its window remains open.
- **FR-3.8 [M1, D4]** Selecting a response shall record the choice, remove or resolve that prompt, and change at least one relevant state: operation progress or risk, agent status, trust, resources, later message availability, or final outcome.

## 4. Agents, Intelligence, and Trust

- **FR-4.1 [D1]** The game shall contain at least three named field agents. Each shall have a different specialty, initial trust level, personality, illustrated or pixel-art portrait, and recognizable written communication style.
- **FR-4.2 [M3, D3]** Message content shall include all four categories during a complete session: field reports, requests for action or resources, danger warnings, and disinformation.
- **FR-4.3 [M3]** At least one agent or message source shall be capable of being compromised. Compromised intelligence shall contain a materially false or misleading claim that can cause a worse decision if accepted.
- **FR-4.4 [M3, D3]** The game shall provide cross-referenceable evidence through other agent reports, operation facts, map information, dossiers, or later verification. The evidence shall enable attentive players to identify at least some unreliable intelligence before or when it is resolved; disinformation shall not be distinguishable solely by an explicit “false” label before the decision.
- **FR-4.5 [M3]** Every agent shall have a visible trust rating. When an agent's claim is verified as accurate or false, the associated rating shall change in the corresponding direction and the updated value shall persist for the rest of the session.
- **FR-4.6 [M3, D4]** Trust shall inform decisions but shall not automatically choose an answer. Acting on, verifying, or rejecting suspect information shall lead to different risks or downstream events.

## 5. Decisions, Resources, and Consequences

- **FR-5.1 [M4]** The player shall begin with a visible, finite resource pool or budget. Resource-consuming choices shall show their costs before selection and subtract those costs immediately when selected.
- **FR-5.2 [M4]** Sending backup shall consume finite resources. If the player lacks the required amount, that option shall be visibly unavailable and shall not create resources or permit a negative balance.
- **FR-5.3 [M4]** Ordering extraction shall remove the extracted agent from field availability and prevent that agent from continuing ordinary field actions, even if extraction improves their chance of survival.
- **FR-5.4 [M4]** Waiting, deferring, or not responding shall advance exposure to deadlines and may close the actionable window. It shall not serve as an unlimited way to avoid consequences.
- **FR-5.5 [D4]** Choices shall include meaningfully different strategic approaches, including aggressive and cautious responses. For at least one shared situation, those responses shall lead to different operation or agent outcomes rather than cosmetic text changes.
- **FR-5.6 [D4]** Consequences shall cascade across later play where applicable: a choice may modify subsequent transmissions, remove an agent, consume help needed elsewhere, expose or protect the network, or change an operation's success probability or resolution.
- **FR-5.7 [D5]** Supported agent end states shall include safe, captured, turned, and killed. The implemented decision paths shall allow different playthroughs to reach different fates; the results screen need not assign every state in a single session.

## 6. Feedback and Presentation

- **FR-6.1 [V4]** Every new transmission shall produce a visible arrival alert and a clear queue update, including when another transmission is currently selected.
- **FR-6.2 [V4]** Choosing a response shall produce visible transmission feedback that confirms the instruction and indicates immediate state changes or costs.
- **FR-6.3 [V4]** Operation success and failure shall each produce distinct visible outcome feedback or animation.
- **FR-6.4 [V4, M3]** Trust changes shall be visibly called out with the affected agent, direction of change, and new rating.
- **FR-6.5 [A1, A2, A3]** The title, briefing, operations room, terminal, map, dossiers, and results screen shall share a coherent muted, tense cold-war palette and authored illustrated or pixel-art treatment. The operations-room background shall depict a command center with details such as screens, maps, filing storage, and dim lighting; it shall not be a flat-color backdrop.
- **FR-6.6 [A2, D1, D2]** Agent portraits shall be genuinely distinct character illustrations rather than recolors or labeled geometric placeholders. The map shall contain illustrated geography and pins, and dossier displays shall resemble physical documents.
- **FR-6.7 [A3, A4]** Transmissions shall use encrypted-terminal or typewriter styling; response controls shall use classified-document styling; and major screen changes or transmissions shall use static/interference effects.
- **FR-6.8 [M1-M5, D1-D5, V1-V4, A1-A4]** Core mechanics, content variants, and required information shall be presented with authored visual assets and styled controls. Default Godot widgets, plain text on solid fills, untextured geometry, and programmatic shapes alone shall not constitute the final presentation.

## 7. Results and Outcome Reporting

- **FR-7.1 [D5]** The results screen shall list each operation separately with its objective, success or failure, and a concise consequence or intelligence result.
- **FR-7.2 [D5]** The results screen shall list each agent separately with portrait or visual identifier, final fate (safe, captured, turned, or killed, as applicable), and relevant outcome detail.
- **FR-7.3 [M5]** The results screen shall show the overall intelligence gathered or protected and communicate the overall session result without replacing the required per-operation and per-agent detail.
- **FR-7.4 [D5]** Result entries shall reflect actual session state, including choices, expired windows, resource decisions, verified misinformation, and operation resolutions.

## 8. Technical and Boundary Requirements

- **FR-8.1 [BUILD]** The deliverable shall be a valid Godot 4 project located at `/workspace/game/` and shall launch headlessly with `godot --headless --path /workspace/game --quit-after 5`, exit with status 0, and produce no fatal errors.
- **FR-8.2 [V3]** The game shall support the 1280×720 evaluation viewport; all primary controls and information needed to complete a session shall be visible or reachable through clearly marked navigation at that resolution.
- **FR-8.3 [M2, M4]** Repeated input shall not answer the same message twice, spend the same cost twice, or resolve an operation more than once.
- **FR-8.4 [M2, M5]** Once an operation or agent is no longer active, later scheduling shall not incorrectly create actionable messages requiring that inactive participant; any already queued obsolete message shall be removed or visibly resolved as no longer actionable.
- **FR-8.5 [M5]** Starting a new playthrough shall reset timers, queues, resources, trust ratings, operation progress, and agent statuses to their defined initial values.

# Acceptance Criteria

- **AC-1 [BUILD]** Given the completed project, when `godot --headless --path /workspace/game --quit-after 5` is executed, then it exits with code 0 and reports no fatal error.
- **AC-2 [V1, M5]** Given a normal launch, the title screen appears before play and visibly includes the Spy Handler identity and authored encrypted-text, map-pin, and dossier motifs; starting proceeds to a briefing, then to the live operations room.
- **AC-3 [M5]** Given a full playthrough, the observable flow is title → briefing → live message handling → operation conclusions → detailed results, and both an operation success and an operation failure can be produced through valid play paths.
- **AC-4 [M1, V4]** During live play, messages arrive automatically; each actionable situation offers two to four responses; selecting a response visibly confirms it and changes operation, agent, trust, resource, later-event, or outcome state.
- **AC-5 [M2]** While one message is open, a message associated with another active operation can arrive and remain in a visible queue. At least one urgent message displays and enforces a shorter deadline than a routine message, and expiration applies a visible adverse consequence.
- **AC-6 [D2]** A single session visibly runs surveillance, extraction, and sabotage operations concurrently, with different objectives, stakes, timelines, locations, and authored visual identifiers.
- **AC-7 [D1]** At least three field agents can be inspected, and each differs in name, specialty, initial trust, personality, written voice, and genuinely distinct authored portrait.
- **AC-8 [M3, D3]** Across the playable content, reports, requests, warnings, and disinformation occur. At least one misleading claim conflicts with cross-referenceable evidence, and acting on versus rejecting it can change a later consequence.
- **AC-9 [M3, V4]** When intelligence is verified, the relevant agent's visible trust rating rises for accurate intel or falls for false intel, a visible update identifies the change, and the new rating persists.
- **AC-10 [M4]** The operations room always shows the remaining finite resource amount. Sending backup displays and deducts a cost; insufficient resources disable the action; extraction removes an agent from field availability; and waiting can cause a response window to close.
- **AC-11 [D4]** For at least one identical situation, choosing an aggressive response in one playthrough and a cautious response in another produces different downstream operation or agent states and different reported outcomes.
- **AC-12 [D5]** The results screen separately reports every operation's success or failure, every agent's resulting fate, and overall intelligence gathered. Replaying with different decisions can alter at least one operation result and one agent fate among safe, captured, turned, and killed.
- **AC-13 [V2, V3]** At 1280×720, the terminal, illustrated agent map, dossiers, and resource display are distinct and navigable; message text, choices, trust, operation state, timers, and resources remain readable without essential overlap; urgent items are visually distinct without relying only on wording.
- **AC-14 [V4]** New arrivals, transmitted responses, operation successes, operation failures, and trust changes each trigger distinct visible feedback.
- **AC-15 [A1, A2, A3, A4]** Visual inspection confirms a coherent authored cold-war command-center environment, distinct illustrated or pixel-art agent portraits, illustrated geography and pins, physical-looking dossiers, encrypted/typewriter transmission styling, classified response controls, and static/interference transitions; no required area relies solely on default widgets, flat backgrounds, text labels, or raw geometric placeholders.
- **AC-16 [M2, M4, M5]** Rapid or repeated input cannot double-spend resources or resolve a message twice; concluded operations do not generate invalid actionable prompts; and beginning a new playthrough restores all session state.
