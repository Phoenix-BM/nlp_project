# Overview

Sports Skateboard Park is a polished, self-contained Godot 4 micro-game centered on momentum, trick chaining, clean landings, career progression, and custom park creation. The complete experience shall be accessible in one application run: title screen, park selection, skating sessions, career goals, trick and park unlocks, and a grid-snapped park editor whose creations can be played immediately.

The game shall use a consistent bold urban/street-art presentation. Parks, skater art, obstacles, effects, and interface panels shall look intentionally related and shall not appear as raw Godot controls, uniform-color placeholders, or incompatible asset styles.

## Game Purpose

The player shall build speed through terrain, jump, perform and combine tricks, and manage the risk of landing in order to earn high scores. The intended emotional arc is flow followed by landing tension: successful linked tricks raise a visible multiplier and potential combo value; a clean landing banks that value, while a bail discards it. Career goals provide directed mastery and unlock additional tricks and progressively larger parks. The park editor extends the loop by allowing players to assemble and immediately skate custom layouts.

# Functional Requirements

### Application and navigation

- The project shall be a Godot 4 game located at `/workspace/game/` and shall launch without fatal errors using `godot --headless --path /workspace/game --quit-after 5`.
- The initial screen shall be a title screen showing the name **Sports Skateboard Park** in a graffiti or spray-paint visual treatment over a non-default skate-park background that includes a half-pipe silhouette or equivalent illustrated skate imagery.
- The title screen shall include an interactive wheel-shaped Play button. Activating it shall transition to park selection.
- Park selection shall show all three career parks, their names, visual previews or thematic representations, and their locked, unlocked, or completed state. Selecting an unlocked park shall start its skate session; selecting a locked park shall not start it and shall visibly state its unlock condition.
- The player shall be able to reach the career goals list, trick list, and park editor through labeled navigation controls. From gameplay and editor playtesting, the player shall be able to return to the appropriate menu without restarting the application.
- Every screen change shall use a brief animated fade rather than a hard cut.

### Parks and progression

- The game shall provide at least these three visually and structurally distinct career parks:
  - **Street Course:** a street-themed layout containing usable rails, stairs, and ledges.
  - **Vert Ramp:** a vert-themed layout containing usable half-pipes and bowls.
  - **Mega Park:** a larger combined layout containing street, vert, and other obstacle elements from the first two parks.
- The parks shall differ in obstacle placement, traversal profile, background treatment, surface illustration or texture, and accent palette while remaining within one coherent urban/street-art style.
- Parks shall unlock progressively. On a fresh progression state, the Street Course shall be playable and the Vert Ramp and Mega Park shall be locked. Completion of displayed career-goal requirements shall unlock later parks in sequence.
- A newly unlocked park or trick shall produce visible unlock feedback, and its locked state shall update immediately in the park or trick list.
- Progress earned during a session shall remain available while navigating among game screens during the same application run.

### Skating and terrain physics

- During a skate session, left and right movement input shall propel and steer the skater along the terrain using momentum rather than a fixed movement speed.
- The skater's speed shall visibly increase while traveling downhill and decrease while traveling uphill. Coasting and directional input shall affect velocity continuously rather than teleporting or snapping the skater.
- Jump input while grounded shall launch the skater into the air. Gravity shall pull the skater back toward terrain.
- Landing aligned with a ramp or surface shall preserve forward momentum and allow continued skating. The skater shall respond to the angle and contour of ramps, bowls, and other rideable terrain.
- The skater shall have a recognizable illustrated or sprite-based body and skateboard, with smooth multi-frame or tweened rolling motion and terrain-responsive orientation. The skater shall not be represented by a plain geometric primitive.
- Current motion, airborne state, landing, and loss of control shall each be visually distinguishable.

### Trick system

- The game shall support at least five named tricks across all progression states and all three of these categories:
  - **Flip tricks:** initiated with tap-based trick input while airborne.
  - **Grind tricks:** initiated with grind input while the skater is close enough to a rail or grindable ledge.
  - **Grab tricks:** initiated and sustained by holding grab input while airborne.
- Trick controls shall support button combinations and shall be presented to the player in the trick list or an in-game controls reference. Input mappings shall identify jump, movement, and the inputs for all three trick categories.
- A trick shall activate only when its context is valid. In particular, an aerial trick requires the skater to be airborne, a grind requires proximity and alignment to a grindable object, and a grab lasts only while airborne and held.
- Every successful trick shall display its name as an animated on-screen popup and play a distinct multi-frame or tweened skater animation. Grind tricks shall visibly attach movement to the rail or ledge and emit animated grind sparks.
- The trick list shall show every trick, its category, its control combination, point value, and whether it is locked or unlocked.
- At least one trick shall initially be locked. Completing career goals shall unlock additional tricks; unlockable tricks shall use more complex input or execution conditions and award more base points than simpler starting tricks.
- Input for a locked trick shall not award that trick or its points.

### Combo, scoring, landing, and bail rules

- Starting a valid trick shall begin a combo if none is active. Completing additional valid tricks before the combo resolves shall extend the same combo, increase its chain length, and increase its score multiplier.
- Each completed trick shall add its base points to the unbanked combo. The displayed potential score shall reflect the unbanked trick points and current multiplier.
- The gameplay HUD shall continuously show total banked score, active combo chain length, active multiplier, potential combo score, and current trick-name feedback.
- A clean landing shall end the active airborne or grind sequence, add the potential combo score to the total banked score, and then reset the chain length, multiplier, and potential score for the next combo.
- A bail shall discard the entire active combo without adding its potential score to the banked total, then reset the chain length, multiplier, and potential score. A bail shall play a smooth tumble animation and clearly communicate that the combo was lost.
- Invalid or mistimed execution that causes loss of control, including an unaligned landing, shall produce a bail rather than silently banking the combo.
- A clean landing shall produce a visible landing-impact animation or effect and a banking popup. Combo and score popups shall animate into and out of view rather than appear or disappear in a single frame.
- After landing or bailing, the player shall regain skating control and be able to build speed and attempt another combo without reloading the park.

### Career goals

- Every career park shall have one or more specific, machine-detectable goals. Across the game, goals shall include all of the following challenge forms: a target score or single-combo score, a required ordered trick sequence, and a park-specific traversal feat or time-limited objective.
- The goal set shall include recognizable implementations of these source challenges: **Score 10,000 in one combo**, **Land a kickflip to grind**, and **Complete a full pipe rotation**. Each shall be assigned to a park whose geometry supports it.
- A goals list shall show goals grouped by park, a precise objective description, completion state, and the park or trick reward granted for completion. Current-session objectives shall also be viewable during skating without ending the session.
- Goal progress shall update from actual gameplay events. A score goal shall use a successfully banked score or combo as stated; a sequence goal shall require the named tricks in the displayed order and a clean landing; a traversal goal shall require completion of the defined movement before a bail or timeout.
- A completed goal shall remain marked complete during the current application run and shall grant its displayed reward exactly once.
- When a goal is completed, an animated notification shall identify both the completed goal and any newly unlocked trick or park.

### Park editor and custom park play

- The park editor shall present a visible placement grid and a palette containing at least three distinct functional element types: ramp, rail, and obstacle. The obstacle type shall be visibly distinct from the ramp and rail, such as a ledge, stair set, or block.
- The player shall be able to choose an element type and place multiple instances into the editable park area. Each instance shall snap to valid grid positions rather than remain at arbitrary coordinates.
- The editor shall provide a way to remove a selected or indicated placed element and shall prevent placement outside the editable area.
- Placed ramps shall provide rideable sloped terrain, rails shall support grind tricks, and placed obstacles shall provide physical traversal, collision, or trick opportunities appropriate to their displayed form. They shall not be decorative-only images.
- A labeled Play or Test control shall immediately start a skate session using the current custom layout, without requiring an application restart or external save/import step.
- The custom session shall use the same momentum, jumping, trick, combo, scoring, landing, and bail systems as career parks. The player shall be able to return to the editor with the current layout still present during the same application run.

### Visual and animation requirements

- Park surfaces shall use illustrated or textured treatments with visible construction details on ramps, rails, ledges, stairs, half-pipes, and bowls; playable geometry shall remain visually readable against its background.
- Score, combo, goals, trick list, park cards, buttons, and editor palette shall use themed panels, typography, colors, and interaction states rather than raw default Godot widgets.
- The overall palette shall be bold and energetic, with recurring street-art motifs and consistent line, shading, and texture treatment across character, environment, effects, and interface.
- Rolling, aerial trick rotations, grabs, grind motion and sparks, landing impact, bail tumble, combo popup, unlock notification, and screen fades shall each animate over multiple rendered frames. None of these events shall be conveyed solely by an instantaneous pose or state swap.

# Acceptance Criteria

The implementation is accepted when all of the following observable checks pass:

1. **Build — BUILD:** From `/workspace/game/`, the prescribed headless Godot command exits with code 0 within its run window and reports no fatal project errors.
2. **Navigation and title — V2, A1, A4:** A fresh launch opens the styled Sports Skateboard Park title screen. Its wheel-shaped Play button works, the title background contains illustrated skate imagery, and fades connect title, selection, gameplay, goal/trick views, and editor flows without restarting.
3. **Momentum loop — M1, V1:** In a playable park, the skater accelerates downhill, loses speed uphill, rolls smoothly, jumps under gravity, and retains meaningful forward momentum on a clean ramp landing. Terrain slope observably changes speed; movement is not constant-speed.
4. **Tricks — M2, D3:** The trick list contains at least five named tricks spanning flip, grind, and grab categories, with at least one locked trick. Valid aerial, rail-proximity, and held-air inputs execute their corresponding categories with distinct animated poses and name popups; a grind also produces sparks.
5. **Combo resolution — M3, V1:** Performing two or more valid linked tricks increases both chain length and multiplier and updates potential score. A clean landing animates, banks the potential score, and resets the combo. Repeating the sequence and bailing animates a tumble, leaves banked score unchanged, and resets the combo.
6. **Career park depth — D1:** Park selection exposes Street Course, Vert Ramp, and Mega Park. Their layouts, obstacle sets, and visual themes are visibly different. On fresh progress only Street Course is available; displayed accomplishments progressively unlock Vert Ramp and then Mega Park.
7. **Goals and rewards — D2, D3:** Every park has displayed goals with status and named rewards. Gameplay can complete score, ordered-sequence, and traversal or timed goals, including the three explicitly named challenges. Completion changes status, displays feedback, and unlocks a trick or park that was previously shown as locked.
8. **Editor — D4:** The editor places at least a ramp, rail, and third obstacle type on visible snapped grid positions and can remove a placed item. Starting a test immediately loads that layout; the ramp is rideable, the rail grindable, and the obstacle physically functional. Returning to the editor preserves the layout for the current run.
9. **Connected full game — V2:** Without closing or restarting the application, a player can proceed from title to park selection, skate and bank a combo, complete a goal, observe a trick or park unlock, enter the park editor, place elements, test the custom park, and return to navigation.
10. **Presentation — A2, A3:** Screenshots of each major screen show one coherent urban/street visual language; parks are not uniform fills, the skater is recognizable with distinct poses, obstacles have visible detail, and primary UI controls and panels are themed rather than default widgets.
11. **Animation polish — A4:** Observing rolling, a trick rotation, a grind, landing, bail, combo popup, and a screen transition shows temporal animation across multiple frames for each event, with grind sparks, landing impact, bail tumble, popup motion, and fade transitions all present.
