# Overview

Rulescape is a polished, top-down 2D rules-horror roguelike survival micro-game built in Godot 4. A complete run begins at a themed title screen, continues through survivor selection and exploration of one anomaly site, and ends at a result screen from which the player can retry or return to the title screen without restarting the application.

Each anomaly site must feel like a specific haunted public place whose physical layout, props, clues, posted rules, timetable events, anomaly, and escape condition form one connected mystery. The presentation must be frightening, bloody, investigative, and oppressive, with a coherent dark visual language rather than a generic dungeon, cheerful fantasy setting, or abstract map.

The game is designed and presented legibly at 1280x720. The Godot project must reside at `/workspace/game/` in the implementation environment and must launch successfully with `godot --headless --path /workspace/game --quit-after 5`, exit with status 0, and produce no fatal errors.

## Game Purpose

The player must survive an ordinary place transformed by unstable rules. Success requires physically exploring the site, inspecting environmental evidence, distinguishing true instructions from incomplete, corrupted, misleading, or reversed rules, responding correctly to spatial anomaly threats, and completing the site-specific escape objective during the available timetable window. Obeying a false rule or violating a true one must have observable consequences, so deduction—not combat alone—is the central survival skill.

# Functional Requirements

## 1. Game Flow and Screens

- The title screen must display the Rulescape title and establish the selected site's rules-horror tone through themed artwork, typography, sound, animation, or atmospheric effects. It must provide a clear action to begin play.
- Beginning play must open a survivor-selection screen containing at least three selectable survivors.
- Each survivor entry must display a unique name, an authored portrait or avatar, and a description of one distinct tool, ability, or instinct. The distinctions must visibly affect exploration, clues, danger, or anomaly encounters and must not be cosmetic-only color changes or labels.
- After survivor selection, a normal run must begin in one of at least three playable anomaly sites. The game may select the site or allow the player to select it, but every site must be reachable through the ordinary game flow.
- The run must transition directly from selection into top-down exploration, then into either a victory or failure result screen.
- The result screen must state the outcome and explain the particular rule, clue, resource failure, anomaly encounter, or player decision that caused it. It must offer both retry and return-to-title actions.

## 2. Survivor Control and Spatial Exploration

- The player must directly control a visible survivor in a top-down 2D playfield using WASD and/or arrow keys.
- Movement must traverse intermediate positions in physical space. The survivor must collide with walls and blocked obstacles and must navigate through walkable floors, corridors, rooms, doorways, and hazards; input must not merely switch between named locations or abstract nodes.
- The survivor must be represented by an authored sprite, animated figure, or illustrated token appropriate to the horror art direction. A plain square, circle, label, or untextured shape is not sufficient.
- Each site must include multiple purpose-specific rooms or zones, constrained routes, blocked and/or locked passages, and reachable points of interest. The player must physically approach nearby notes, props, doors, hiding places, exits, hazards, or other objects before interacting with them.
- Walkable floor, solid walls, doors, interactable props, hazards, hiding places, exits, the survivor, and anomalies must be visually distinguishable. Camera framing, lighting, and map composition must keep the survivor's position and nearby threats understandable.
- Environments must use authored illustrated or pixel-art assets for primary elements. Floors, walls, doors, furniture, signage, hazards, lighting, and site-specific props must communicate the type of location without relying only on a site-name label or palette swap.

## 3. Site Content and Identity

- The shipped game must contain at least three distinct anomaly sites based on recognizable places such as a hospital, school, subway station, apartment block, or office.
- Every site must have its own name, visual identity, spatial and prop layout, written rule set, environmental clue chain, anomaly behavior, timetable events, and escape objective.
- The sites must differ through authored layouts and art—not solely through text labels, palette swaps, or alternate values hidden in code.
- Each site's rooms, props, clues, rules, anomaly, schedule, and escape objective must support a coherent local mystery. Environmental details must help explain what happened and help the player infer which rules are trustworthy.

## 4. Environmental Interaction and Discovery

- A context-sensitive interaction input must operate on a specific nearby target rather than on arbitrary distant or global objects.
- Interactive targets must include site-specific examples of clues, notes, keys, tools, locked exits, warnings, hiding places, terminals, or equivalent props.
- When the survivor enters interaction range, a themed prompt must identify the available action. Leaving range or making the target unavailable must remove or update the prompt.
- Searching or interacting must give immediate visible feedback and must update at least one meaningful state: player knowledge, active rules, inventory, route availability, objective progress, or escape readiness.
- Locked objects must communicate why they cannot yet be used. Obtaining the corresponding key, tool, clue, schedule state, or other prerequisite must visibly change the object's state or allow progress.
- Repeat interaction must not duplicate unique items or repeatedly grant one-time discoveries. Already searched, collected, unlocked, or exhausted objects must show an appropriate changed state or message.

## 5. Rules and Deduction

- Rules must be a central, readable gameplay system presented through in-world notes, posted signage, broadcasts, journals, corrupted panels, or strongly themed overlays tied to an inspected world object.
- The player must be able to inspect discovered rules during exploration. Active or known rules must also remain accessible through the HUD or a dedicated themed rule view.
- Every site must contain at least two rules with different conditions. Rules must govern meaningful actions such as entering or avoiding an area, searching, hiding, using an item, reacting to the anomaly, waiting for a time window, or attempting escape.
- Every site must contain at least one incomplete, misleading, corrupted, or reversed rule. Environmental clues must provide enough evidence to infer the underlying truth; the deceptive rule may not be an arbitrary coin flip.
- Correctly applying a rule must visibly prevent or reduce danger, reveal progress, permit safe movement, or help enable escape. Breaking a true rule or obeying a false one must cause an observable penalty such as health loss, sanity loss, time loss, route danger, or pursuit.
- Rule discoveries, corrections, and violations must be communicated through themed feedback such as note animation, text treatment, sound, screen effects, environmental changes, or warning indicators. Rules must never exist only as decorative prose disconnected from game state.

## 6. Timetable and Authored Events

- A visible clock, schedule, or time track must advance automatically while the player explores.
- The HUD must show the current time or schedule stage and upcoming authored thresholds clearly enough for the player to plan actions.
- Each site must define one or more authored timetable thresholds. Reaching a threshold must visibly alter play through a new or changed rule, changed anomaly behavior, danger escalation, route opening or closure, unlocked area, environmental transformation, or escape window.
- Threshold events must provide unmistakable audiovisual or UI feedback and update the objective or relevant rule information when appropriate.
- The timetable must connect to the site's mystery and escape logic. It must not be a decorative timer with no gameplay effect.
- If time expiration causes defeat or closes an escape opportunity, the player must receive a prior readable warning and the result screen must identify the missed timing condition.

## 7. Anomalies and Danger Responses

- Each site must contain at least one anomaly encounter within the playable map. Its appearance and behavior must be linked to that site's current time, rules, clues, or player choices rather than functioning as an unrelated random enemy.
- Anomalies must be visually distinct, unsettling authored sprites, silhouettes, animations, or effects that occupy or threaten space in the same playfield as the survivor.
- Encounters must communicate warning, proximity, pursuit, attack, or pressure through readable visual and/or audio feedback before or while harm occurs.
- During danger, the player must have at least two meaningful responses selected from spatial flight, hiding at a specific world location, using an item, activating the survivor's ability, obeying the correct rule, or taking a risky interaction.
- At least one correct response must visibly avoid or reduce harm. At least one incorrect, mistimed, or rule-breaking response must visibly cause health loss, sanity loss, time loss, or active pursuit.
- Hiding must require reaching and using a designated hiding object or zone. Fleeing must use normal spatial movement. Neither may be resolved solely by pressing an unrelated global UI button.
- Contact, capture, attacks, or rule violations must use a controlled consequence interval so one event cannot silently drain all resources in a single frame unless it is an explicitly telegraphed fatal condition.

## 8. Resources, Items, and Survivor Abilities

- The HUD must display health and/or sanity as the run's survival resource. Any resource loss must be visually apparent, and depletion must cause an reachable failure ending.
- The HUD must display the current inventory. Item pickup must show feedback and add the item to inventory unless it is immediately consumed by the interaction.
- At least one found item or survivor ability must be usable during exploration or danger and visibly change an outcome by revealing a clue, unlocking an escape route, preventing or reducing damage, calming an anomaly, or enabling a safer path.
- Every usable item or ability must communicate activation and result, and must expose an observable state such as consumed, spent, remaining quantity, active duration, or cooldown.
- Attempts to use an unavailable, depleted, or cooling-down item or ability must provide readable feedback and must not apply its effect.
- The chosen survivor's distinctive tool or ability must remain available and identifiable during the run and must produce its advertised gameplay effect.

## 9. Objectives, Victory, and Failure

- The HUD must show a current site-specific objective and update it when discoveries, timetable events, keys, tools, rules, or route changes alter the next required step.
- Victory must require satisfying the selected site's unique escape condition and then completing the corresponding exit interaction or escape action. Merely reaching a generic exit without the prerequisites must not win the run.
- Failure must be reachable through at least health or sanity depletion, anomaly capture or a fatal encounter, or a consequential rule violation. Site-specific failure conditions may supplement these causes.
- Once victory or failure is resolved, exploration input and resource changes must stop, and the game must transition once to the appropriate result state.
- Retry must start a fresh valid run with all run-specific state reset, including resources, clock, inventory, discoveries, rule state, anomaly state, object state, objective progress, and result flags.

## 10. HUD, Feedback, and Presentation

- During play, the interface must legibly show the current site name, clock or schedule, health and/or sanity, inventory, known or active rules, current objective, contextual interaction prompts, and anomaly warnings at 1280x720.
- HUD panels, notes, rule displays, prompts, buttons, and result screens must use styled, high-contrast, horror-themed assets and controls rather than unmodified default Godot widgets or raw labels.
- Movement, searching, item pickup, rule reveal, ability use, anomaly appearance, hiding or successful escape, damage or sanity loss, and ending transitions must each provide visible feedback through animation, popups, effects, flashes, particles, camera response, sound-linked visuals, or another clearly readable signal.
- Key moments—including rule revelation, timetable thresholds, anomaly arrival, damage, victory, and failure—must use atmospheric treatment such as flicker, fade, shake, lighting change, particles, or equivalent effects.
- Environments, survivor art, anomalies, notes, icons, UI panels, and effects must share a consistent limited dark palette and coherent horror style. Primary visual content must use authored real assets rather than programmatic solid-color rectangles, circles, or untextured geometry.

# Acceptance Criteria

1. **Build and launch (BUILD):** With the project installed at `/workspace/game/`, `godot --headless --path /workspace/game --quit-after 5` exits with code 0 and no fatal errors.
2. **Physical player control (M1):** In a run, WASD and/or arrow input visibly moves an authored survivor through intermediate positions in the top-down site; walls and obstacles block passage, and control is not an abstract location selector.
3. **Explorable site structure (M2):** The evaluator can walk among visibly distinct floors, rooms or zones, corridors, walls, doors, obstacles, hazards, and reachable points of interest and must make spatial navigation choices.
4. **Gameplay-connected rules (M3):** The evaluator can approach and inspect themed in-world rule sources, reread discovered rules, and demonstrate that at least one rule changes the safe choice for movement, interaction, hiding, item use, anomaly response, or escape.
5. **Consequential timetable (M4):** A visible schedule advances during exploration; crossing an authored threshold produces an observable route, rule, danger, anomaly, environment, or escape change.
6. **Site-linked anomaly (M5):** At least one visually distinct anomaly appears or threatens space within each playable site, gives readable warning or pressure feedback, and behaves according to that site's rules, clues, choices, or schedule.
7. **Multiple danger responses (M6):** In an encounter, the evaluator can demonstrate at least two responses. A correct response visibly prevents or reduces harm, while an incorrect response causes visible resource loss, time loss, or pursuit.
8. **Connected game loop (M7):** Without restarting the application, the evaluator can navigate title → survivor selection → site exploration → result, then use retry or return to title.
9. **Three meaningful survivors (D1):** Selection shows at least three survivors with distinct names and authored portraits/avatars. Testing each confirms a distinct, visible gameplay-changing tool or ability rather than a cosmetic-only difference.
10. **Three complete sites (D2):** At least three sites are reachable in normal play, and inspection confirms different names, authored environmental identities, layouts and props, rule text, anomaly behavior, and escape objectives.
11. **Proximity-based discoveries (D3):** Approaching and interacting with specific props reveals useful clues or items with immediate feedback and updates knowledge, inventory, rules, objectives, locks, or routes.
12. **Effective items and abilities (D4):** At least one found item or survivor ability can be activated during play, visibly changes an outcome, and shows consumption, quantity, active, spent, or cooldown state.
13. **Deductive rule variety (D5):** Every site presents at least two differently conditioned rules and at least one incomplete, misleading, corrupted, or reversed rule whose truth can be inferred from environmental evidence.
14. **Complete readable HUD (V1):** At 1280x720, site name, timetable, health/sanity, inventory, active/known rules, interaction prompt, anomaly warning, and current objective are all readable in themed UI.
15. **Action feedback (V2):** Movement, search, pickup, rule reveal, ability use, anomaly appearance, hiding/fleeing, damage or sanity loss, and escape/failure each have clear visible feedback and do not occur only as hidden variable changes.
16. **Reachable explained endings (V3):** The evaluator can trigger both victory by fulfilling a site escape condition and failure through resource depletion, capture, or rule violation; each styled result screen identifies the decisive rule, clue, resource, encounter, or decision.
17. **Clear navigation (V4):** At a glance, the evaluator can distinguish paths from collision boundaries, doors and interactables from scenery, and the anomaly's location from the survivor's, with camera and lighting supporting orientation.
18. **Coherent rules-horror art (A1):** Environments, survivors, anomalies, notes, UI, icons, and effects use a consistent dark, oppressive, investigative horror language without cheerful default styling or placeholder primary elements.
19. **Physical site identity (A2):** Each site's type is recognizable from authored architecture, furniture, signage, hazards, lighting, and props before reading its name; sites are not abstract diagrams or palette-swapped rooms.
20. **Authored survivor and anomaly presentation (A3):** Survivors and anomalies appear as distinct authored sprites, illustrated figures, silhouettes, animations, or effects in the playfield, never as plain shapes or labels.
21. **Polished thematic UI and atmosphere (A4):** The clock, resources, inventory, rules, notes, prompts, actions, and results use styled high-contrast widgets, while key gameplay events trigger visible atmospheric transitions or effects.
