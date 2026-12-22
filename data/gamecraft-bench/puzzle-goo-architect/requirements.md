# Overview

Goo Architect is a complete, shippable 2D construction-puzzle micro-game built in Godot 4. The player spends a limited supply of living goo creatures to construct physics-driven towers, bridges, lightweight lifting structures, and demolition mechanisms. Placed goo automatically bonds to nearby structure nodes; gravity, elasticity, weight, wind, and hazards then act on the resulting structure in real time. Each level is won by delivering a stated minimum number of goo blobs to a hard-to-reach goal pipe.

The game shall present at least 10 levels grouped into multiple visually distinct themed worlds. Across the campaign, terrain layouts, pipe locations, available goo types, quotas, and hazards shall change so that players must use different structural strategies rather than repeat a single vertical stack. The experience shall include a title screen, world-grouped level selection, gameplay, and a completion/results flow.

## Game Purpose

The purpose of Goo Architect is to make every placement a constrained structural-engineering decision with immediate, readable physical consequences. Players must balance reach, strength, flexibility, lift, weight distribution, hazard avoidance, and supply efficiency while watching their living construction stretch, sway, settle, or fail. The game shall reward successful delivery to the pipe and recognize goo saved beyond the amount needed to complete the level.

# Functional Requirements

## 1. Application and Game Flow

- **FR-1.1 — Runtime:** The game shall be a Godot 4 project that launches successfully in headless mode with `godot --headless --path /workspace/game --quit-after 5`, exits with status code 0, and produces no fatal errors.
- **FR-1.2 — Title screen:** Launching the game shall open a styled title screen rather than entering gameplay directly. It shall display the game title, animated goo creatures, and an unambiguous control that begins or continues play.
- **FR-1.3 — Level selection:** The game shall provide a styled level-select screen that groups levels by themed world and communicates each selectable level's identity. Completing or leaving a level shall provide a route back to level selection.
- **FR-1.4 — Campaign scope:** The campaign shall contain at least 10 playable levels distributed across at least two themed worlds.
- **FR-1.5 — Level start:** Selecting an available level shall load its gameplay scene with the correct terrain, goal pipe, supply, collection quota, hazards, and permitted goo types.
- **FR-1.6 — Completion flow:** When the collection quota is reached, active building input shall end and an animated transition shall lead to a styled results screen. The results screen shall show the completed level, number of blobs saved, and a control to start the next level. It shall also provide a route to level selection when no next level is chosen.

## 2. Level Presentation and HUD

- **FR-2.1 — Visible play space:** During play, the terrain, relevant gaps or obstacles, hazards, existing structure nodes, available attachment points, goal pipe, and supply area shall be visible and distinguishable at a 1280×720 viewport.
- **FR-2.2 — HUD content:** The gameplay HUD shall continuously show the current world/level identity, remaining supply count separately for each available goo type, and collection progress in the form `collected / quota` or an equally explicit equivalent.
- **FR-2.3 — Connection readability:** Each bond shall remain visually distinguishable from blobs, terrain, hazards, and the background. The player shall be able to tell which blobs are connected and identify valid nearby attachment points before committing a placement.
- **FR-2.4 — Drag preview:** While a supplied blob is being dragged, the game shall preview its prospective placement and the attachment points or bonds that will be created if released at the current location. Invalid placement shall be visually distinguishable from valid placement.
- **FR-2.5 — Authored interface:** Title, navigation, HUD, level-select, and results elements shall use a coherent themed presentation with authored visual assets and styled controls; essential information shall not rely solely on default Godot widgets, plain labels, or raw geometric shapes.

## 3. Goo Supply and Placement

- **FR-3.1 — Finite supply:** Each level shall define a finite supply count for every available goo type. A blob shall be removed from that type's remaining count when a valid placement is committed. The player shall not be able to place a type whose count is zero.
- **FR-3.2 — Drag source:** The player shall be able to press or click a goo type in the supply area, drag a prospective blob into the play space, and release it to attempt placement.
- **FR-3.3 — Valid attachment:** A placement shall be valid only when the prospective blob is within the configured attachment range of one or more existing structure nodes or level-provided anchor nodes and does not occupy forbidden terrain or hazard space.
- **FR-3.4 — Automatic bonds:** On valid release, the blob shall enter the physics structure and automatically form elastic bonds to the eligible nearby attachment points shown by the preview. The placed blob shall be part of a connected structure rather than fixed at an arbitrary screen coordinate.
- **FR-3.5 — Invalid release:** On invalid release, no blob shall be added, no bond shall be created, and the supply count shall remain unchanged. The prospective blob shall return to or disappear into the supply area with clear visual feedback.
- **FR-3.6 — Placement reaction:** A successfully placed goo character shall visibly react to placement through character animation, expression, squash/stretch, or a combination of these.
- **FR-3.7 — Efficiency tracking:** Each level shall record how many supplied blobs remain when the quota is achieved. This saved-blob value shall be used as the completion bonus metric and displayed on the results screen.

## 4. Structure Physics and Failure

- **FR-4.1 — Continuous simulation:** Placed blobs and their bonds shall participate in a continuous 2D physics simulation during and after building input.
- **FR-4.2 — Gravity and equilibrium:** Gravity shall pull non-anchored structure elements downward. After a placement or disturbance, the structure shall sway and progressively settle toward equilibrium rather than snap immediately to fixed positions.
- **FR-4.3 — Elastic response:** Flexible bonds shall visibly lengthen, contract, and wobble as forces change. Connected blobs shall visibly stretch or deform when their bonds are under stress.
- **FR-4.4 — Load transfer:** Blob weight, off-center loading, lift, and environmental forces shall transfer through connected bonds so that tall, thin, or unbalanced structures can buckle, lean, or topple.
- **FR-4.5 — Bond failure:** Every breakable bond shall have a defined stress or extension limit. If that limit is exceeded for the configured failure condition, the bond shall snap, cease transmitting force, and provide visible break feedback.
- **FR-4.6 — Failure continuity:** A snapped or hazard-destroyed connection shall not freeze or reset the structure; the remaining connected and disconnected bodies shall continue responding to physics.

## 5. Goo Types

- **FR-5.1 — Goo variety:** The campaign shall include four mechanically and visually distinct goo types: standard flexible green goo, rigid structural gray goo, balloon/lift pink goo, and flammable red goo.
- **FR-5.2 — Standard green goo:** Standard goo shall use flexible, visibly elastic bonds suited to general construction.
- **FR-5.3 — Rigid gray goo:** Rigid goo shall create stiffer joints or bonds than standard goo, with less deformation under the same load, making it useful for foundations and reinforcement.
- **FR-5.4 — Balloon pink goo:** Balloon goo shall apply upward lift that measurably reduces supported weight or raises connected structure elements. Its lift behavior shall be visible during simulation.
- **FR-5.5 — Flammable red goo:** Flammable goo shall be capable of ignition by a defined fire source or player-accessible ignition interaction. Ignition shall visibly burn the goo and shall clear designated burnable obstacles, enabling routes that cannot be opened by ordinary contact.
- **FR-5.6 — Visual identity:** Goo types shall use different authored character art or illustrated silhouettes/details, not merely color swaps or text labels. Their appearance shall communicate their role while remaining consistent with the shared goo-creature art direction.
- **FR-5.7 — Property feedback:** The physical distinction among goo types shall be observable under play: flexible goo shall deform more than rigid goo, balloon goo shall produce lift, and flammable goo shall visibly ignite and affect burnable obstacles.

## 6. Goal, Collection, and Level Success

- **FR-6.1 — Goal pipe:** Every level shall contain a mechanically detailed, visually distinct goal pipe or equivalent pipe target placed in a location that requires construction to reach.
- **FR-6.2 — Collection quota:** Every level shall define and display a positive minimum number of blobs that must be collected. Merely touching the pipe with a bond or an uncollected structure shall not complete the level unless the required number of blobs has been collected.
- **FR-6.3 — Collection trigger:** When an eligible goo blob reaches or touches the pipe's collection area, the game shall remove that blob from ordinary structure play, increment collected progress exactly once, and update the HUD.
- **FR-6.4 — Collection feedback:** Collection shall use a visible suction sequence in which the blob moves or deforms toward and into the pipe, accompanied by suitable particle, motion, expression, and/or audio feedback. Collection shall not appear as an unexplained instantaneous disappearance.
- **FR-6.5 — Success condition:** The level shall complete as soon as collected progress meets or exceeds the displayed quota. Contact before the quota is met shall advance progress but shall not end the level.

## 7. Hazards and Obstacles

- **FR-7.1 — Hazard breadth:** At least two distinct hazard or obstacle types shall appear across the campaign, in addition to ordinary solid terrain.
- **FR-7.2 — Terrain gaps:** Bridge-focused levels shall include gaps or unsupported spans that cannot be crossed through ordinary terrain and require a connected horizontal structure.
- **FR-7.3 — Wind:** Levels containing wind shall visibly identify the wind zone or gust direction. Wind shall apply directional force to blobs and structures within its influence, causing observable displacement or sway and making reinforcement or aerodynamic/lightweight construction relevant.
- **FR-7.4 — Spikes:** Contact between a blob and an active spike hazard shall destroy or detach that blob, affect the remaining structure through physics, and produce visible destruction particles or equivalent authored effects.
- **FR-7.5 — Fire and burnable obstacles:** If fire is used, it shall visibly ignite flammable goo. Burning flammable goo shall be able to destroy designated burnable obstacles with a visible burn/destruction sequence, without making ordinary goo perform the same demolition function.
- **FR-7.6 — Hazard legibility:** Each hazard and affected obstacle shall have authored art and visual behavior that distinguish its danger and active area from safe terrain and the background.

## 8. Campaign and Level Design

- **FR-8.1 — Layout variation:** Across the 10 or more levels, terrain geometry, start/anchor positions, pipe position, supply composition, quota, and hazards shall vary. Levels shall not be cosmetic copies of one layout.
- **FR-8.2 — Tower challenge:** At least one level shall require building a tall load-bearing structure to reach a pipe above the starting anchors.
- **FR-8.3 — Bridge challenge:** At least one level shall require a horizontal bridge across a terrain gap to reach the pipe.
- **FR-8.4 — Lift challenge:** At least one level shall require a lightweight lifted structure using balloon goo rather than a conventional heavy stack.
- **FR-8.5 — Demolition challenge:** At least one level shall require igniting flammable goo to remove a burnable obstacle and gain access to the pipe.
- **FR-8.6 — Reinforcement challenge:** At least one level shall use wind, loading, or span length to require reinforcement or strategic use of rigid goo; an unreinforced basic vertical chain shall be insufficient or unreliable.
- **FR-8.7 — Escalation:** Early levels shall introduce basic attachment, flexible bonds, and tower construction with comparatively simple terrain. Later levels shall combine longer spans, wind, spikes, specialized goo, and/or demolition to create escalating structural demands.
- **FR-8.8 — Required-tool availability:** Every level shall provide enough blobs and all goo types necessary for at least one valid solution. Hazards, quotas, or geometry shall not make completion impossible when the intended strategy is executed.

## 9. Visual and Animation Direction

- **FR-9.1 — Art direction:** Backgrounds, terrain, goo creatures, bonds, hazards, pipe, effects, and UI shall share a whimsical organic visual language using soft colors, playful forms, and consistent detailing.
- **FR-9.2 — Authored assets:** Core gameplay and presentation shall use real illustrated, painted, or pixel-art assets. Goo shall not be represented as plain circles; terrain shall not be flat untextured fills; and the experience shall not be built entirely from programmatic shapes or default controls.
- **FR-9.3 — Goo personality:** Goo creatures shall have visible faces or expressions and animated idle behavior. They shall react visually to dragging, placement, bond stress, danger/destruction, and pipe collection where applicable.
- **FR-9.4 — Environment detail:** Terrain shall have textured surfaces appropriate to its world theme. The goal pipe shall include recognizable mechanical details beyond a plain target shape.
- **FR-9.5 — Physics polish:** Bonds shall visibly stretch and wobble, structures shall visibly sway under weight and disturbances, and stressed blobs shall deform consistently with applied force.
- **FR-9.6 — Effects:** Pipe collection shall have a suction effect; spike destruction, bond snapping, ignition, and obstacle destruction shall each have visible impact feedback such as particles, fragments, flashes, smoke, or animated deformation.
- **FR-9.7 — Transitions:** Transitions among title, level select, gameplay, and results shall be animated rather than abrupt scene swaps.

## 10. Boundary and State Rules

- **FR-10.1 — Single-count events:** A blob may increment collection progress only once, even if its body overlaps the pipe for multiple physics frames.
- **FR-10.2 — Supply lower bound:** Remaining supply counts shall never become negative.
- **FR-10.3 — Post-success input:** Once completion begins, further placement, hazard, or collection events shall not alter the saved-blob result or trigger a second completion.
- **FR-10.4 — Lost structures:** Blobs or fragments that leave the playable bounds shall be safely removed or marked unavailable without causing a fatal error or leaving an interactable invisible body.
- **FR-10.5 — Restart:** Gameplay shall provide a clear way to restart the current level. Restarting shall restore its initial terrain, hazards, anchors, supply, quota progress, structure state, and saved-blob tracking.

# Acceptance Criteria

The implementation is accepted when all of the following observable checks pass:

- **AC-1 (BUILD, FR-1.1):** Running `godot --headless --path /workspace/game --quit-after 5` finishes with exit code 0 and no fatal errors.
- **AC-2 (M1, FR-2.4, FR-3.1–FR-3.6):** In a playable level, a tester drags a blob from a finite supply, sees a valid attachment preview, releases near existing nodes, and observes the authored goo character join the structure with automatically created visible bonds. Releasing at an invalid location neither consumes supply nor creates a blob.
- **AC-3 (M2, FR-4.1–FR-4.6, FR-9.5):** A newly extended structure visibly sways under gravity, its flexible bonds stretch, and it settles over time. Adding sufficient load makes a configured bond visibly snap and the remaining bodies continue simulating.
- **AC-4 (M3, FR-6.1–FR-6.5):** Every tested level shows a goal pipe and quota. Each goo entering the goal is sucked in with visible feedback and increments progress once; the level transitions to results only when the quota is met.
- **AC-5 (M4, FR-3.1, FR-3.7, FR-6.5):** Supply is finite and prevents placement at zero. Completing a level records the unused supply as blobs saved and displays that value on the results screen.
- **AC-6 (D1, FR-5.1–FR-5.7):** Four goo types have distinct authored character assets and visibly different behavior. Standard goo is flexible, rigid goo deforms less under comparable load, balloon goo demonstrates lift, and flammable goo performs fire-enabled demolition.
- **AC-7 (D2, FR-1.3–FR-1.5, FR-8.1, FR-9.1–FR-9.4):** Level select exposes at least 10 playable levels in multiple named or visually grouped worlds. Inspection confirms meaningful differences in layouts, pipe positions, hazards, supplies, and world art rather than identical scenes with only labels or color changes.
- **AC-8 (D3, FR-7.1–FR-7.6):** At least two distinct hazards/obstacles appear across levels and materially affect play. Examples include wind pushing the structure, spikes destroying blobs with effects, gaps demanding bridges, and fire enabling flammable goo to clear burnable obstacles.
- **AC-9 (D4, FR-8.2–FR-8.7):** Campaign levels demonstrably call for different strategies, including a tall tower and a horizontal bridge, plus specialized lift, demolition, or rigid reinforcement where the corresponding goo/hazard is used. The entire campaign cannot be solved by repeating an unchanged vertical stack.
- **AC-10 (V1, FR-2.1, FR-2.3, FR-9.1–FR-9.4):** At 1280×720, blobs, bonds, attachment points, textured terrain, detailed goal pipe, and hazards are simultaneously readable and use cohesive authored visuals rather than raw shapes.
- **AC-11 (V2, FR-2.2–FR-2.4):** During every level, the HUD visibly identifies the level, lists remaining supply by type, and shows collected progress toward quota. Dragging displays prospective placement and connections before release.
- **AC-12 (V3, FR-1.2–FR-1.6, FR-9.7):** A tester can navigate through an animated-goo title screen, styled world-grouped level select, gameplay, and styled completion screen. Completion reports blobs saved and offers the next level.
- **AC-13 (A1, FR-2.5, FR-9.1–FR-9.2):** All screens and gameplay elements follow one whimsical-organic art direction with soft colors, playful shapes, authored assets, and styled UI; default controls, plain fills, and untextured geometry do not define the presentation.
- **AC-14 (A2, FR-3.6, FR-6.1, FR-9.2–FR-9.5):** Goo use illustrated character designs with faces, idle/reaction animation, and visible stress deformation; terrain is textured and the pipe has mechanical detail.
- **AC-15 (A3, FR-6.4, FR-7.4–FR-7.5, FR-9.5–FR-9.7):** Physics and state changes are animated: bonds wobble and stretch, structures sway, pipe collection visibly sucks goo inward, destructive hazards emit authored effects, and scene changes use transitions.
- **AC-16 (FR-8.8, FR-10.1–FR-10.5):** Each level is completable with its provided supply; collection cannot double-count; counters do not become negative; completion cannot trigger twice; out-of-bounds bodies are handled safely; and restart restores the exact initial level state.
