# Overview

Racing Drift Circuit is a polished Godot 4 precision time-trial racing micro-game. The player drives authored circuits from a top-down or angled-top perspective, uses momentum-based steering and controlled drifting to preserve speed, competes against their own best-run ghost, and earns Bronze, Silver, or Gold medals. The complete playable loop is Title Screen → Track Select → Race → Finish and Medal Award → Track Select, with the next track unlocked after earning at least Bronze.

The game shall contain at least 10 genuinely distinct tracks. Track layouts, widths, lengths, corner combinations, scenery, and medal targets shall create visible and mechanical progression across four immediately distinguishable themes: city, desert, forest, and night/neon.

## Game Purpose

The game shall reward learning racing lines, judging braking points, sustaining risky drifts, and releasing drifts at the right time for a boost. Each attempt shall give the player enough timing, medal, drift, and ghost feedback to understand where time was gained or lost and to pursue progressively faster runs.

# Functional Requirements

## 1. Presentation and Navigation

- **FR-1.1 — Title screen:** The game shall launch to a styled title screen rather than directly into a race. It shall display “Racing Drift Circuit” in a speed-styled italic or otherwise custom themed font, a non-default illustrated or textured racing backdrop, and an animated translucent ghost car drifting past a blurred track or an equivalent authored track vista with speed motion.
- **FR-1.2 — Main actions:** The title screen shall provide functional **Campaign** and **Time Trial** buttons. Each shall open a track-selection flow; Campaign shall respect sequential unlocking, while Time Trial shall provide replayable time-trial access without changing the Campaign unlock rule. If Time Trial exposes locked tracks, that access shall not mark them unlocked or completed in Campaign.
- **FR-1.3 — Progress access:** The player shall be able to open a Progress/Garage screen from the menu or track-selection flow and return without losing saved results.
- **FR-1.4 — Connected loop:** All navigation and race-state transitions shall work without restarting the application: Title → Track Select → pre-race information → Race → Finish → Medal Award → Track Select → newly unlocked track.
- **FR-1.5 — Transitions:** Screen and scene changes shall use a smooth multi-frame fade, wipe, or similarly themed transition; no required navigation transition shall be a hard cut.

## 2. Track Selection, Progression, and Persistence

- **FR-2.1 — Track roster:** The game shall provide at least 10 selectable track entries backed by at least 10 different circuit layouts. Layouts shall vary in length, road width, and combinations of gentle curves, hairpins, chicanes, and other corners; they shall not be duplicates distinguished only by names or colours.
- **FR-2.2 — Track cards:** Track Select shall show the tracks in a grid. Every card shall include an authored preview thumbnail of its actual track/theme, track name, lock/completion state, highest medal state (empty, Bronze, Silver, or Gold), and best recorded time or a clear “no time” state.
- **FR-2.3 — Sequential unlocks:** The first Campaign track shall begin unlocked. Every later Campaign track shall remain locked until the player earns at least Bronze on the immediately preceding track. A locked card shall be visibly disabled and shall not start a Campaign race.
- **FR-2.4 — Difficulty progression:** Early tracks shall use wider roads and gentler curves. Later tracks shall introduce tighter hairpins, narrow sections, more complex chicanes, and faster/more demanding track-specific medal targets so the increase in challenge is both visible in previews and experienced while driving.
- **FR-2.5 — Themes:** The roster shall span city, desert, forest, and night/neon themes. Each theme shall use different authored road/track tiles, background scenery or props, and a distinct palette, rather than relying on labels or simple colour swaps alone. Individual tracks within a theme shall still have distinct layouts and preview art.
- **FR-2.6 — Track variety:** Across the roster, layouts shall range from simple oval-like courses to complex circuits with hairpins and chicanes, with visual-only elevation cues where applicable. Elevation art shall not change the driving plane or make collision boundaries ambiguous.
- **FR-2.7 — Progress/Garage:** The Progress/Garage screen shall show every track and identify whether it is locked, available but incomplete, or completed. It shall display each completed track’s best time and best medal, plus an aggregate medal total/collection summary across the roster, allowing the player to identify tracks needing improvement.
- **FR-2.8 — Saved results:** Best times, best-run ghost data, highest medals, and Campaign unlocks shall persist between races and application launches. A slower replay shall not overwrite a faster best time or its ghost; a lower medal shall not replace a higher medal.

## 3. Pre-Race and Race Lifecycle

- **FR-3.1 — Pre-race targets:** Before control/timing begins, the game shall show the selected track and its distinct Gold, Silver, and Bronze completion-time thresholds. The three thresholds shall be ordered so Gold requires the fastest time and Bronze the slowest qualifying time.
- **FR-3.2 — Race start:** The car shall begin at the designated start line in a stable starting pose. The lap timer shall start when the run begins at or crosses the start line, not while the player is still viewing pre-race information.
- **FR-3.3 — Course completion:** A finish shall be valid only after the car passes the required course checkpoints in order and then crosses the finish/start line in the required direction. This shall prevent shortcuts or immediate reverse-line finishes from producing a valid time.
- **FR-3.4 — Splits:** The game shall record and display split times at defined checkpoints during the run. Split feedback shall make clear whether the player is ahead of or behind the saved best run when comparable best-run data exists.
- **FR-3.5 — Finish state:** On a valid finish, driving timing shall stop, the final time shall be shown, and the game shall determine the earned medal from that track’s displayed thresholds. A time at or faster than Gold earns Gold; otherwise a time at or faster than Silver earns Silver; otherwise a time at or faster than Bronze earns Bronze; a slower time earns no medal.
- **FR-3.6 — Medal award:** A Bronze, Silver, or Gold result shall be presented with a themed podium/medal popup and a smooth multi-frame entrance/celebration animation. A no-medal finish shall explicitly show that the Bronze target was missed and still provide a route back to Track Select or to retry.
- **FR-3.7 — Post-race actions:** The finish flow shall provide functional Retry and Return to Track Select actions. Returning after a first Bronze-or-better result shall reveal the next Campaign track as unlocked.

## 4. Vehicle Movement and Collision

- **FR-4.1 — Smooth acceleration:** Holding acceleration shall increase forward speed progressively over time up to the current maximum; speed shall not jump instantly from stationary to full speed. Releasing acceleration shall cease propulsion and allow visible coasting/deceleration.
- **FR-4.2 — Braking:** Holding brake shall reduce speed progressively and visibly. Braking shall not reset velocity instantaneously.
- **FR-4.3 — Momentum steering:** Steering shall rotate/tilt the car and change its velocity direction over time. The velocity vector shall retain enough inertia that the car does not snap instantly to its new facing direction.
- **FR-4.4 — View and camera:** Gameplay shall use a readable top-down or angled-top view that keeps the player car and nearby racing surface visible during normal-speed driving.
- **FR-4.5 — Boundaries:** Illustrated barriers and road edges shall define the driveable course. Contact with a barrier shall prevent passage through it and shall cost speed and/or disrupt the racing line, making excessively wide drifts disadvantageous. Collision response shall not leave the car permanently embedded or uncontrollable.
- **FR-4.6 — Vehicle visuals:** The player vehicle shall be a detailed, recognizable authored car sprite or illustration rather than a rectangle or untextured primitive. It shall rotate with heading and smoothly tilt/lean while turning.

## 5. Drift and Boost Mechanics

- **FR-5.1 — Drift input:** Holding the documented drift action while steering shall initiate a drift when the car has sufficient forward motion. During a drift, the car’s facing and travel directions shall visibly diverge, producing controlled lateral slide rather than ordinary steering.
- **FR-5.2 — Drift termination:** A drift shall end when the drift action is released, steering/slip is no longer sufficient, speed falls below the drift requirement, or a collision interrupts it.
- **FR-5.3 — Drift charge:** While a valid drift is maintained, a visible boost meter shall fill progressively. The charge shall stop growing when the drift ends and shall have a defined maximum capacity.
- **FR-5.4 — Release boost:** Releasing a charged drift shall consume the accumulated charge and apply a temporary forward speed burst. Longer valid drifts shall yield a visibly larger and/or longer boost up to the meter maximum, making drift duration a risk/reward decision.
- **FR-5.5 — Drift feedback:** Both rear tyres shall emit visible smoke and/or persistent skid marks during a drift. The boost meter and trails shall make the drift/charge state recognizable from a single gameplay frame.
- **FR-5.6 — Boost feedback:** An awarded release boost shall produce a smooth animated exhaust flame, speed trail, or equivalent authored effect that is visibly different from the drifting trail. The effect shall persist for the boost duration and then fade rather than appearing for only one frame.
- **FR-5.7 — Failed charge:** Ending a drift without accumulated charge shall not grant a speed burst. Collision may reduce or cancel charge, but the chosen rule shall be applied consistently and conveyed by the boost meter.

## 6. Timing, HUD, and Ghost Replay

- **FR-6.1 — Race HUD:** At 1280×720, the race HUD shall simultaneously show a real-time speedometer/speed indicator, current lap/run time, best recorded time for the track or a clear “no best” state, Gold/Silver/Bronze target times, split/delta feedback, and the drift boost meter. Elements shall remain readable, within the viewport, and non-overlapping.
- **FR-6.2 — Animated instruments:** Speed indication shall update continuously with vehicle speed; if a needle is used, it shall move smoothly across multiple frames. The boost meter shall visibly animate as charge is gained and consumed.
- **FR-6.3 — Best-run recording:** During each valid completed run, the game shall record sufficient time-indexed transform/path data to reproduce the player car’s position and orientation throughout the run. Only a new fastest valid run shall replace the saved best-run replay.
- **FR-6.4 — Ghost playback:** When best-run data exists for the selected track, a ghost shall begin in synchronization with the current timed run and replay the saved best path according to elapsed race time. It shall drive alongside the current attempt accurately enough that relative position and split deltas show where time is being gained or lost.
- **FR-6.5 — Ghost distinction:** The ghost shall use a clearly different colour/treatment and visible translucency, shall not obstruct recognition of the player car, and shall have no collision or physical influence on the current run. Its transparency and movement shall remain smooth.
- **FR-6.6 — No-best behavior:** On a track with no completed best run, the race shall remain fully playable, the HUD shall show that no best exists, and no misleading ghost shall be displayed.

## 7. Visual and Animation Quality

- **FR-7.1 — Cohesive art direction:** Cars, textured road surfaces, lane markings/road edges, barriers, scenery props, preview thumbnails, UI panels, icons, and fonts shall share one vibrant, energetic illustrated or pixel-art visual language. Unstyled default Godot widgets and unrelated photorealistic assets shall not appear in the shipped interface.
- **FR-7.2 — Authored track art:** Racing surfaces shall visibly use texture and edge/lane detail rather than uniform solid fills. Barriers and scenery shall be illustrated assets, and theme differentiation shall be expressed through asset differences as well as palette.
- **FR-7.3 — Styled UI:** Title, Track Select, Progress/Garage, race HUD, and finish screens shall use themed panels, buttons, fonts, medal artwork, and state icons. Required information shall not depend solely on plain labels or raw geometric shapes.
- **FR-7.4 — Animation continuity:** Turning tilt, drift smoke/skid feedback, boost flame/trail, speed indication, ghost motion/transparency, medal presentation, title-background motion, and screen transitions shall use smooth multi-frame animation or tweening. State changes may update immediately for gameplay correctness, but their visible presentation shall not snap in a single frame.

## 8. Runtime and Input Robustness

- **FR-8.1 — Input availability:** Acceleration, braking, left/right steering, drift, menu confirmation, menu back, retry, and pause/return actions shall be discoverable through on-screen prompts or an accessible controls panel. Keyboard controls are required; additional controller support may be supplied.
- **FR-8.2 — Pause behavior:** Pausing during a race shall stop vehicle simulation and the race timer and shall offer Resume and Return to Track Select. Returning early shall not record a finish, medal, best time, or best ghost.
- **FR-8.3 — Godot project:** The delivered game shall be a Godot 4 project located at `/workspace/game/` and shall start successfully with `godot --headless --path /workspace/game --quit-after 5`, exit with code 0, and produce no fatal errors.

# Acceptance Criteria

## AC-1 — Build and complete loop

- **Covers:** FR-1.2, FR-1.4, FR-1.5, FR-3.1–FR-3.7, FR-8.3; rubric BUILD, V3.
- Launching the project with the required headless command succeeds without fatal errors.
- From a fresh save, a tester can navigate from Title to Campaign Track Select, start the first track, complete a checkpoint-valid run, view the final time and medal award, return to Track Select, and observe the next track unlocked after earning Bronze or better, without restarting the application.
- Required screen changes are animated with fades, wipes, or equivalent multi-frame transitions.

## AC-2 — Vehicle handling

- **Covers:** FR-4.1–FR-4.6, FR-6.1–FR-6.2; rubric M1.
- In a race, acceleration and braking visibly change speed over multiple frames; steering changes heading with retained momentum; and the authored car sprite rotates and tilts while turning.
- The live speed indicator follows those changes and barrier impacts block passage while disrupting speed or line.

## AC-3 — Drift boost

- **Covers:** FR-5.1–FR-5.7, FR-6.1–FR-6.2; rubric M2, V2.
- While moving and turning, holding drift produces lateral slide, visible rear-tyre smoke/skid marks, and a visibly filling boost meter.
- Releasing a charged drift produces a temporary speed increase and a distinct animated flame/trail. A longer drift provides a greater boost up to the defined cap; releasing without charge provides none.
- A still frame taken during a drift exposes the drift state through car attitude, tyre effect, and meter, and a still frame during boost exposes the distinct boost trail/flame.

## AC-4 — Timing, medals, and ghost

- **Covers:** FR-3.1–FR-3.6, FR-6.1–FR-6.6; rubric M3, V1.
- Before a run, the selected track’s ordered Gold/Silver/Bronze thresholds are visible. During it, the 1280×720 HUD concurrently shows current time, best time/no-best state, all medal targets, speed, boost charge, and split/delta feedback with no overlap.
- A first valid finish records a time and appropriate medal. A later attempt displays a synchronized, translucent, differently coloured, non-colliding replay of that best run.
- A slower finish preserves the existing best time and ghost; a faster finish replaces both. Medal boundaries award the highest threshold satisfied.

## AC-5 — Track depth and progression

- **Covers:** FR-2.1–FR-2.6; rubric D1, D2, D3.
- Track Select contains at least 10 cards with preview thumbnails, lock/completion status, medal state, and best time/no-time state.
- Inspection and play confirm at least 10 different layouts and four immediately distinguishable authored themes—city, desert, forest, and night/neon—with different road/background/scenery assets.
- Early tracks are visibly wider and gentler than later tracks; later tracks include narrow sections, hairpins, and/or chicanes, and their medal thresholds are track-specific rather than identical.
- On a fresh Campaign save, only the first track is initially available and each next track becomes available only after Bronze or better on its predecessor.

## AC-6 — Progress tracking

- **Covers:** FR-2.7–FR-2.8, FR-3.7; rubric D4.
- The Progress/Garage view lists the full roster and clearly distinguishes locked, available-incomplete, and completed tracks; it shows each best time and highest medal plus an aggregate medal collection/total.
- Closing and relaunching the application preserves best times, best ghosts, medals, and unlock state. Lower medals and slower times do not regress stored progress.

## AC-7 — Presentation quality

- **Covers:** FR-1.1, FR-2.2, FR-2.5, FR-6.5, FR-7.1–FR-7.4; rubric A1, A2, A3, A4.
- The game opens on an interactive, themed title screen with the named game, custom/themed type, an authored racing background, animated drift/ghost motion, and functional Campaign and Time Trial actions.
- The car is recognizable artwork; tracks have textured surfaces and markings/edges; barriers and props are illustrated; and all screens use styled widgets and fonts rather than default controls or placeholder primitives.
- All four track themes remain within one coherent, vibrant art direction, and all listed motion moments—turning, smoke/skids, boost, speed indication, medal popup, ghost, and scene transitions—animate smoothly over multiple frames.

## AC-8 — Boundary and interruption behavior

- **Covers:** FR-3.2–FR-3.3, FR-4.5, FR-5.2, FR-6.6, FR-8.1–FR-8.2.
- Crossing the finish line without completing checkpoints in order does not finish the run. Barrier collisions do not allow the car to pass through or remain permanently stuck.
- A track with no saved run shows no ghost and remains playable. Pausing freezes simulation and timing; abandoning through the pause menu returns safely without recording a result.
- All required driving and navigation inputs are discoverable in the game.
