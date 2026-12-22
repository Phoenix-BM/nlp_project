# Overview

Racing Trick Runner is a polished, endless, side-scrolling downhill game built in Godot 4. The player automatically descends procedurally varied snowy terrain, times jumps, performs aerial tricks, aligns landings, and spends trick-earned boost to survive increasingly difficult terrain. A run ends when the player crashes, while persistent score, distance, and character unlocks provide progression between runs.

The game must present a cohesive, authored snowy-mountain visual identity rather than default Godot controls, flat placeholder geometry, or solid-colour stand-ins. It must be playable as a connected experience from title screen through character selection, gameplay, game over, results, and return to the title screen.

## Game Purpose

The game provides short, replayable runs whose challenge comes from balancing trick risk against survival. Completing tricks increases score and replenishes boost, but unfinished tricks or poor landing alignment carry penalties. Terrain, obstacles, weather, and the day/night cycle progressively reduce the player's margin for error. Distance and score goals unlock visually and mechanically distinct characters, giving the player long-term objectives beyond a single run.

# Functional Requirements

## Application and Screen Flow

- **FR-01 — Startup:** The deliverable shall be a Godot 4 project at `/workspace/game/` that starts without fatal errors and initially displays the title screen. [Trace: BUILD, V3, A1]
- **FR-02 — Title screen:** The title screen shall show the name **Racing Trick Runner** in a frosty, themed font treatment; a snowy mountain vista or equivalent illustrated snowy landscape; a silhouetted rider in a mid-backflip pose; an interactive **Play** control; and an interactive **Collection** control. It shall not use plain Godot grey, a solid-colour-only background, or default unstyled controls. [Trace: A1; instruction Title Screen]
- **FR-03 — Play flow:** Activating **Play** shall open character selection. Confirming an available character shall start a run with that character. Locked characters shall be visibly identified and unavailable for selection. [Trace: V3, D1]
- **FR-04 — Collection:** The Collection screen shall show all characters, their locked or unlocked state, unlock requirement, special ability, and visually distinct sprite. It shall also include a trick reference listing every available trick, its input, point value, execution time, and any requirement. The player shall be able to return to the title screen. [Trace: D1, D4; instruction Character Collection]
- **FR-05 — End-of-run flow:** A terminal crash shall transition through a game-over presentation to a Results screen. Results shall show the run's score and distance, identify newly earned unlocks, and provide a functional route back to the title screen. The complete loop shall require neither application restart nor project reload. [Trace: V3]
- **FR-06 — Scene transitions:** Transitions among title, character selection, run, game over, results, and collection shall use visible multi-frame fades, slides, or equivalent animated transitions; they shall not be single-frame hard cuts. [Trace: A4]

## Core Movement and Landing

- **FR-07 — Automatic descent:** During a run, the selected character shall move downhill automatically while the camera presents the action as a side-scrolling descent. Forward progress shall not require continuous movement input. [Trace: M1]
- **FR-08 — Jump control:** A jump input pressed while grounded shall initiate a jump. Holding that input shall produce a higher jump than tapping it, up to a bounded maximum, so jump height is controllable rather than fixed. [Trace: M1]
- **FR-09 — Air and landing control:** While airborne, directional input shall let the player tilt the character and control the landing angle. Landing quality shall be evaluated by comparing character orientation with the local terrain slope. [Trace: M1]
- **FR-10 — Clean landing:** Landing sufficiently aligned with the local slope, with no unfinished trick, shall preserve forward momentum. A clean trick landing shall award its trick and combo points and refill boost. It shall produce an authored sparkle or equivalent positive landing effect. [Trace: M1, M2, V2]
- **FR-11 — Bad landing:** Landing at a materially mismatched angle, while not meeting the terminal crash condition, shall cause a stumble and a noticeable speed loss. The stumble shall be communicated with a multi-frame character reaction and camera or character shake. [Trace: M1, V2, A4]
- **FR-12 — Unfinished-trick crash:** If the character contacts terrain before the currently executing trick has completed, the landing shall be a crash and end the run. [Trace: M2]

## Tricks, Combos, and Boost

- **FR-13 — Trick inputs:** Directional commands entered while airborne shall initiate tricks. The trick set shall cover flip, spin, and grab actions and contain at least four distinct trick types in total. [Trace: M2, D4]
- **FR-14 — Trick differentiation:** Every trick type shall have its own displayed name, point value, non-zero execution duration, authored multi-frame animation, and visually distinguishable motion. Different trick types shall not all share the same point value, execution duration, or animation. [Trace: M2, D4, V2, A4]
- **FR-15 — Trick completion:** A trick shall count only after its execution duration has elapsed while airborne. The game shall visibly communicate the active trick and whether it has completed, allowing the player to judge landing risk. [Trace: M2, V2]
- **FR-16 — Chaining and combos:** After one trick completes and while airtime remains, the player shall be able to begin another trick in the same jump. Two or more completed tricks in one jump shall form a chain and apply an increasing combo multiplier to that landing's trick points. The HUD shall show the current chain and multiplier. [Trace: D4, V1]
- **FR-17 — Trick settlement:** Completed tricks and their multiplier shall remain provisional until landing. A clean landing banks the resulting score and boost reward; landing before a trick completes crashes the character. [Trace: M2, D4]
- **FR-18 — Boost meter:** The run HUD shall include a prominent meter that continuously and unambiguously displays current boost fill. Clean trick landings shall increase it, subject to a fixed maximum capacity. [Trace: M2, V1]
- **FR-19 — Boost activation:** A boost input shall consume available meter while active and dramatically increase downhill speed. Boost shall stop when released or when the meter reaches empty. Activating it shall produce a clearly visible, smooth speed-trail effect and an accompanying sense of acceleration. [Trace: M2, V2, A4]
- **FR-20 — Boost utility:** Terrain generation shall include flat sections and gaps whose reliable traversal is aided by conserving and activating boost, making boost relevant to survival rather than score-only feedback. [Trace: instruction Boost Mechanic]

## Endless Terrain, Obstacles, and Difficulty

- **FR-21 — Endless generation:** The run shall generate and retire terrain as play continues, with no fixed finish point. It shall support continued play until a crash rather than ending after a predetermined distance or score. [Trace: M3]
- **FR-22 — Terrain variety:** Procedural terrain shall visibly and mechanically alternate among smooth slopes, mogul fields, cliff drops, ramp sequences, flat sections, and gaps. These forms shall change the jump timing, landing, or boost decisions required of the player. [Trace: M3; instruction Obstacles and Terrain, Boost Mechanic]
- **FR-23 — Increasing difficulty:** Difficulty shall increase with run distance through progressively steeper or more treacherous terrain and a more demanding combination or frequency of terrain hazards and obstacles. Generation shall preserve a traversable route and shall not intentionally create unavoidable collisions. [Trace: M3; instruction Core Vision]
- **FR-24 — Obstacles:** Rocks, trees, and crevasses shall appear as distinct, illustrated hazards integrated with the slope. Collision with any of these hazards shall trigger a terminal crash and end the run, except when a selected character's extra-hit-point ability is available as defined in FR-35. [Trace: M3, A2, A3]
- **FR-25 — World motion:** Terrain, obstacles, and their approach shall move smoothly relative to the side-scrolling camera. The background shall contain multiple authored mountain layers moving at different rates to create parallax depth. [Trace: M1, A3, A4]

## Weather and Time of Day

- **FR-26 — Weather progression:** Weather shall change during a run among clear, fog, snow, and blizzard states. Changes shall occur without restarting the run and shall transition gradually rather than snapping in one frame. [Trace: D2, A4]
- **FR-27 — Clear weather:** Clear weather shall provide the baseline visibility and baseline terrain handling. Its lighting, sky, and particle treatment shall be visually distinguishable from the other weather states. [Trace: D2]
- **FR-28 — Fog:** Fog shall reduce how far ahead terrain and obstacles can be seen through a visible atmospheric fog treatment. [Trace: D2]
- **FR-29 — Snow:** Snow shall display authored snowfall particles and make terrain handling more slippery than in clear weather, reducing traction or increasing the time needed to correct movement or landing alignment. [Trace: D2]
- **FR-30 — Blizzard:** Blizzard shall combine reduced forward visibility with slippery handling and shall use a visually stronger wind-driven snow treatment than ordinary snow. [Trace: D2]
- **FR-31 — Day/night cycle:** Lighting shall cycle during a run through visually distinct day, dusk, night, and dawn presentations. Colour and lighting changes shall interpolate smoothly over multiple frames. [Trace: D3, A4]
- **FR-32 — Night gameplay:** Night shall reduce obstacle and terrain visibility compared with day and shall provide a spotlight, lantern, or equivalent localized pool of visibility around the character. Obstacles outside that area shall be harder to see, so night has a direct gameplay effect. [Trace: D3]

## Characters and Persistent Progression

- **FR-33 — Character roster:** The game shall contain at least five selectable characters. Each shall use a genuinely distinct authored sprite design and a distinct trick-animation style; palette swaps, geometry-only variants, and text-only distinctions do not satisfy this requirement. [Trace: D1]
- **FR-34 — Unique abilities:** Each character shall have exactly one clearly described special ability, and the five-character roster shall include these distinct ability types: higher jumps, longer boost, one extra hit point, a score multiplier, and slow-motion. Each ability shall produce an observable gameplay effect when its character is used. [Trace: D1]
- **FR-35 — Extra-hit-point behavior:** The extra-hit-point character shall survive the first otherwise terminal obstacle collision in a run, consume that protection, and show clear feedback that the protection was used. A later terminal collision in the same run shall end the run normally. Unfinished-trick crashes remain terminal. [Trace: D1, M2, M3]
- **FR-36 — Unlock rules:** Characters shall unlock by explicit distance milestones or score targets. At least one initially available character shall allow a new player to start a run. Unlock evaluation shall occur no later than the Results screen after the qualifying run. [Trace: D1, V3]
- **FR-37 — Persistence:** Unlocked characters, best distance, and high score shall persist between runs and after closing and reopening the game. A lower-performing run shall not overwrite a higher stored record. [Trace: M3, D1]

## HUD, Feedback, and Presentation

- **FR-38 — Gameplay HUD:** At 1280×720, the HUD shall simultaneously show current score, current distance, boost fill, and current trick/combo status. These elements shall remain readable, within the viewport, and non-overlapping during gameplay. [Trace: V1]
- **FR-39 — Themed HUD:** HUD panels, meters, typography, icons, and controls shall use a coherent snowy adventure theme and authored visual assets. Core information shall not rely solely on unstyled labels, raw geometric shapes, or default Godot widgets. [Trace: V1, A2, A3]
- **FR-40 — Frame-readable state:** Trick type and progress, combo state, landing outcome, boost activation, current weather, and time-of-day visibility shall each have distinct visual feedback, so the player can determine the relevant state from gameplay without opening another screen. [Trace: V2, D2, D3]
- **FR-41 — Art direction:** Character sprites, textured snow/ice/rock terrain, illustrated trees and rocks, weather effects, parallax mountains, and UI shall share one coherent authored visual language with a cool, adventurous palette. Placeholder primitives and unrelated or clashing asset styles shall not remain visible in the shipped game. [Trace: A2, A3]
- **FR-42 — Animation polish:** Character trick rotations, clean and bad landing impacts, boost trails, weather particles, day/night colour changes, obstacle approach, and screen transitions shall animate continuously across multiple frames. No listed state change shall be represented only by an instantaneous visual snap. [Trace: A4]

## State and Rule Boundaries

- **FR-43 — Run initialization:** Starting a run shall reset run-local score, distance, combo, temporary boost, active trick state, consumed protection state, weather progression, and time-of-day progression while retaining persistent unlocks and records. [Trace: M2, M3, D1, D2, D3]
- **FR-44 — Grounded input boundaries:** Trick commands shall initiate tricks only while airborne; jump shall initiate only when grounded; and landing shall clear the current airborne trick chain after banking or failing it. [Trace: M1, M2, D4]
- **FR-45 — Terminal state:** Once a terminal crash occurs, distance accumulation, scoring, terrain interaction, and player control shall stop until the game transitions to Results or begins a new run. The final run values shall be captured exactly once. [Trace: M3, V3]

# Acceptance Criteria

- **AC-01 — Build and launch:** Running `godot --headless --path /workspace/game --quit-after 5` exits with code 0 and produces no fatal error. The normal game launch opens on the styled title screen. [Verifies: FR-01, FR-02]
- **AC-02 — Connected loop:** From a fresh launch, a tester can select **Play**, choose an unlocked character, play a run featuring terrain, tricks, obstacles, and changing environmental conditions, crash, view score/distance/unlock results, and return to the title screen without restarting the application. [Verifies: FR-03, FR-05, FR-06, FR-45]
- **AC-03 — Movement and landing:** In one run, the character advances without movement input; a held jump is observably higher than a tapped jump; directional input changes airborne angle; a slope-aligned landing preserves momentum and shows positive feedback; and a misaligned non-terminal landing produces a visible stumble and speed loss. [Verifies: FR-07–FR-11]
- **AC-04 — Trick risk and reward:** A tester can perform flip, spin, and grab commands across at least four distinct trick types. Each has distinguishable animation, points, and duration. Two tricks can be completed in one jump to increase a visible combo multiplier; a clean landing banks score and boost; contacting terrain before completion causes a crash. [Verifies: FR-12–FR-17]
- **AC-05 — Boost:** The HUD visibly gains boost after a successful trick landing. Activating non-empty boost consumes the meter, markedly increases speed, and displays a smooth trail; the effect ends on release or at empty. Boost assists traversal of generated flats or gaps. [Verifies: FR-18–FR-20]
- **AC-06 — Endless terrain and hazards:** Extended play does not encounter a fixed finish. The generator produces smooth slopes, moguls, cliff drops, ramp sequences, flat sections, and gaps, with difficulty increasing over distance. Illustrated rocks, trees, and crevasses occur, and collision with each produces the specified terminal outcome. [Verifies: FR-21–FR-25]
- **AC-07 — Weather:** During observed or debug-accelerated progression in one run, clear, fog, snow, and blizzard states all occur with smooth transitions and distinguishable visual treatments. Fog reduces forward visibility, snow changes handling, and blizzard applies both effects. [Verifies: FR-26–FR-30]
- **AC-08 — Day and night:** During observed or debug-accelerated progression, day, dusk, night, and dawn use distinct smoothly transitioning palettes. At night, visibility is reduced and the character has a localized light; approaching obstacles are visibly harder to detect than during day. [Verifies: FR-31, FR-32]
- **AC-09 — Character depth:** Character selection and Collection expose at least five genuinely distinct character sprites and animation styles, including one character for each required ability type. Testing each character demonstrates its stated effect. The extra-hit-point character survives one obstacle impact with feedback and ends the run on the next, while unfinished-trick crashes remain terminal. [Verifies: FR-33–FR-35]
- **AC-10 — Unlocks and records:** Meeting a documented score or distance target reports the newly unlocked character on Results and makes it selectable thereafter. After restarting the game, that unlock, best distance, and high score remain stored; subsequent lower results do not reduce either record. [Verifies: FR-36, FR-37]
- **AC-11 — Collection reference:** The Collection screen lists all characters with state, requirement, ability, and distinct artwork, and lists every trick with input, points, execution time, and requirement. Navigation into and out of the screen functions. [Verifies: FR-04]
- **AC-12 — HUD:** At 1280×720, score, distance, prominent boost fill, and trick/combo indicator are all present, readable, within bounds, and non-overlapping. Their treatment uses themed assets and controls rather than default widgets. [Verifies: FR-38, FR-39]
- **AC-13 — Visual feedback:** Frame-by-frame observation shows distinct trick animations, clean-landing sparkle, stumble reaction and shake, dramatic boost trail, weather particles, parallax backgrounds, continuous environmental transitions, and animated screen transitions. Each state is visually identifiable and none of the specified transitions is a one-frame snap. [Verifies: FR-25, FR-40, FR-42]
- **AC-14 — Art completeness:** All visible gameplay and menu elements share a cool snowy-adventure art direction. The character is a detailed animated sprite; terrain uses snow, ice, or rock texture; obstacles are illustrated; backgrounds have multiple mountain layers; and UI is styled. No default grey screen, unstyled default control, solid-colour character primitive, flat-line terrain, or visibly placeholder asset remains. [Verifies: FR-02, FR-33, FR-39, FR-41]
- **AC-15 — State reset and input boundaries:** A new run begins with clean run-local counters and states while retaining records and unlocks. Grounded trick input does not start a trick, airborne jump input does not create a second jump, and a settled landing clears the prior trick chain. A terminal crash captures results only once and disables further run scoring and control. [Verifies: FR-43–FR-45]
