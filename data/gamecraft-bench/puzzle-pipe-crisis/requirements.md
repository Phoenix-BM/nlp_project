# Overview

Pipe Crisis is a complete, playable 2D pipe-routing puzzle game built in Godot 4. The player assembles and rotates directional pipe pieces on a facility grid, under a visible time limit, to carry multiple kinds of colored fluid from sources to color-matched drains. Once flow starts, the game visibly simulates fluid through valid connections and resolves the level as either a completed routing system or a plumbing emergency caused by overflow, corrosion, or contamination.

The game shall be presented as a polished vertical slice rather than a prototype. It shall include a title screen, level selection, a campaign of at least 15 levels, gameplay and HUD screens, success and failure results, progression, authored industrial-plumbing artwork, animations, and replay navigation. The project shall be runnable as a Godot 4 project at `/workspace/game/`.

## Game Purpose

The player goal is to connect every active fluid source to a drain of the same color before or during fluid flow without allowing a dead end, invalid connection, incompatible-pipe failure, or cross-fluid contamination. Play combines advance planning with rapid correction: the player consumes upcoming pipe pieces, chooses their placement and orientation, may start flow early, and then watches the constructed network operate.

The campaign shall teach and combine mechanics in a deliberate progression:

- Early levels introduce a single source and drain, straight and corner pipes, placement, rotation, the countdown, and basic flow.
- Subsequent levels introduce simultaneous color-matched routes, obstacles, and parallel planning.
- Mid-game levels introduce crossing routes, cross junctions, reservoir tanks, acid-resistant pipes, and behaviorally distinct fluids.
- Late levels combine multiple sources, obstacles, special pieces, restricted planning time, and complex layouts.

# Functional Requirements

## 1. Application Flow and Campaign

1. The game shall open on a styled title screen containing the game title, industrial pipe imagery, pressure-gauge motifs, and navigation to start or continue play. [V3, A1]
2. A styled level-select screen shall expose at least 15 playable levels grouped across visually distinguishable themed facilities. A level entry shall identify its level number or name and whether it is locked, available, or completed. [D2, V3]
3. Completing a level shall unlock the next intended campaign level and return the player to either a completion screen or level-select navigation. Campaign progression shall persist for the current game session at minimum. [D2, V3]
4. The game shall provide a completion screen showing the completed level, completion time, and routing efficiency rating, with controls to continue to the next level, replay, or return to level select. [V3]
5. The game shall provide a failure screen that states the failure class—overflow, contamination, or pipe incompatibility—and visually identifies the grid location at which it occurred. It shall offer retry and level-select controls. [M4, V3]
6. Screen navigation and level transitions shall use deliberate animated transitions rather than instantaneous scene replacement. [A3]

## 2. Level Board and Readability

1. Each level shall display a bounded orthogonal grid containing empty buildable cells and a configured arrangement of sources, matching drains, obstacles, terrain restrictions, and any pre-placed pipes. [D2, D4, V1]
2. At a 1280×720 viewport, empty cells, occupied cells, pipes, pipe openings, sources, drains, obstacles, and flowing fluid shall remain visually distinguishable without relying only on text. [V1]
3. Every pipe sprite shall clearly show its open sides and orientation. Adjacent pipes connect only where both pieces have openings facing one another across their shared edge. [M1, M2, V1]
4. Sources and drains shall be mechanically detailed objects, such as tanks, valves, fittings, or gauges, and shall communicate fluid color through both colored fluid treatment and distinct authored detailing. [M3, A2]
5. The campaign shall use at least two obstacle or terrain types across its levels. Supported types may include immovable solid blocks, non-buildable restricted cells, or pre-placed pipes that cannot be moved. Each used type shall have distinct authored artwork and an unambiguous gameplay state. [D4]
6. Players shall not be able to place an ordinary pipe on a source, drain, obstacle, restricted cell, or occupied cell. Attempts shall leave the board and queue unchanged and provide visible invalid-placement feedback. [M1, D4]

## 3. Pipe Queue, Placement, and Rotation

1. During the planning phase, the HUD shall show an ordered queue or inventory of available pipe pieces, including the currently selected or next piece and upcoming pieces. [M1, V2]
2. The available basic pipe set shall include straight, corner, T-junction, and cross pieces, each with directional openings corresponding to its sprite. [M1]
3. The player shall be able to select a pipe from the displayed queue or inventory and click an empty buildable grid cell to place it. A placed queue piece shall be consumed according to the displayed queue ordering. [M1]
4. The player shall be able to rotate the selected piece before placement and rotate a placed, player-controlled pipe afterward while pipe editing remains allowed. Each rotation shall advance by 90 degrees and update both its sprite and connection directions. [M1]
5. Placement shall snap the pipe to the target cell and play authored placement feedback. Rotation shall play a brief mechanical turn animation or equivalent authored feedback. [A3]
6. Pre-placed locked pipes, when used, shall visually indicate that they cannot be moved or rotated and shall reject editing input without changing state. [D4]
7. The pipe queue for each level shall contain enough deliberately configured pieces to make the intended solution possible; scarcity or ordering may form part of the puzzle but shall not make the level unsolvable at start. [M1, D2]

## 4. Planning Timer and Flow Start

1. Each level shall begin in a planning phase with a visible countdown timer that decreases toward automatic flow start. [M4, V2]
2. Each level shall define a finite planning duration. Later levels shall generally use tighter timing and/or more complex routing demands than introductory levels. [M4, D2]
3. The player shall have a clearly labeled control to start fluid flow before the countdown reaches zero. Activating it shall immediately enter the flow phase. [M4]
4. When the countdown reaches zero, the game shall automatically enter the flow phase. The timer and audiovisual pressure feedback shall make the impending transition perceptible. [M4, A1]
5. Flow start shall be a single state transition: repeated activation shall not restart flow, duplicate fluid, or reset progress.

## 5. Fluid Simulation and Network Rules

1. Every active source shall emit its configured fluid when the flow phase starts. Fluid shall advance progressively from cell to cell only through mutually connected pipe openings. [M2]
2. Visible fluid shall travel through the interior of pipe artwork in its actual direction of motion. Animated filling, directional highlights, bubbles, particles, or equivalent authored effects shall make progress and direction observable. [M2, V2, A2, A3]
3. Fluid reaching a pipe opening that does not connect to a compatible opening, or reaching a dead end before its required drain, shall stop at that location, create an overflow splash or leak effect, and trigger failure. [M2, M4, A3]
4. A drain accepts fluid only when its color matches the source fluid color. Fluid entering a differently colored drain shall trigger contamination failure. [M3]
5. If two differently colored fluids enter the same ordinary pipe channel or shared junction space, the game shall trigger contamination failure at the mixing location. Color therefore has a gameplay effect and is not merely decorative. [M3]
6. A cross junction shall contain two isolated channels: north connects only to south and east connects only to west. Different fluids may traverse those channels simultaneously without mixing; turning inside a cross junction shall not be allowed. [D3]
7. A level succeeds only after every active source has delivered its fluid to its corresponding same-colored drain and no unresolved failure has occurred. [M2, M3]
8. On success or failure, simulation outcome shall resolve once; later fluid updates shall not replace the result or trigger duplicate result screens.

## 6. Fluid Types and Pipe Compatibility

1. The game shall include at least three behaviorally distinct fluid types, represented with different authored visual treatments rather than color swaps or labels alone. [D1]
2. The required fluid set shall include:

   - Standard fluid: uses ordinary pipe behavior and the baseline flow speed.
   - Corrosive acid: damages ordinary pipes while occupying or traversing them; an ordinary pipe shall visibly degrade and fail after a level-defined exposure interval unless the acid exits first. Acid-resistant pipes shall carry acid without degradation.
   - Pressurized steam: advances faster than standard fluid, reducing the time available for post-flow observation or correction and requiring routes to be ready sooner.

   These behaviors shall be introduced in playable levels and shall require different routing or pipe-selection strategies. [D1]
3. Fluid colors and fluid types are separate properties: matching is based on source/drain color, while type determines flow behavior and pipe compatibility. The HUD shall make both properties identifiable for each active source. [M3, D1, V2]
4. Acid-caused pipe rupture shall be treated as an incompatibility/overflow failure and shall identify the ruptured cell on the failure screen. [D1, V3]

## 7. Special Pipe Types

1. At least three special functional pieces shall be playable and shall use authored sprites visibly different from basic pipes: cross junctions, reservoir tanks, and acid-resistant pipes. [D3]
2. Cross junction behavior shall follow the isolated-channel rules in Section 5 and shall be used in levels whose routes must cross. [D2, D3]
3. A reservoir tank shall accept connected incoming fluid, hold it for a clearly defined delay, display its fill/hold state, and then release it through its connected outlet. This buffer shall buy time relative to an otherwise identical unbuffered route. [D3]
4. Acid-resistant straight and/or turning pipe variants shall connect according to their visible openings and shall be immune to corrosive-acid degradation. Ordinary fluid may also traverse them. [D1, D3]
5. The queue or inventory shall communicate each special piece's identity, orientation, and remaining availability without requiring the player to infer it from text alone. [V1, V2, A2]

## 8. HUD, Feedback, and Scoring

1. The gameplay HUD shall continuously show current facility and level identity, planning countdown or flow status, pipe queue/inventory, and a legend associating active fluid colors and types with their matching sources and drains. [V2]
2. Once flow begins, the HUD and board shall expose fluid progress through visible pipe filling and drain-fill feedback. [V2]
3. Successful drain delivery shall produce a clear mechanical fill/activation animation and shall distinguish a completed drain from one still awaiting fluid. [M2, A2, A3]
4. Routing efficiency shall be calculated by a deterministic game-defined rule based on route construction, such as placed-pipe count relative to a stored par value. The completion screen shall display the resulting numeric, percentage, grade, or star rating consistently across levels. [V3]
5. Completion time shall measure elapsed time from level start to successful delivery and shall be displayed on the completion screen. [V3]
6. Overflow, contamination, corrosive rupture, valid placement, invalid placement, rotation, flow start, drain fill, success, and failure shall each produce distinct visual feedback; major events shall also have distinct audio cues when audio is enabled. [M2, M3, A3]

## 9. Content and Difficulty

1. The campaign shall contain at least 15 individually selectable and completable levels. Fewer than 15 does not satisfy the content requirement. [D2]
2. Across the campaign, level configurations shall include all of the following: single-source routing, multiple simultaneous sources, parallel color-separated routing, crossing routes requiring cross junctions, obstacle-driven detours, reservoirs, acid and acid-resistant routing, and faster steam flow. [D1, D2, D3, D4]
3. Themed facilities shall differ through authored background, tile, obstacle, and/or machinery art while retaining the same readable interaction language. [D2, A1]
4. Difficulty escalation shall be observable through increased source count, route interaction, obstacle density, special-piece decisions, queue constraints, and/or reduced planning duration; it shall not rely only on changing labels or colors. [D2]
5. Every shipped level shall have at least one valid solution under its initial layout, queue contents, timer, fluid behavior, and special-piece rules.

## 10. Visual and Presentation Requirements

1. The entire game shall use a coherent industrial-plumbing visual direction covering backgrounds, grid tiles, metallic pipes, valves, gauges, sources, drains, fluids, obstacles, buttons, panels, and transitions. [A1]
2. Core gameplay objects and UI shall use authored illustrated, pixel-art, or textured assets. Raw default Godot controls, unstyled rectangles, plain geometric pipe lines, and solid-color fluid fills shall not be the final presentation. [M1, M2, M3, M4, D1, D2, D3, D4, V1, V2, V3, A1, A2, A3]
3. Pipe sprites shall include visible joints, openings, outlines, and material texture. Special pieces shall retain the shared pipe language while remaining distinguishable by silhouette and mechanical detail. [A2]
4. Fluid types shall have visually authored differences such as texture, bubbles, vapor, glow, viscosity, particles, or animation pattern in addition to their route color. [D1, A2]
5. Overflow shall animate as a splash, leak, vapor burst, or corrosive rupture appropriate to the fluid. Fluid filling, pipe placement, rotation, drain activation, results appearance, and screen transitions shall be visibly animated rather than represented only by instantaneous state changes. [A2, A3]

## 11. Input and State Safety

1. All essential actions—menu navigation, level selection, pipe selection, placement, rotation, early flow, retry, and continue—shall be operable with mouse input. Equivalent keyboard input may additionally be supported.
2. Input shall only invoke actions valid for the current screen and phase. Menu input shall not edit the board, and result-screen input shall not continue the prior simulation.
3. Restarting a level shall restore its original grid, timer, queue, sources, drains, obstacles, fluid states, score state, and outcome state.
4. Returning to level select and reopening a level shall not retain partially placed pipes or active simulation state from the abandoned attempt.

# Acceptance Criteria

1. **Build and launch:** Running `godot --headless --path /workspace/game --quit-after 5` exits with code 0 and no fatal errors. [BUILD]
2. **Placement and rotation:** In a playable level, a tester can select a queued straight, corner, T-junction, or cross pipe, place it on an empty buildable cell, rotate it in 90-degree steps before or after placement, and see its openings and connections update. Invalid and occupied cells reject placement without consuming the piece. [M1]
3. **Countdown and early start:** A visible countdown decreases during planning and automatically starts flow at zero; activating the early-flow control starts it before zero. An incomplete route overflows and opens a failure screen with a retry control. [M4]
4. **Connected flow:** On a correctly connected route, fluid visibly and progressively travels from a source through matching directional openings to its drain. Breaking one connection produces a visible leak at the first invalid boundary and fails the level. [M2]
5. **Color enforcement:** A level presents at least two differently colored fluids. Same-colored source-to-drain routes are accepted, a mismatched drain is rejected, and two colors entering one ordinary channel produce contamination failure at the mixing cell. [M3]
6. **Isolated crossing:** Two different colors can simultaneously cross via the perpendicular isolated channels of a cross junction without contamination; routing both into an ordinary shared junction contaminates the system. [D3]
7. **Distinct fluid behavior:** Standard fluid travels at baseline speed, steam visibly travels faster, and acid visibly degrades and eventually ruptures an ordinary pipe but does not degrade an acid-resistant pipe. The three types have more than color-only visual differences. [D1]
8. **Reservoir behavior:** Fluid entering a reservoir visibly accumulates, remains buffered for its configured delay, then exits through the outlet; its downstream arrival is later than on an equivalent route without a reservoir. [D3]
9. **Obstacle behavior:** Across playable levels, at least two visually distinct obstacle/restriction types alter routing, cannot be overwritten, and include authored art. [D4]
10. **Campaign depth:** Level select exposes at least 15 completable levels across themed facilities. Inspection and play demonstrate progression from single-source basics through multiple sources, crossing paths, special pieces, and obstacle-heavy timed layouts. [D2]
11. **HUD completeness:** At 1280×720, a tester can simultaneously identify the current level, countdown/flow state, available pipe queue, fluid color/type legend, sources, drains, obstacles, pipe openings, and current fluid progress. [V1, V2]
12. **Results and recovery:** Successful delivery of all fluids opens a completion screen containing completion time and a routing-efficiency rating. Overflow, contamination, and acid rupture each open a failure screen naming the cause, identifying its location, and allowing retry. Title, level-select, completion, and failure screens all provide functional styled navigation. [V3]
13. **Art direction:** Title, levels, HUD, and results share an authored industrial visual language with metallic texture, pipe and gauge motifs, mechanically detailed sources/drains, detailed pipe sprites, and fluid-specific effects; final gameplay is not presented solely with default widgets or programmatic shapes. [A1, A2]
14. **Animation polish:** Placement snaps with feedback, rotation visibly turns, fluids progressively fill pipes with directional motion, overflow produces a fluid-appropriate effect, drains activate on fill, and screen/level transitions animate smoothly. [A3]
15. **Reliable reset:** After any success or failure, retry restores the exact initial level state, and completing or abandoning one level does not leak timer, fluid, pipe, or outcome state into another.
