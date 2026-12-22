# Overview

Racing Rocket Trials is a complete, polished 2D physics motorcycle obstacle-course micro-game built in Godot 4. The game shall provide at least 20 hand-crafted levels spanning four difficulty tiers and connect its title screen, progression interface, gameplay, crash recovery, scoring, and unlock systems into one uninterrupted game loop.

The presentation shall use a coherent grungy industrial visual language. The motorcycle, rider, terrain, obstacles, backgrounds, and interface shall use authored illustrated or sprite assets rather than default Godot styling, untextured primitives, solid-color placeholder geometry, or text-only stand-ins.

## Game Purpose

The player must guide a motorcycle from the start of each obstacle course to its finish by precisely controlling rear-wheel power, braking, and the rider's body lean. Courses test control over the motorcycle's speed, center of gravity, climbing ability, and landing angle. The player is encouraged to replay levels to improve completion time, reduce faults, earn better medals, and obtain Flawless stars.

# Functional Requirements

## 1. Application and Game Flow

- **FR-1.1 (V3):** The complete navigable flow shall be: Title Screen -> Level Select -> Active Level -> Level Complete -> Medal Award -> Level Select. During an active level, a crash shall enter a ragdoll sequence and then respawn the player at the latest activated checkpoint without restarting the application or level timer.
- **FR-1.2 (V3):** Every screen and transition in the game loop shall be reachable through visible, functional controls. Completing a level shall record the result, evaluate unlocks, and allow the player to return to the updated Level Select screen.
- **FR-1.3 (A4):** Screen changes shall use a smooth multi-frame fade or wipe; screens shall not change through a single-frame hard cut.
- **FR-1.4 (BUILD):** The Godot 4 project shall launch successfully from `/workspace/game/` using `godot --headless --path /workspace/game --quit-after 5`, exit with status 0, and produce no fatal errors.

## 2. Title Screen

- **FR-2.1 (A1):** On launch, the game shall display a title screen rather than entering gameplay directly.
- **FR-2.2 (A1):** The title screen shall show the name **Racing Rocket Trials** in a bold stencil-style or comparably industrial themed font.
- **FR-2.3 (A1):** The title background shall be an authored grungy industrial scene and shall include a motorcycle silhouette in a wheelie pose or an illustrated obstacle-course composition. It shall not be the default Godot background or a plain solid-color fill.
- **FR-2.4 (A1, V3):** The title screen shall include interactive **Play** and **Level Select** controls. Activating either control shall transition to Level Select; Play may focus the first currently playable level, but shall not bypass Level Select.

## 3. Level Select, Progress, and Unlocking

- **FR-3.1 (D1, D4):** Level Select shall present a grid containing every available level. The game shall contain at least 20 distinct hand-crafted levels divided among exactly four named tiers: **Easy**, **Medium**, **Hard**, and **Extreme**.
- **FR-3.2 (D4):** Each level entry shall show a small visual preview, tier and level identity, locked/unlocked state, best medal, best completion time, best or lowest fault count, and whether its Flawless star has been earned. An uncompleted level shall visibly distinguish unavailable result fields from recorded results.
- **FR-3.3 (D4):** Level Select shall display the player's total earned medals and total earned Flawless stars so overall progress and levels needing improvement are apparent.
- **FR-3.4 (D1):** Levels shall unlock sequentially within each tier. Initially available levels shall be sufficient to begin play; completing an unlocked level shall unlock the next level in that tier, subject to the tier being unlocked.
- **FR-3.5 (D1):** Medium, Hard, and Extreme shall begin locked and shall unlock when their configured progression requirements are met. Each later tier's rule shall use accumulated medal progress and may additionally require accumulated Flawless stars; the exact requirement shall be displayed before unlock so the player can tell what remains. Unlock thresholds shall be achievable using results available in earlier unlocked content.
- **FR-3.6 (D1, D4):** Saved best results and unlock state shall persist when returning to Level Select and across application restarts. Replaying a level shall retain the best medal, fastest time, lowest fault count, and any previously earned Flawless star; a worse result shall not overwrite a better stored record.
- **FR-3.7 (D1, D3, A2):** Each tier shall use visibly distinct authored background, terrain, and obstacle art rather than only palette swaps or text labels, while all tiers remain within the same grungy industrial art direction.

## 4. Motorcycle Controls and Physics

- **FR-4.1 (M1):** The motorcycle shall be a 2D physics assembly with a frame/body, two independently visible wheels, suspension behavior, and an articulated visible rider body.
- **FR-4.2 (M1):** Holding the **Right Arrow** shall apply throttle by driving the rear wheel and accelerating the motorcycle. Holding the **Left Arrow** shall apply braking force that slows wheel rotation and vehicle travel. Throttle and brake shall have mechanically distinct effects and shall respond to terrain contact and slope.
- **FR-4.3 (M1):** Holding the **Up Arrow** shall lean the rider forward; holding the **Down Arrow** shall lean the rider backward. Lean input shall visibly move the rider and shift the combined center of gravity, measurably changing pitch, climbing behavior, aerial rotation, and landing angle.
- **FR-4.4 (M1, V2):** The motorcycle shall react continuously to gravity, collisions, terrain angle, wheel traction, and momentum. Its frame shall tilt with slopes instead of remaining screen-aligned.
- **FR-4.5 (V2, A4):** Wheel rotation shall correspond continuously to wheel motion. Suspension shall visibly compress and recover over terrain and on landing through physics or smooth multi-frame motion; it shall not snap between states.
- **FR-4.6 (V2, A3):** The motorcycle and rider shall use detailed authored sprites or illustrations. At a glance, both wheels, the motorcycle frame, the rider's body, and individual rider limbs shall be distinguishable, and the current motorcycle angle and lean direction shall be readable from a still frame.

## 5. Courses, Obstacles, and Difficulty

- **FR-5.1 (D2):** Across the level set, the game shall implement at least these eight obstacle or terrain types: ramps, rideable loops, physics-driven seesaws, swinging pendulums, explosive barrels, crumbling platforms, moving platforms, and steep inclines or walls.
- **FR-5.2 (D2, A3):** Every obstacle type shall have distinct authored construction and textures that communicate its behavior. Examples include metal surfaces, wooden breakable structures, and explicit explosive markings; the types shall not be identical primitives differentiated only by color or labels.
- **FR-5.3 (D2):** Obstacle physics shall be behaviorally distinct: ramps launch the motorcycle; loops require momentum and traction; seesaws pivot under weight; pendulums swing and collide; barrels detonate when triggered and exert an impulse; crumbling platforms lose support after contact; moving platforms translate along a defined path while carrying contacting bodies; and steep inclines demand sustained throttle and weight control.
- **FR-5.4 (D2):** Course layouts shall require different techniques, including speed control, momentum building, forward/backward lean, aerial angle correction, timing around moving hazards, and controlled landing. A single unchanged input strategy shall not clear every obstacle type.
- **FR-5.5 (D3):** Easy levels shall introduce controls using gentle slopes, wide platforms, forgiving gaps, and isolated hazards. Medium and Hard levels shall progressively narrow safe surfaces, steepen terrain, enlarge gaps, and combine moving or reactive hazards. Extreme levels shall include near-vertical walls, tiny landing zones, and chained hazards requiring multiple techniques in sequence.
- **FR-5.6 (D1, D3):** Later tiers shall be observably harder in both geometry and hazard combinations, while individual levels within each tier shall generally increase in challenge along their sequential unlock order.

## 6. Checkpoints, Crashes, and Respawning

- **FR-6.1 (M2, M3):** Each level shall contain one or more authored checkpoint flags or markers between its start and finish. Crossing a checkpoint for the first time shall save a safe motorcycle position and orientation for the current attempt.
- **FR-6.2 (M3, A4):** Activating a checkpoint shall produce clear visual multi-frame feedback, such as flag movement, illumination, particles, or a tweened state change, and shall update the HUD checkpoint indicator.
- **FR-6.3 (M2):** A crash shall occur when the rider's body collides with terrain or an obstacle at a damaging angle or impact, or when another clearly unsafe physical state makes continued riding impossible. Ordinary wheel and suspension contact shall not count as a crash.
- **FR-6.4 (M2, V2):** On a crash, the rider shall detach from the motorcycle into a physics-driven articulated ragdoll. Individual limbs shall rotate and collide independently as the body tumbles; the effect shall not be a canned animation or a single rigid sprite.
- **FR-6.5 (M2, A4):** The ragdoll and motorcycle shall remain visibly simulated long enough for a dramatic, darkly comic crash to be perceived. The game shall then smoothly respawn the intact rider and motorcycle at the latest activated checkpoint, or at the level start if none has been activated.
- **FR-6.6 (M2):** Each crash shall increment the current attempt's Fault counter exactly once. Respawning shall preserve the accumulated faults and all activated checkpoint progress for that attempt.
- **FR-6.7 (M3):** The level timer shall continue during the ragdoll and respawn sequence and shall not reset when a checkpoint is reached or a fault occurs.

## 7. Timing, Completion, Medals, and Flawless Stars

- **FR-7.1 (M3):** A level timer shall start when active control of a level attempt begins, count upward continuously, and stop when the motorcycle/rider reaches the finish trigger under valid completion conditions.
- **FR-7.2 (M3):** Every level shall define ordered Gold, Silver, and Bronze completion-time thresholds. A completed run shall receive the highest medal whose threshold its final time satisfies; the completion result shall clearly show the achieved medal and time. Threshold values shall be tuned per level and available to the interface.
- **FR-7.3 (M3):** A completion with exactly zero faults shall additionally award that level's **Flawless** star. A run with one or more faults shall not award a new Flawless star, regardless of its time or medal.
- **FR-7.4 (M3, A4):** Level completion shall display a styled result or medal-award popup containing completion time, fault count, earned medal, and Flawless status. Medal and star reveals shall use smooth multi-frame animation rather than appearing instantaneously.
- **FR-7.5 (D4):** The completion result shall update persistent totals and per-level best records before the player returns to Level Select and before new level or tier unlocks are shown.

## 8. Gameplay HUD and Feedback

- **FR-8.1 (V1):** During active gameplay, a themed HUD shall continuously show elapsed time, current attempt Fault count, and checkpoint progress or latest-checkpoint status.
- **FR-8.2 (V1):** At a 1280x720 viewport, all HUD elements shall be fully visible, non-overlapping, and readable against every tier background. The timer shall be visually prominent and visibly update while running.
- **FR-8.3 (V1, A2, A3):** HUD panels, icons, typography, and controls shall be styled to match the grungy industrial art direction and use authored UI assets or themed widgets rather than default Godot widgets, raw geometric panels, or unstyled labels.
- **FR-8.4 (A4):** Explosive barrels shall produce a smooth multi-frame explosion effect with particles and a corresponding physics impulse. Moving mechanisms, checkpoint feedback, suspension, wheel rotation, rider lean, and ragdoll motion shall remain continuous without single-frame state snapping.

## 9. Visual and Presentation Standards

- **FR-9.1 (A2):** All visible screens and objects—including the motorcycle, rider, terrain, obstacles, backgrounds, previews, UI panels, icons, and result presentation—shall share consistent proportions, rendering treatment, outline/detail language, and a grungy industrial palette.
- **FR-9.2 (A3):** Terrain shall use visible authored surface textures. Metal, wood, explosive containers, and other materials shall be visually distinguishable through texture and illustration, not merely solid-color fills.
- **FR-9.3 (A2, A3):** No player-facing screen shall contain default Godot grey, default controls, unthemed placeholder shapes, or unrelated assets whose style conflicts with the rest of the game.

# Acceptance Criteria

## Build and End-to-End Operation

- **AC-1 (BUILD):** Running `godot --headless --path /workspace/game --quit-after 5` launches the project, produces no fatal errors, exits successfully, and initially presents the title-screen scene in normal graphical execution.
- **AC-2 (V3):** In one uninterrupted session, a tester can use the title screen to enter Level Select, choose an unlocked level, ride, activate a checkpoint, crash and ragdoll, respawn at that checkpoint with one additional fault and a continuously advanced timer, finish, receive a medal result, return to Level Select, and observe the saved result and next unlock.

## Mechanics

- **AC-3 (M1, V2):** On a sloped test section, Right Arrow drives the rear wheel uphill, Left Arrow reduces motion through braking, and Up/Down visibly move the rider's weight in opposite directions. Repeating the same jump or climb with opposite lean inputs produces observably different bike rotation, climbing behavior, or landing angle.
- **AC-4 (M1, V2, A4):** During riding and landing, both wheels rotate, suspension visibly compresses and rebounds, and the motorcycle aligns physically with terrain; none of these states are represented by a static bike image or instantaneous pose swap.
- **AC-5 (M2):** A damaging rider-first impact detaches an articulated ragdoll whose limbs tumble through physics, increments Faults once, and respawns the intact motorcycle and rider at the latest activated checkpoint without resetting elapsed time.
- **AC-6 (M3):** Completing a level stops the timer, awards the correct highest medal for that level's ordered time thresholds, and awards a Flawless star if and only if the run has zero faults.

## Content and Progression

- **AC-7 (D1):** Level Select exposes at least 20 entries grouped into Easy, Medium, Hard, and Extreme. Each tier has materially different authored backgrounds, terrain, or obstacle assets, and locked levels cannot be started.
- **AC-8 (D1, D4):** Completing an unlocked level persists its medal, fastest time, lowest fault count, and Flawless status; unlocks the next eligible level; and contributes to displayed medal/star totals. Meeting the displayed tier requirement unlocks that tier, and the state remains after restarting the application.
- **AC-9 (D2):** The playable level set contains ramps, loops, seesaws, pendulums, explosive barrels, crumbling platforms, moving platforms, and steep inclines. The six required core obstacle types—ramps, loops, seesaws, pendulums, barrels, and crumbling platforms—have different authored appearances and distinct physical behaviors that call for different control techniques.
- **AC-10 (D3):** Easy content includes gentle slopes and wide safe platforms, while Extreme content includes near-vertical climbs, small landing zones, and multiple hazards chained in one traversal; a tester can clearly distinguish the intended skill escalation.

## Interface and Presentation

- **AC-11 (A1):** The title screen contains the game name in themed stencil-style typography, a non-default illustrated industrial composition with motorcycle or course imagery, and functional Play and Level Select controls.
- **AC-12 (D4):** Every level tile shows a preview, lock state, medal, best time, fault record, and Flawless status, while Level Select separately shows aggregate medal and star totals.
- **AC-13 (V1):** At 1280x720, gameplay simultaneously displays a styled timer, Fault counter, and checkpoint indicator without clipping or overlap; the timer is prominent and visibly counts upward.
- **AC-14 (A2, A3):** Inspection of every major screen finds a consistent grungy industrial style, authored detailed motorcycle/rider and obstacle art, textured terrain and materials, and themed UI, with no default Godot widgets or primitive placeholder visuals.
- **AC-15 (A4):** Wheel motion, rider lean, suspension travel, ragdoll motion, explosion particles, checkpoint activation, medal reveal, and screen transitions all visibly unfold over multiple frames; scene changes use fades or wipes rather than hard cuts.
