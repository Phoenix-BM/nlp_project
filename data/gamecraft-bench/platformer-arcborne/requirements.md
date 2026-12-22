# Overview

Arcborne is a complete 2D grappling-hook swing-momentum time-attack platformer built as a Godot 4 project at `/workspace/game/`. The game must deliver a continuous title-to-results loop in which the player crosses deadly courses primarily by chaining grapples, shaping pendulum motion, releasing with retained velocity, and attaching again in flight. The shipped experience must include at least three mechanically and visually distinct worlds, multiple hook modes, checkpoints, hazards, timed results, medals, retries, and progression without requiring the executable to restart.

The implementation must use a coherent authored visual style. The player, anchors, hazards, terrain, backdrops, title art, and UI chrome must use illustrated, pixel-art, hand-drawn, or equivalently authored assets rather than default Godot controls, plain rectangles, solid-color primitives, or text standing in for gameplay objects.

## Game Purpose

The player's objective is to reach each course goal as quickly as possible while surviving pits and hazards. Success depends on reading terrain and anchor behavior, selecting the appropriate hook mode, building momentum through a swing, releasing at an effective point in the arc, and chaining the next grapple before gravity causes a fall. The timer and medal result provide motivation to replay for a cleaner and faster run. The worlds must progressively require adaptation by changing anchor types, hazard mixes, and the rules affecting motion.

# Functional Requirements

## Application Flow and Game States

- **FR-01 — Launch:** The Godot 4 project must launch successfully at `/workspace/game/` and enter the styled title screen without fatal errors.
- **FR-02 — Title state:** The title screen must show the name **Arcborne**, authored art communicating acrobatic high-speed movement, and an in-game control that starts a run. It must not be an unstyled default Godot menu. [V4]
- **FR-03 — Run start:** Activating Start must load the first world and start the visible course timer as gameplay begins. [M6]
- **FR-04 — Course completion:** Entering the clearly identifiable goal area must stop the course timer and open a result state that displays the completion time and an earned medal. [M6]
- **FR-05 — Results choices:** The result state must provide reachable in-game actions to retry the completed course and to advance to the next course. Retry must reset the course, timer, player, anchors, hazards, and checkpoints to their initial run state. Advance must load the next course; after the final course, it must provide a valid continuation such as returning to the title or starting another run. No choice may require relaunching the application. [M6]
- **FR-06 — Failure recovery:** Contact with a lethal hazard or falling into a pit must trigger visible failure feedback and restore the player at the latest activated checkpoint. The course must remain playable after recovery. [M5]

## Player Motion and Collision

- **FR-07 — Physical movement:** Gravity must continuously affect an airborne player. Solid terrain and platforms must block the player and support them without pass-through. Ground acceleration and deceleration, where ground movement is available, must be visually readable rather than instantaneous. [M4]
- **FR-08 — Momentum:** Player velocity must persist through airborne movement. In particular, detaching from a swing must carry the player's current tangential velocity into a free-flight launch; detachment must not stop the player, snap them to a preset trajectory, or teleport them. [M2]
- **FR-09 — Movement influence:** The player must be able to meaningfully shape traversal while airborne or tethered. The game must implement at least two distinct skill techniques in addition to basic fire/hold/release, selected from steering or swing pumping, reeling the rope in/out, air dash/boost, wall recovery, or another technique with an observable effect on speed, height, reach, or route choice. [M4, D5]
- **FR-10 — Swing chaining:** Level layouts and grapple availability must permit the player to detach from one anchor and connect to another before touching the ground. A successful chain must preserve useful forward motion. [M2, D5]

## Grappling System

- **FR-11 — Targeted firing:** A grapple command must fire toward a grapple anchor. It may connect only to a valid anchor within the implemented grapple range; firing at empty space or an out-of-range anchor must not create an attachment. [M1]
- **FR-12 — Attachment lifecycle:** On a valid connection, the player must remain tethered while the grapple input is held and detach immediately on the player's release command. The player must also be able to detach on demand when required by the input design. [M1]
- **FR-13 — Visible tether:** While attached, a clearly visible rope, beam, or line must continuously connect the player and current anchor and respond to their motion. Firing, connection, and release must each have visible feedback. [M1, V3]
- **FR-14 — Swing mode:** Swing mode must constrain the player around the anchor as a gravity- and momentum-driven pendulum. The player must accelerate through the lower portion of the arc, and player shaping inputs must be able to alter the swing. It must not be a fixed animation or a direct snap to the anchor. [M2, M3]
- **FR-15 — Pull mode:** Pull mode must move or yank the player directly toward the attached anchor, making it useful for tight climbs, repositioning, or recovery. Its resulting traversal must be observably different from Swing mode rather than merely changing a label or visual. [M3]
- **FR-16 — Mode switching:** The player must be able to switch between Swing and Pull modes during gameplay. A persistent, readable, styled HUD indicator must name or symbolically identify the active mode, and the firing behavior must use the selected mode. [M3, V1]
- **FR-17 — Anchor eligibility:** Anchors must be visually distinct from scenery and hazards, and their in-range/connection response must make valid attachment understandable during fast play. [M1, V2, V3]

## Anchors, Hazards, and Checkpoints

- **FR-18 — Anchor variety:** Across the game there must be at least three behaviorally distinct anchor types, such as fixed anchors, moving or drifting anchors, single-use breakable anchors, spring anchors, or sliding rail anchors. Each type must use distinguishable authored art before attachment and must change route selection or grapple timing; cosmetic-only variants do not count. [D2, A2]
- **FR-19 — Anchor state:** Dynamic anchors must visibly perform their defining behavior. Single-use or breakable anchors, if used, must visibly change state and must be restored when the course is retried. Moving anchors must update the tether endpoint and influence the attached traversal consistently. [D2, V3]
- **FR-20 — Hazard variety:** Across the game there must be at least three distinct threatening hazard or obstacle types whose behavior differs, such as static spikes or pits, spinning blades, timed beams, crushers, or moving platforms. The world-specific mix must not be identical in every world. [D3]
- **FR-21 — Hazard collision:** Lethal hazards must reset the player on contact; pits must reset the player after crossing a clear fall boundary. Moving hazards must use collision synchronized with their visible position. Solid obstacles and surfaces must reliably block movement. [M5]
- **FR-22 — Checkpoints:** Courses must include checkpoints positioned to support learning and recovery. Entering an unactivated checkpoint must make it the current respawn point and produce a visible state change. A hazard reset must place the player at that checkpoint in a playable, non-overlapping position with a controlled recovery state. [M5, V3]

## Worlds and Course Content

- **FR-23 — World count:** The game must contain at least three playable worlds or biomes. Normal progression must allow at least two visually different worlds to be entered and observed during play. [D1]
- **FR-24 — Visual identity:** Every world must have its own authored backdrop, terrain/tileset, surface details, decorative elements, and coherent environmental identity. A recolor or tint of the same art is insufficient. [D1, A1, A3]
- **FR-25 — Mechanical identity:** Every world must apply a distinct environmental modifier that changes player movement or swinging physics. The set must include three different effects, for example mid-air gust forces, ground conveyors, and reduced gravity. At least one modifier must visibly and measurably alter the player's motion during ordinary play. [D4]
- **FR-26 — Modifier readability:** Each environmental modifier must be communicated through themed authored visuals and motion, such as animated wind, moving conveyor surfaces, or low-gravity ambience, so the player can associate the observed effect with its source or world. It must not exist only as explanatory text or decoration. [D4, A4]
- **FR-27 — Escalation:** Later worlds must combine their environmental modifier with different anchor and hazard arrangements so that the player must adjust grapple mode, timing, or movement technique rather than repeat an identical route under a new backdrop. [D1–D5]

## HUD, Camera, and Feedback

- **FR-28 — Run HUD:** During active play, a styled non-default HUD must simultaneously show the running timer, current world or level, active hook mode, and progress toward the goal. These elements must occupy clear non-overlapping screen regions and remain readable against every world. [V1, A4]
- **FR-29 — Progress display:** Goal progress must update from the player's actual course advancement, using a readable indicator such as a progress bar, distance, or checkpoint/segment display. It must not be a static label. [V1]
- **FR-30 — Camera:** The camera must continuously retain the player in a readable area of the screen, follow high-speed and vertical movement without losing them, and expose enough space in the direction of travel for upcoming anchors, hazards, platforms, and the goal to be seen and acted upon. [V2]
- **FR-31 — Gameplay silhouettes:** Player, tether, each anchor type, each hazard type, solid platforms, and the goal must be mutually distinguishable through authored silhouette, texture, animation, and contrast against the backdrop. Important objects must remain recognizable during rapid movement. [V2, A2, A3]
- **FR-32 — Action feedback:** Grapple firing and connection, pendulum motion, release/launch, checkpoint activation, hazard impact/death, respawn, and goal completion must each produce an immediate visible state change. Permitted feedback includes sprite animation, tether animation, particles, trails, flashes, screen shake, tweening, and panel transitions. [V3, A4]
- **FR-33 — Motion and atmosphere:** Rope and swing motion, player launches, moving hazards, death, and goal transitions must be animated rather than instant visual snaps. Every world must include ambient life appropriate to its theme, such as parallax, drifting particles or clutter, animated foliage, or glowing technology. [A4]

## Visual and Presentation Requirements

- **FR-34 — Coherent art direction:** Player, anchors, tether, terrain, hazards, backdrops, effects, title, results, and HUD must share a deliberate visual language. The implementation must not mix incompatible asset styles or expose default Godot gray/default widgets. [A1]
- **FR-35 — Authored object art:** The player avatar, all anchor types, and all hazard types must be represented by real sprite or illustrated art and be identifiable by more than a solid fill or text label. [A2]
- **FR-36 — Authored environment art:** Platforms and terrain must have textured or illustrated surface detail, and backdrops must contain authored environmental imagery. Uniform backgrounds and plain untextured platform rectangles do not satisfy this requirement. [A3]
- **FR-37 — Styled interface:** Title, HUD, checkpoint cues, and result screens must use themed fonts, panels, icons, and/or decorative chrome appropriate to Arcborne rather than raw default controls. UI must remain readable without relying on unstyled plain text alone. [V1, V4, A4]

# Acceptance Criteria

- **AC-01 [BUILD]:** Running `godot --headless --path /workspace/game --quit-after 5` exits with code 0 and produces no fatal error.
- **AC-02 [V4, M6]:** On launch, the reviewer sees a styled Arcborne title screen with momentum-themed art and can start the first timed course through an in-game control.
- **AC-03 [M1]:** Firing at a valid in-range anchor connects and draws a moving tether; firing at empty space or an out-of-range anchor does not attach; holding maintains the tether; releasing detaches it.
- **AC-04 [M2]:** While tethered in Swing mode, gravity and momentum create a pendulum arc that gains speed through its lower section. Detaching carries current velocity into free flight, and the course permits connection to a second anchor before landing.
- **AC-05 [M3]:** The player can switch between Swing and Pull modes, the HUD visibly updates, Swing produces pendulum travel, and Pull moves the player directly toward the anchor in a way that enables a different traversal choice.
- **AC-06 [M4, D5]:** Gravity, solid collisions, and readable acceleration are observable, and at least two player-controlled movement techniques independently change speed, height, reach, or route.
- **AC-07 [M5]:** At least one pit and one collidable hazard can be triggered; each produces visible failure feedback and respawns the player at the latest checkpoint, while platforms and solid terrain prevent pass-through.
- **AC-08 [M6]:** Reaching the goal stops the timer and opens a result showing time and medal. Retry starts a reset course, and Advance reaches the next course, all without restarting the executable.
- **AC-09 [D1, A3]:** At least three worlds are playable and have materially different authored backdrops, terrain art, and thematic elements; at least two are reachable and visibly demonstrated through normal play.
- **AC-10 [D2]:** At least three visually identifiable anchor types can be encountered, and observation or interaction confirms that each has a different behavior affecting route or timing.
- **AC-11 [D3]:** At least three visually and behaviorally distinct hazard/obstacle types threaten the player, and their mix differs between worlds.
- **AC-12 [D4]:** Each world changes motion through a different environmental modifier, and gameplay observation confirms at least one modifier pushing, dragging, or otherwise changing an equivalent launch or swing compared with normal physics.
- **AC-13 [V1]:** During a run, timer, current world/level, active hook mode, and dynamically updating goal progress are all visible at once in styled, non-overlapping HUD regions.
- **AC-14 [V2]:** During a fast swing and launch sequence, the camera retains the player and upcoming choices on screen, while player, tether, anchors, platforms, hazards, and goal remain distinguishable from one another and the backdrop.
- **AC-15 [V3, A4]:** Visible animation or effects occur for hook fire/connect/release, swing/launch, hazard death, checkpoint activation, respawn, and goal completion; moving hazards and ambient world elements animate during play.
- **AC-16 [A1–A4]:** Inspection of title, gameplay in each world, HUD, and results shows authored sprite/illustration assets and styled UI throughout; no required player, anchor, hazard, platform, backdrop, or interface element is represented solely by default widgets, plain rectangles, untextured geometry, solid-color fills, or labels.
