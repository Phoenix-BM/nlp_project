# Overview

Lemming Factory is a complete 2D real-time creature-guiding puzzle game built in Godot 4. The player indirectly guides autonomous factory workers from an entrance hatch to an exit door by assigning limited jobs that alter worker behavior or the traversable terrain. The finished game shall be a polished vertical slice with a title screen, tiered campaign, playable levels, pause and release-rate controls, success and failure results, and a coherent factory-industrial presentation.

The game shall run at a target presentation size of 1280×720. Terrain, workers, assigned jobs, hazards, the entrance, the exit, and HUD information shall remain distinguishable at that size.

## Game Purpose

The player's goal in each level is to save at least the displayed quota of workers by routing them to the exit before hazards and unsafe falls make that quota impossible. The player cannot directly move workers. Instead, the player must plan around autonomous movement, limited job supplies, destructible and constructible terrain, a configurable worker release rate, and time pressure. Early levels shall teach jobs individually; later levels shall require combinations of jobs and more complex navigation.

# Functional Requirements

## Application Flow and Navigation

- On launch, the game shall show a styled title screen rather than entering gameplay immediately. It shall establish the factory theme with marching worker silhouettes and provide a clear control to begin. [V3]
- Beginning the game shall lead to a styled level-select screen. The campaign shall contain at least 12 selectable levels grouped into named or visibly separated difficulty tiers. [D2, V3]
- Each level shall have a distinct combination of terrain layout, hazard placement, entrance position, exit position, quota, and job inventory. Across the campaign, levels shall require different job combinations rather than repeating one solution pattern. [D2, D4]
- Early campaign levels shall introduce individual jobs through layouts solvable with the job being taught. Later tiers shall combine jobs, introduce new terrain or hazards, and include climber-based vertical navigation plus floater- or bomber-based challenges. [D1, D2]
- Completing or failing a level shall open a styled results screen. It shall identify success or failure, show the saved percentage and a star rating, and provide a retry control. A successful result shall also provide navigation to the next challenge. [M4, V3]
- Screen changes between the title, level select, gameplay, and results shall use smooth visible transitions rather than instantaneous unstyled scene changes. [A3]

## Level Setup and HUD

- Before workers are released, the gameplay view shall visibly contain the terrain, hazards, entrance hatch, exit door, and persistent HUD. [V1, V2]
- The HUD shall continuously display the current level identity, number saved and required quota, number of workers currently alive, the release-rate setting/control, and every available job with its remaining count. [V2]
- The toolbar shall provide selectable job controls with authored icons or illustrations and readable remaining counts. A job with zero remaining uses shall not be assignable. [D4, V2]
- Job inventories shall be finite and configured per level. Inventory distributions shall vary materially between levels; a level may omit a job entirely, such as providing diggers but no builders, to enforce its intended strategy. [D4]
- The player shall be able to increase and decrease the worker release rate through the visible HUD control. The selected rate shall govern the interval between subsequent workers emerging from the hatch. [M1, V2]
- The player shall be able to pause and resume gameplay. While paused, worker spawning, movement, job actions, hazards, and level-state progression shall stop, while the level and HUD remain visible for planning. [V3]

## Autonomous Worker Behavior

- At level start, the entrance hatch shall visibly open and release the configured worker population one worker at a time at the current release rate. [M1]
- A worker not performing a stationary or terrain-changing job shall walk autonomously in its current horizontal direction without continuous player input. [M1]
- A walking worker shall reverse direction when ordinary terrain or an active blocker prevents forward movement. [M1, M2]
- A worker reaching an unsupported edge shall fall under gravity. After a survivable landing, it shall resume autonomous marching. An unsafe fall shall trigger the fall-damage death behavior. [M1, D3]
- Workers shall walk into hazards unless their route or abilities prevent it. The player shall have no direct movement control over an individual worker. [M1]
- A worker reaching the exit door shall be removed from active play, increment the saved count exactly once, and update the alive/progress display. [M4, V2]

## Job Selection and Assignment

- The player shall assign a job by selecting it from the toolbar and clicking an eligible worker. Assignment shall consume one use from that job's current-level inventory and immediately update its displayed count. [M2, D4]
- An assignment shall be rejected without consuming inventory when the selected job has no remaining uses or the target worker cannot accept the assignment in its current state. [D4]
- A successful assignment shall immediately and visibly change the target worker's behavior and visual state. Workers performing different jobs shall have distinct authored sprites or illustrated elements and job-specific animation, not merely text labels, geometric primitives, or color swaps. [M2, D1, V1, A2]
- At least the following five distinct jobs shall be implemented: Digger, Builder, Blocker, Climber, and either Floater or Bomber. Implementing both Floater and Bomber is permitted. [D1]
- **Digger:** The worker shall carve a downward passage through destructible terrain, visibly removing terrain tiles as it descends. Removed terrain shall remain absent for the rest of the attempt and affect every worker's path. Digging shall show a digging animation and debris particles. [M2, M3, A2, A3]
- **Builder:** The worker shall place a finite rising diagonal sequence of solid stair tiles in its facing direction. Each tile shall appear with a building animation or placement effect, remain for the rest of the attempt, and become walkable/collidable terrain for every worker. [M2, M3, A2, A3]
- **Blocker:** The worker shall stop and hold a distinct blocking pose. Other workers shall treat it as an impassable wall and reverse direction on contact. [M2, D1, A2]
- **Climber:** The assigned worker shall scale vertical terrain surfaces instead of reversing at them, then resume ordinary marching after reaching a traversable upper edge. [D1]
- **Floater, if selected as the fifth job:** The assigned worker shall descend safely during otherwise lethal falls and resume marching after landing. [D1]
- **Bomber, if selected as the fifth job:** The assigned worker shall perform a visibly communicated detonation that removes terrain in a local area. The removed terrain shall persist and affect subsequent pathing. [D1]

## Terrain and Hazards

- Levels shall use collidable, textured terrain tiles with clearly readable boundaries. Terrain removed by diggers or bombers and terrain added by builders shall update collision/pathing during play and persist until the attempt ends. [M3, V1, A2]
- Across the campaign, at least three visually and mechanically distinct hazard types shall appear, covering: open pits or voids; liquid pools such as water or lava; mechanical traps such as saws or crushers; and height-based fall damage. [D3]
- Contact with lethal liquid or an active mechanical trap, entering an unrecoverable pit, or landing after a fall above the safe-fall limit shall kill an unprotected worker and decrement the alive population. [D3, M4]
- Saws, crushers, liquids, pits, and unsafe falls shall be recognizable before contact through distinct authored art and, where applicable, motion. Hazard activation and worker death shall produce visible reaction animation/effects rather than an unexplained disappearance. [V1, A2, A3]

## Level Outcomes and State

- Every level shall define a total worker count and a save quota no greater than that total. The quota shall be shown during gameplay. [M4, V2]
- The level shall succeed as soon as the saved count reaches the quota. [M4]
- The level shall fail as soon as the quota becomes mathematically unreachable: `saved workers + all workers that could still reach the exit < quota`. Workers that have died cannot contribute to the remaining possible total. [M4]
- Once success or failure is resolved, the attempt shall not resolve a second time, and its results shall reflect the final saved count used by the outcome. [M4]
- Retry shall restore the level's initial terrain, constructed/destroyed terrain, worker population, job supplies, release state, saved count, hazards, and entrance/exit state. [M3, M4, D4]
- Saved percentage shall be calculated from saved workers divided by the level's total worker population and displayed on the results screen. The star rating shall be derived consistently from level performance; its thresholds shall be visible or applied consistently across retries. [V3]

## Visual and Audio-Visual Presentation

- The game shall use a coherent factory-industrial visual direction across backgrounds, textured terrain, workers, hazards, menus, and HUD, with mechanical detailing and a warm industrial palette. Raw default Godot controls, unthemed rectangles, and flat solid-color placeholder geometry shall not be used as the final presentation. [A1]
- The title, level-select, HUD, toolbar, pause presentation, and results screen shall use themed panels, typography, controls, and authored visual assets consistent with the world art. [V2, V3, A1]
- Workers shall be animated characters with, at minimum, a walk cycle, digging motion, building motion, blocking pose, and death reaction. Additional implemented jobs shall have visually distinct states appropriate to their behavior. [A2]
- Terrain shall use authored textured tiles, and mechanical hazards shall include recognizable mechanical detail. Entrance and exit art shall be visually distinct from terrain and from each other. [V1, A1, A2]
- Digging shall emit debris, building shall visibly place stair tiles, hazard/death events shall show reaction effects, and major level transitions shall animate smoothly. [A3]

# Acceptance Criteria

1. **Build and launch:** Running `godot --headless --path /workspace/game --quit-after 5` exits with code 0 and produces no fatal errors. [BUILD]
2. **Autonomous stream:** In a playable level, the hatch opens and multiple workers emerge at intervals determined by the adjustable release rate. Without player commands, they walk, reverse at obstructions, fall at ledges, survive safe landings, and continue marching. They cannot be dragged or steered directly. [M1]
3. **Core job interaction:** Selecting Digger, Builder, or Blocker and clicking an eligible worker consumes one corresponding toolbar use and immediately causes, respectively, downward excavation, a rising diagonal staircase, or a stationary impassable blocker that redirects other workers. [M2, D4]
4. **Persistent terrain:** A passage dug through terrain remains open and a staircase built during the attempt remains solid; later workers collide with and route through both modifications correctly. [M3]
5. **Five distinct jobs:** Digger, Builder, Blocker, Climber, and at least one of Floater or Bomber are usable, behave uniquely, and are distinguishable through authored job visuals and animation. [D1]
6. **Campaign depth:** Level select exposes at least 12 levels grouped into difficulty tiers. Inspection and play demonstrate differing terrain, hazards, entrance/exit locations, quotas, inventories, and required job combinations. [D2, D4]
7. **Hazard variety:** Across the campaign, the player encounters at least three distinct hazard types and the content collectively includes pits/voids, liquid pools, mechanical traps, and lethal unsafe falls. Hazard contact or unsafe landing produces the applicable animated death response and updates the alive count. [D3, A3]
8. **Outcome enforcement:** Reaching the displayed quota triggers success. Losing enough workers that the quota can no longer be reached triggers failure. Both outcomes show results with saved percentage, star rating, and retry; success also provides the next-level route. [M4, V3]
9. **HUD and planning controls:** Throughout gameplay, the HUD visibly and legibly shows level identity, all job counts, saved versus quota, alive workers, and release-rate control. Pause freezes simulation while preserving the planning view, and resume continues it. [V2, V3]
10. **Readability at 1280×720:** A player can visually distinguish terrain boundaries, entrance, exit, each hazard family, ordinary workers, and assigned-job workers without relying solely on labels or color changes. [V1]
11. **Authored presentation:** The playable game uses a consistent warm factory-industrial art direction, authored sprites or illustrations, textured terrain, styled UI, animated workers and hazards, action effects, and smooth transitions; no required feature is presented solely with default widgets, raw shapes, or flat placeholder fills. [M1, M2, M3, M4, D1, D2, D3, D4, V1, V2, V3, A1, A2, A3]
12. **Retry integrity:** After terrain modification, job use, worker deaths, or completion, retrying produces a clean attempt matching the level's initial configuration with no state carried over. [M3, M4, D4]
