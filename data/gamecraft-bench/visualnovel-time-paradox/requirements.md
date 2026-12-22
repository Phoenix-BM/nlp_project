# Overview

**Time Paradox** is a complete, shippable Godot 4 visual-novel micro-game about repairing a damaged present by changing decisions in the past. The player investigates a shared location across the present and at least three distinct past moments, makes dialogue choices, observes reality rewriting, and revisits prior decisions when their combined consequences create contradictions. The primary play tension comes from finding a compatible set of choices: an intervention may solve one present-day problem while consuming a person, object, or opportunity needed by another intervention.

The game shall provide a continuous playable loop from a styled title screen through investigation, time travel, consequence review, paradox resolution, and an ending. It shall run at a target presentation size of 1280×720 and launch as a valid Godot 4 project without fatal errors.

## Game Purpose

The player's goal is to reach a stable present in which all identified problems are fixed and no paradox remains active. To do so, the player must:

- identify at least three different problems in the initial present;
- use a player-controlled time device to visit at least three distinct past moments;
- make dialogue choices whose effects persist and visibly alter the present;
- use the timeline map and paradox meter to understand incompatible choices;
- revisit past moments and select alternative paths that satisfy conflicting requirements; and
- choose or reach an ending, with the true ending available only when every problem is fixed and every paradox is resolved.

The intended tone is sci-fi mystery. Illustrated environments, character portraits, holographic timeline elements, temporal distortion, and reality-rewrite feedback shall make causal changes legible and give the game the vertigo of watching reality change.

# Functional Requirements

## 1. Runtime and Screen Flow

- The deliverable shall be a Godot 4 project that starts at a styled title screen rather than directly in gameplay.
- The title screen shall identify the game as **Time Paradox**, include a clear control to begin, and use authored clock, split-timeline, or related temporal imagery within the same sci-fi mystery art direction as gameplay.
- Starting the game shall enter the initial present-day scene, where dialogue and scene composition establish at least three unresolved problems.
- A normal playthrough shall proceed without application restarts through: title screen → initial present → player-initiated jump → past choice → return to a changed present → additional past visits and choice revisions → paradox resolution or collapse → result screen.
- Every gameplay view shall display an unambiguous current-period label. Past moments shall have unique names or dates, not a single generic “Past” label.

## 2. Narrative Content and Present-Day Problems

- The story shall take place in past and present versions of the same principal location so the player can compare its state across time.
- The initial present shall contain at least three visibly and narratively different problems, such as a missing person, a destroyed building, and a broken relationship or nonsensical message.
- Each problem shall require a different intervention in a past moment; one repeated choice or action shall not solve all problems.
- Each problem shall have a tracked state that can be inspected through the scene, dialogue, and/or timeline map.
- Changing a tracked problem shall affect the present through at least one authored visual difference—such as a character appearing or disappearing, a repaired or destroyed environment, or an object being moved—and through contextually matching dialogue.
- The game shall contain sufficient dialogue to establish the mystery, explain the stakes of each past decision, identify contradictions, reveal alternative paths, and distinguish the endings.

## 3. Time Travel and Past Moments

- A visible time-device control shall allow the player to initiate jumps between the present and unlocked past moments. Time jumps shall not occur solely as automatic story transitions.
- At least three distinct past moments shall be visitable. Each shall use a visibly different authored scene variant and shall contain a different character encounter and a different set of dialogue choices.
- The past and present versions of the location shall be distinguishable using meaningful illustrated differences in environment condition, props, character presence, and/or color treatment. A label or flat color swap alone is insufficient.
- After making a past choice, the player shall be able to return to the present and immediately observe at least one resulting change in character presence, objects/environment, or available dialogue.
- At least two separate past choices shall produce observable and materially different present-day consequences.
- Once a past moment has been visited, the player shall be able to revisit it from the timeline map and replace or adjust the choice made there. Replacing a choice shall recompute all dependent present problems, contradictions, dialogue, and visuals.

## 4. Dialogue and Choice Handling

- Dialogue shall show the current speaker, readable dialogue text, and an illustrated portrait when a character is speaking.
- Choice prompts shall present clearly labeled, selectable options in styled futuristic controls. Selecting an option shall record the decision, advance the scene, and update the causal state.
- A choice with resource or dependency consequences shall communicate enough narrative information for the player to infer what person, object, or opportunity it uses or preserves.
- Revisiting a past moment shall make the currently recorded choice identifiable and allow the player to choose an alternative rather than being locked into the first selection.
- Controls shall prevent accidental multiple submissions while a transition or consequence update is playing.

## 5. Causal State and Paradoxes

- The game shall evaluate the combined effects of all recorded past choices rather than treating each scene as an isolated branch.
- A paradox shall arise from a named, specific incompatibility between choices—for example, one rescue requires an object that another rescue consumed—not merely from accumulating an arbitrary penalty.
- The game shall implement at least two distinct paradox situations. The situations shall involve different conflicting dependencies and have different alternative resolution paths.
- Each paradox shall identify the conflicting choices or requirements in the timeline interface so the player can decide which past moment to revisit.
- Activating a contradiction shall visibly add an active paradox and increase the paradox meter by a deterministic amount. Removing the contradiction through a compatible alternative shall remove that paradox and lower the meter accordingly.
- Each paradox shall have at least one alternative combination of past choices that preserves both affected objectives without contradiction. Resolution must require the player to revise or discover a path, not merely press a generic “resolve” control.
- The meter shall have a clearly marked collapse threshold. If active contradictions fill the meter to that threshold, interaction shall stop, a timeline-collapse effect shall play, and the game shall enter the failure result.
- The meter and failure check shall update immediately after causal state is recomputed. The game shall not report a stable timeline while any active paradox remains.

## 6. Timeline Map

- A player-accessible timeline map shall visualize the present and all available past jump points as connected branches or nodes.
- For each relevant node or branch, the map shall communicate the recorded choice/state, whether its outcome is stable or conflicted, and any active paradox associated with it.
- The map shall identify the player's current temporal position and the present reality's overall stability.
- Selecting an unlocked past node shall initiate travel to that moment so the player can adjust its choice. Selecting the present node shall return the player to the recomputed present.
- Locked or unavailable nodes, if any, shall be visually distinct and shall not respond as though selectable.
- The timeline map, its connection paths, node states, and paradox markers shall be authored sci-fi UI assets rather than a plain text list or default Godot controls.

## 7. Feedback and Presentation

- Every time jump shall show a visible temporal-distortion transition, using authored shader, particle, ripple, glitch, clock, or color-shift effects before the destination becomes interactive.
- Returning to a present whose causal state changed shall show a reality-rewrite animation and then reveal the updated environment, characters, props, and dialogue.
- Creating a paradox shall produce an immediate warning treatment in addition to the meter change, such as a red temporal fracture, glitch pulse, warning sound, or animated paradox marker.
- Resolving a paradox shall produce a distinct stabilization treatment and visibly clear or stabilize its marker.
- Backgrounds shall be illustrated environments. Characters shall use illustrated portraits, and meaningful scene variants shall use genuine asset differences rather than only programmatic shapes, solid fills, labels, or tint changes.
- Dialogue frames, choice buttons, period indicators, timeline controls, paradox meter, and result panels shall use coherent temporal-themed sci-fi chrome. Raw default Godot widget styling shall not be visible.
- Past scenes, present scenes, UI, transitions, and ending imagery shall share a consistent sci-fi mystery visual language and remain readable against their backgrounds.
- At 1280×720, dialogue, choices, current-period information, timeline map, and paradox meter shall remain within the viewport, shall not overlap one another, and shall remain legible.

## 8. Endings and Results

- The game shall support at least three outcome classes: a true ending, one or more partial/incomplete endings, and paradox-collapse failure.
- The true ending shall be reachable only when all three or more present-day problems are fixed and the active paradox count is zero.
- A partial ending shall reflect a non-collapsed timeline in which at least one problem remains unresolved. Different solved/unsolved states may select additional partial variants.
- The failure ending shall occur when the paradox meter reaches its collapse threshold.
- Each ending class shall have unique narrative text and unique authored imagery that depicts or symbolizes its resulting timeline state; changing only an ending label is insufficient.
- The styled result screen shall state which ending was reached, summarize the final timeline state, show which present-day problems were fixed, and report the number or identities of paradoxes resolved and any that remain.
- The result screen shall provide a clear way to begin another run or return to the title screen so the player can explore other outcomes.

## 9. State Integrity and Boundary Conditions

- Causal state shall persist while moving between scenes, opening or closing the timeline map, and revisiting past moments during the same run.
- A past choice shall have exactly one recorded current value per moment; changing it shall replace its previous causal effects rather than stacking duplicate effects.
- Repeated travel without changing a choice shall not duplicate problems, paradoxes, dialogue entries, or meter increases.
- The game shall handle any valid order of unlocked past visits and recompute the same final present for the same set of recorded choices.
- Interactive controls shall remain available until an ending or collapse transition begins. During such a transition, conflicting navigation and choice inputs shall be disabled.
- Starting a new run shall reset past choices, problem states, active and resolved paradox state, meter value, unlocked progression, and ending state to their intended initial values.

# Acceptance Criteria

- **BUILD — Launch:** Running `godot --headless --path /workspace/game --quit-after 5` exits with code 0 and no fatal errors.
- **V1 — Startup:** Normal startup displays the styled **Time Paradox** title screen with authored temporal/sci-fi imagery and a functional start control; it does not expose default Godot UI.
- **M1, V2 — Player-controlled travel:** From the initial present, the player can activate the time device, reach a visually distinct past version of the location, and return to the present without restarting. A visible period name/date identifies every destination.
- **M2 — Consequences:** A tester can choose at least two different past dialogue interventions and, after returning, observe the corresponding distinct change in present characters, illustrated environment/objects, or available dialogue.
- **D1 — Three moments:** The timeline exposes at least three visitable past moments. Each has its own authored visual variant, character encounter, and dialogue choices.
- **D2, D5 — Three problems:** The initial present visibly establishes at least three different problems. Each is solved by a different intervention, and each solved/unsolved state creates a matching authored visual change in the present.
- **M3, D3 — Paradox play:** At least two named contradictions can be deliberately produced from specific incompatible choices. Each raises the visible paradox meter, identifies its conflicting requirements, and can be cleared by revisiting past moments and selecting its own compatible alternative path.
- **M3 — Collapse:** Producing enough active contradictions to fill the meter immediately triggers a visible timeline-collapse sequence and the failure ending; normal interaction cannot continue behind the result.
- **M4 — Timeline navigation:** The timeline map displays the current position, present reality state, available time-jump points, recorded branches, and active paradoxes. A tester can use it to revisit a past moment, revise its choice, and see the map and present recomputed.
- **M5 — Complete loop:** A tester can complete title → troubled present → past choices → changed present → paradox resolution → ending in one uninterrupted run.
- **D4 — Ending variety:** Testing the relevant states produces at least three distinct results: true ending when every problem is fixed and no paradox is active, partial ending when the timeline has not collapsed but one or more problems remain, and failure when the meter fills. Each uses unique text and authored imagery.
- **V3 — Legibility:** At 1280×720, dialogue choices, current time period, timeline map, and paradox meter are readable, fully on-screen, and non-overlapping; the player can determine temporal position and paradox status at all times during gameplay.
- **V4 — Event feedback:** Time travel visibly distorts the scene, a changed present visibly rewrites, paradox creation produces a warning effect, and paradox resolution produces a distinct stabilization effect.
- **A1–A4 — Art and UI:** Inspection shows a coherent sci-fi mystery art direction across illustrated past/present environments, character portraits, ending art, holographic timeline and meter assets, temporal effects, dialogue frames, and futuristic choice controls. Core presentation does not rely entirely on flat programmatic geometry, solid-color fills, text labels, or default widgets.
- **State integrity:** Revisiting a past choice replaces its earlier effect; repeating travel without a new selection does not duplicate effects; identical choice combinations yield identical present states regardless of visit order; starting a new run resets all run state.
