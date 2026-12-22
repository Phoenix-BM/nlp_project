# Overview

Space Colony is a complete, playable asteroid-colony management tycoon game implemented in Godot 4. The player begins with a small crew and a minimally productive lander on a barren asteroid, then expands the settlement by mining materials, placing connected modules, assigning colonists to jobs, balancing oxygen, food, and power, researching advanced technology, and recovering from meteor strikes.

The game must present a polished vertical slice rather than a prototype. Its mechanics, interface, environment, characters, effects, and screens must use a coherent sci-fi frontier style and provide a complete path from the title screen to either a victory or defeat result.

## Game Purpose

The player's goal is to grow the initial landing party into a self-sustaining colony while keeping every lifeline available and preparing for unpredictable damage. Expansion creates a deliberate tradeoff: new modules consume mined construction materials, while additional colonists provide labor but increase colony consumption. The player succeeds by reaching the defined population milestone and loses if every colonist dies.

# Functional Requirements

## Game Flow and Time

- **FR-01 — Title screen:** On launch, the game shall display a styled title screen identifying the game as Space Colony and providing a control that starts a new colony.
- **FR-02 — New-colony initialization:** Starting a new colony shall transition to the colony-management view and initialize a small living crew, an initial lander, limited starting resources, an empty buildable grid, day 1, and no previously placed player modules or prior-session progress.
- **FR-03 — Simulation:** During colony play, simulation time shall advance continuously or in visible discrete ticks. Time advancement shall update the day counter, resource production and consumption, job output, research progress, population conditions, and meteor-event scheduling.
- **FR-04 — Complete loop:** The playable flow shall support title screen -> new colony -> building and job assignment -> ongoing resource and threat management -> victory or defeat -> result screen.
- **FR-05 — End conditions:** The colony shall end in defeat when no colonists remain and in victory when the colony reaches a clearly defined population milestone. Once either condition occurs, normal management input shall cease and the result screen shall be shown.
- **FR-06 — Result screen:** The result screen shall state whether the outcome was victory or defeat and shall present the colony's population, days survived, colony rating, and earned colony achievements in a styled sci-fi presentation.

## Colony Map and Construction

- **FR-07 — Colony view:** The main play area shall show a top-down, rocky and cratered asteroid surface over a space backdrop, with a readable placement grid over the buildable area.
- **FR-08 — Build interface:** A visually separate build menu shall list modules available for construction. Each entry shall identify its module type and material cost and shall communicate whether it is available, unaffordable, or locked by research.
- **FR-09 — Placement:** The player shall be able to select an available, affordable module and place it on a valid unoccupied grid cell. A successful placement shall deduct the displayed material cost exactly once and make the module immediately visible in the colony.
- **FR-10 — Placement validation:** Placement shall be rejected without spending materials when the target cell is occupied, outside the buildable grid, disconnected from the existing colony, the module is locked, or the colony lacks the required materials. The interface shall visibly communicate why placement was rejected.
- **FR-11 — Adjacency:** Every player-built module shall connect orthogonally to at least one existing lander or module. The colony view shall visibly represent connections between adjacent connected structures.
- **FR-12 — Module differentiation:** Each module type shall have its own function, name, cost, and visually distinct authored sprite or illustration with a recognizable silhouette. Text labels or color swaps alone shall not be the only means of distinguishing module types.
- **FR-13 — Basic module set:** At minimum, the build system shall include:
  - a **habitat**, which adds colonist housing capacity and contributes living-condition quality;
  - a **farm**, which produces food when supported by the required workforce and colony inputs;
  - a **solar panel**, which produces power;
  - an **oxygen recycler**, which produces oxygen;
  - a **mine**, which enables assigned miners to extract materials from the asteroid.
- **FR-14 — Advanced modules:** Research shall unlock at least a **greenhouse**, **fusion reactor**, and **shield generator**. These structures shall use distinct authored art and provide advanced food production, power production, and meteor protection respectively. A deep-mining rig may also be included as an additional advanced material-production module, consistent with the source vision.
- **FR-15 — Visible growth:** Placed modules and their connections shall remain visible, causing the colony to transform spatially and visually from a lone lander into a substantially larger base as the player builds.

## Resources and Economy

- **FR-16 — Tracked resources:** The simulation shall track oxygen, food, power, and construction materials as finite numerical state. These values shall not be cosmetic.
- **FR-17 — Lifeline balance:** Colonists and operating modules shall consume their applicable resources over time, while staffed and operational production modules shall add their applicable output. The resulting changes shall be reflected in the HUD.
- **FR-18 — Resource failure:** If oxygen, food, or power reaches zero, a critical warning shall appear and colonists shall begin dying while that shortage persists. Restoring the depleted resource shall stop shortage-caused deaths, but shall not revive dead colonists.
- **FR-19 — Material production:** Assigned miners working through an operational mine or mining facility shall generate construction materials over time. Colonists not assigned as miners shall not generate mining output.
- **FR-20 — Material spending:** Construction shall require and consume materials. Materials shall not be infinite, building shall never be free unless a module is explicitly displayed with a zero cost, and no purchase shall reduce the counter below zero.
- **FR-21 — Visible feedback:** Resource production and extraction shall produce visible activity or feedback in the colony view in addition to updating the relevant counters or meters.

## Colonists, Jobs, and Morale

- **FR-22 — Colonist representation:** Every living colonist shall exist as an individual visible character sprite in the colony view. Colonists shall move between appropriate modules rather than being represented only as a number or as dots.
- **FR-23 — Job roles:** Each colonist shall have exactly one current assignment from **idle**, **miner**, **farmer**, **engineer**, or **researcher**. The player shall be able to change assignments through the interface, subject to the number of living colonists.
- **FR-24 — Automatic work:** Assigned colonists shall perform their role automatically over simulation time: miners extract materials, farmers support food production, engineers repair or maintain modules, and researchers generate research progress.
- **FR-25 — Idle workers:** Idle colonists shall continue consuming applicable colony resources but shall produce no job output.
- **FR-26 — Assignment integrity:** The sum of colonists assigned across all roles, including idle, shall equal the living population; the interface shall prevent assigning more workers than exist.
- **FR-27 — Morale state:** The game shall maintain and visibly display colonist or colony morale. Morale shall change in response to habitat quality or capacity, workload, and access to habitat amenities.
- **FR-28 — Morale effect:** Low morale shall reduce colonist productivity, measurably lowering job output compared with otherwise equivalent colonists at normal morale. The interface shall communicate when low morale is affecting production.
- **FR-29 — Death feedback:** When a colonist dies, the population and job totals shall update immediately, any invalid excess assignments shall be resolved, and a visible death notification or effect shall identify the event and its cause.

## Research and Progression

- **FR-30 — Research access:** Advanced modules shall begin locked and shall not be constructible until their corresponding research is completed.
- **FR-31 — Research production:** Colonists assigned as researchers shall generate research progress over time. With no researchers assigned, research shall not advance.
- **FR-32 — Research choices:** The research interface shall expose at least three completable unlocks corresponding to the greenhouse, fusion reactor, and shield generator, and shall display locked, in-progress, and completed states.
- **FR-33 — Unlock outcome:** Completing research shall permanently unlock its associated module for the current colony and make that module available in the build menu, subject to construction cost and placement rules.

## Population Growth

- **FR-34 — Conditional growth:** Population shall increase only when the colony simultaneously has sustained surplus lifeline resources and unused habitat capacity. Population growth shall not occur merely because time passes.
- **FR-35 — Growth effects:** Each new colonist shall become visible, enter the job-assignment pool as idle, add to the population total, and increase ongoing colony consumption.
- **FR-36 — Capacity boundary:** Population growth shall not cause the population to exceed available habitat capacity.

## Meteors, Damage, and Repair

- **FR-37 — Random threat:** During colony play, meteor strikes shall occur at unpredictable simulation times and target colony locations or modules.
- **FR-38 — Strike sequence:** A meteor strike shall use a visible animated approach or impact effect, identify the affected area, and apply damage to a struck module. The event shall also produce a clear alert.
- **FR-39 — Damage states:** Module damage shall be visibly distinguishable from an undamaged state. Damage shall reduce or disable the module's function, and sufficient damage shall destroy and remove the module and its output.
- **FR-40 — Repair:** The player shall have an actionable means to repair damaged modules using engineer capacity. Repair progress and completion shall be visible; completed repair shall restore the module's functionality.
- **FR-41 — Redundancy:** Destruction or disabling of a production module shall immediately remove or reduce its resource contribution, so redundant production has a meaningful survival benefit.
- **FR-42 — Shield protection:** An operational shield generator shall visibly protect a defined part or all of the colony and shall prevent or reduce meteor damage within its protection coverage.

## HUD, Feedback, and Controls

- **FR-43 — Persistent HUD:** During colony play, the HUD shall simultaneously show oxygen, food, and power levels; construction materials; living population; morale; and current day in clear, non-overlapping regions.
- **FR-44 — Resource meters:** Oxygen, food, and power shall use visually distinct meters that update as values change and make current quantity or fill state readable.
- **FR-45 — Critical warnings:** A lifeline approaching or reaching depletion shall trigger an attention-catching, resource-specific warning using warning-light styling or an equivalent themed visual treatment. Warnings shall not obscure required controls.
- **FR-46 — Action feedback:** Building, assignment changes, resource extraction, research completion, population growth, repairs, meteor impacts, resource depletion, and colonist deaths shall each produce an observable visual response beyond an unchanged static display.
- **FR-47 — Input clarity:** Selectable build entries, grid cells, modules, job controls, research entries, repair actions, and end-screen controls shall visibly react to hover, focus, selection, availability, or activation as appropriate to the supported input method.

## Visual and Audio Presentation

- **FR-48 — Art direction:** The asteroid, modules, colonists, interface, and effects shall share a consistent space-industrial frontier visual language. The final presentation shall not resemble default Godot controls or an unstyled debug view.
- **FR-49 — Authored imagery:** The environment, module structures, colonists, and important UI framing shall use authored illustrated or pixel-art assets. Plain programmatic shapes, solid-color fills, text-only markers, or untextured geometry shall not serve as the primary visual representation.
- **FR-50 — Environment art:** The asteroid shall use textured rocky terrain with visible crater detail, while the surrounding space shall contain stars and distant celestial bodies so the setting reads as an alien world rather than a flat gray board.
- **FR-51 — Themed UI:** Resource meters shall have holographic or equivalent sci-fi treatment, the build and research menus shall use tech-panel framing, and alerts shall use warning-light aesthetics. All text and controls shall remain legible against their backgrounds.
- **FR-52 — Animation and atmosphere:** The game shall visibly animate colonist travel, solar-panel motion, meteor approach and impact, active resource production, and ambient space motion such as twinkling stars. The play screen shall not be wholly static when the simulation is running.
- **FR-53 — Layering and readability:** The grid, terrain, connections, modules, colonists, effects, menus, HUD, and alerts shall be layered so that gameplay state remains readable and interface regions do not unintentionally overlap.

## Technical and State Boundaries

- **FR-54 — Launch target:** The deliverable shall be a Godot 4 project located at `/workspace/game/` and shall launch without fatal errors using `godot --headless --path /workspace/game --quit-after 5`.
- **FR-55 — State consistency:** Resource values, population, assignments, capacity, research state, module state, day, rating inputs, and end conditions shall remain synchronized after every construction, production tick, assignment, growth, damage, repair, death, and scene transition.
- **FR-56 — Empty-population behavior:** Once population reaches zero, production requiring workers and research progress shall stop, no further population growth shall occur, and defeat shall be resolved once.
- **FR-57 — Destroyed-module behavior:** Destroyed modules shall not produce resources, provide housing or amenities, enable mining, grant shield protection, or accept repair as though merely damaged.

# Acceptance Criteria

## Build and Complete Loop

- **AC-01 (BUILD):** Running `godot --headless --path /workspace/game --quit-after 5` exits with code 0 and reports no fatal error.
- **AC-02 (M5):** From the title screen, a tester can start a fresh colony, build modules, assign jobs, observe time and threats advance, and reach a styled result screen by either losing all colonists or reaching the population milestone.
- **AC-03 (M5):** The result screen clearly distinguishes victory from defeat and shows population, days survived, colony rating, and achievements.

## Mechanics

- **AC-04 (M1):** The tester can spend materials to place a module on an unoccupied grid cell adjacent to the current colony; the placed illustrated module and its connection appear, and invalid placement does not spend materials.
- **AC-05 (M1, V1):** Oxygen, food, and power meters are simultaneously visible and change during play. Driving any one to zero produces a critical warning and observable colonist deaths if the shortage persists.
- **AC-06 (M2):** The tester can move living colonists among idle, miner, farmer, engineer, and researcher roles. Each assigned role performs its distinct automatic function, while idle colonists consume resources without generating job output.
- **AC-07 (M3):** With at least one miner and an operational mining facility, the visible material counter increases over time; placing a priced module decreases it by that cost, and construction cannot make it negative.
- **AC-08 (M4):** During a meteor event, an animated strike visibly damages or destroys a module. Damage has a visible state and gameplay consequence, and a damaged non-destroyed module can be restored through engineer repair capacity.

## Content and Progression

- **AC-09 (D1):** Habitat, farm, solar panel, oxygen recycler, and mine are available as five functionally different basic module types, each represented by distinct authored structure art and not merely by labels or color changes.
- **AC-10 (D2):** A visible morale indicator changes in response to living conditions, workload, or amenities; deliberately lowering morale causes measurable reduction in job output.
- **AC-11 (D3):** Greenhouse, fusion reactor, and shield generator begin locked. Assigning researchers advances visible research, and completing each of at least three research entries unlocks the corresponding advanced module.
- **AC-12 (D4):** Population does not grow without both surplus lifeline resources and free habitat capacity. When both conditions persist, a new visible colonist joins, consumption rises, and habitat capacity is never exceeded.
- **AC-13 (D5):** A newly started colony is visually dominated by its lander, while a developed colony contains numerous persistent, connected structures and is immediately recognizable as a larger base.

## Functional Visuals

- **AC-14 (V1):** Oxygen, food, power, population, materials, morale, and day are readable at the same time in non-overlapping themed HUD regions, and critical-resource warnings are conspicuous.
- **AC-15 (V2):** The colony view visibly distinguishes textured asteroid terrain, a readable grid, connected module types, and moving colonist characters; the build menu does not cover or blend into the play area.
- **AC-16 (V3):** A tester can visually identify successful construction, mining output, meteor impact and damage, lifeline depletion, repair progress, research completion, population growth, and colonist death without relying solely on hidden state or console output.

## Presentation and Art

- **AC-17 (A1):** The play screen and result screen consistently use a sci-fi frontier, space-industrial art direction across terrain, structures, characters, effects, and UI, with no unstyled default-Godot presentation.
- **AC-18 (A2):** Structures use illustrated or pixel-art depictions with distinct silhouettes such as domes, arrays, recyclers, mines, greenhouses, and reactors; colonists are recognizable character sprites rather than dots.
- **AC-19 (A3):** The play area contains authored rocky/cratered surface texture plus a star field and distant celestial detail; it is not a flat gray background.
- **AC-20 (A4):** The HUD uses styled sci-fi chrome, including themed lifeline meters, framed technology/build panels, and warning-light alerts rather than default widgets or raw geometric placeholders.
- **AC-21 (A5):** While simulation is active, colonists walk, solar panels move, active production shows visible activity, meteor strikes animate and create impact effects, and at least the stars exhibit ambient motion.

## Boundary and Consistency Checks

- **AC-22:** Attempting to build while a module is locked, unaffordable, outside the grid, on an occupied cell, or disconnected is rejected with visible feedback and no state or material change.
- **AC-23:** Job totals never exceed living population; after deaths, displayed assignments and automatic output agree with the reduced workforce.
- **AC-24:** A destroyed habitat immediately removes its capacity and amenities, a destroyed producer removes its output, and a destroyed shield removes its protection. Destroyed structures cannot continue functioning invisibly.
- **AC-25:** Defeat and victory each trigger only once, stop further management actions, and cannot both be awarded for the same colony.
