# Overview

Relic Pinball is a compact, polished pinball/brick-breaker roguelite built in Godot 4. A run sends the player through a sequence of cursed mechanical pinball chambers. In each chamber, the player launches a physically simulated ball, operates left and right flippers, breaks target banks, and triggers mechanisms. Clearing a chamber presents a choice of relics whose persistent, stackable effects visibly alter subsequent play. Layouts and hazards escalate toward a boss chamber, after which the run ends in victory or defeat and can be restarted without relaunching the application.

The shipped game shall run at 1280x720 and use an original, coherent “arcane arcade machine” presentation: brass rails, reflective glass, carved stone targets, luminous magical pieces, bright impact effects, and responsive mechanical animation. Gameplay objects and interface components shall use authored sprites, illustrations, textures, icons, frames, or equivalent designed assets rather than relying on default Godot controls, untextured geometry, solid-color primitives, or debug labels as the final presentation.

## Game Purpose

The game shall provide a complete vertical-slice run in which physical ball control, readable table objectives, escalating chamber rules, and persistent relic combinations produce meaningful variation. The core tension shall come from timing flipper strikes to prevent drains while aiming the ball toward targets and mechanisms. The player shall be able to understand the current objective, see how every collision changes the board, recognize every active relic effect, complete or lose a run, and immediately try again.

# Functional Requirements

## 1. Application and Game Flow

- The Godot 4 project shall be located at `/workspace/game/` in the delivered runtime environment and shall launch without fatal errors.
- Launching the game shall display a styled title screen containing the name “Relic Pinball,” a clearly actionable start control, and pinball-table artwork that includes at least one visible magical ball or relic motif.
- Activating Start shall begin a run and enter the first playable chamber without requiring a debug command, scene jump, or application restart.
- The connected run flow shall be: title screen → playable chamber → relic choice after a non-final chamber is cleared → a visibly different and more difficult chamber → boss chamber → victory result. Exhausting the run’s ball/life allowance at any playable chamber shall instead lead to defeat.
- Table simulation and player controls shall pause or stop while a relic-choice screen, transition, or result screen is active.
- Both victory and defeat shall use styled result screens or overlays. Each shall clearly identify the outcome and provide controls to retry a fresh run and to return to the title screen, without restarting the application.

## 2. Player Controls and Ball Lifecycle

- The game shall expose and visibly communicate actions for Start/confirm, ball launch, left flipper, right flipper, and menu selection. The left and right flippers shall be independently controllable.
- At the start of a chamber or after a recoverable loss, a ball shall be visibly staged for launch. Launch input shall propel it into the bounded playfield with nonzero velocity.
- A launched ball shall move continuously under real-time physics. It shall collide with and bounce from authored table boundaries, rails, flippers, and applicable table objects rather than following a sequence of scripted positions.
- Each flipper shall visibly rotate or swing when its input is pressed, return when released, and transfer an impulse that can materially redirect the ball. Neither flipper may automatically catch every incoming ball.
- The lower playfield shall contain a visually identifiable drain. A ball crossing it shall be lost. If the run has another ball/life available, play shall reset to the launch state; otherwise, the game shall halt table play and show defeat.
- Multiball or split-ball effects may put multiple balls in play. The loss is resolved only when no active ball remains; the game shall not end while another active ball is still on the table.

## 3. Core Table Physics and Collision Responses

- Every playable table shall be deliberately composed as a pinball board, including an enclosed playfield, side rails or rebound walls, two flippers, an open drain, target banks, lanes, mechanisms, and decorative surface detail. HUD elements shall remain outside or clearly layered above the active collision area.
- A wall or rail hit shall reflect the ball according to the contacted surface.
- A bumper hit shall apply a stronger outward kick than an ordinary wall bounce and shall visibly pulse or animate.
- A destructible brick or target hit shall award score or objective progress and change that object’s visible state. Multi-hit targets shall show at least an intact and damaged/cracked state before breaking or becoming disabled.
- The game shall contain at least six mechanically distinct table-element or target classes across the run, and at least four shall coexist on one playable table. The set shall include walls/rails, standard destructible targets, armored or multi-hit targets, kick bumpers, and at least three interactive mechanisms from Section 4. Purely decorative objects and color-only duplicates do not count as distinct classes.
- Collision classes shall have materially distinguishable consequences; at minimum, walls/rails bounce, bumpers kick, and targets crack, break, or disable. Score shall be awarded as a consequence of visible contact, not as an unrelated timer or scripted counter.

## 4. Interactive Mechanisms

- At least three different interactive mechanisms shall be present and triggerable during the run. At least one playable chamber shall make their interaction relevant to its objective or ball routing.
- A switch-and-gate mechanism shall let ball contact activate a switch and change a corresponding gate from visibly closed/blocking to visibly open/passable, with animation and an activation cue.
- A spinner mechanism shall rotate when struck or passed, visibly build a multiplier or charge value, and apply the displayed scoring consequence to subsequent qualifying hits.
- A paired portal mechanism shall visibly warp an entering ball to the paired exit while preserving playable motion and preventing immediate re-entry loops. Entry and exit shall have distinct activation effects so the relocation is readable rather than appearing to be an unexplained teleport.
- Additional mechanisms may include locks that start multiball, lanes or rails that redirect the ball, and jackpot holes that capture and relaunch it. Any included mechanism shall show an identifiable inactive state, an animated activation, a changed active state where applicable, and a gameplay consequence.

## 5. Objectives, Score, and HUD

- Each chamber shall present a concise visible objective tied to target clearing or mechanism activation. Objective progress shall update immediately after the causal collision and shall also be visible on the table through cleared, cracked, lit, unlocked, or disabled object states.
- Clearing the stated objective shall end active chamber play and begin a styled chamber-clear transition. Non-final clears shall lead to the relic choice; clearing the boss objective shall lead to victory.
- A persistent in-play HUD shall show current score, chamber/progression position, remaining balls/lives, the current objective and its progress, and the active relic row. A current multiplier or mechanism charge shall be shown whenever relevant.
- Score changes shall be accompanied by readable feedback at or near the collision, such as an animated score popup, and the HUD total shall update consistently with it.
- The board state and run state shall not reset when opening the relic choice. Starting the next chamber may reset chamber-specific targets and mechanisms but shall retain score and all collected relics.

## 6. Chamber Progression and Difficulty

- A run shall contain multiple playable chamber layouts, including a final boss chamber. Later layouts shall visibly change the arrangement of targets, rails, mechanisms, and/or hazards rather than reusing the same board with only larger numeric requirements.
- Difficulty shall rise through observable playfield changes, such as denser or armored target banks, tighter drain geometry, more demanding ball routes, hazard bumpers, locked lanes, or more complex objective sequences.
- New or changed chamber content shall use distinct authored visual assets or visibly different authored configurations; a name label or palette swap alone does not constitute a new layout or element.
- The boss chamber shall introduce a visible special rule that changes player decisions beyond merely increasing a target’s health or required score. The rule shall use table objects and feedback—for example, boss armor that can be damaged only while a timed shield is disabled by switches, or locked lanes that require an ordered mechanism sequence.
- The boss objective, rule state, and vulnerability/progress state shall remain visible in the table and HUD. Successfully satisfying the rule and clearing the boss shall produce victory; losing all balls first shall produce defeat.

## 7. Relic Choice, Persistence, and Effects

- Clearing each eligible non-final chamber shall display a styled reward screen containing at least three simultaneously selectable relic cards.
- Every relic card shall contain a unique authored icon or portrait, a relic name, and concise rule text that states its gameplay effect. Cards shall have clear normal, focused/hovered, and selected feedback and shall remain readable at 1280x720, including cards with the longest supported name and rule text.
- Selecting one card shall add that relic to the persistent active relic row, close the reward screen, and advance to the next chamber. The unselected cards shall not be granted.
- Collected relics shall persist through all later chambers in the same run and stack with other collected relics. A fresh retry shall reset the relic loadout.
- The game shall implement at least three relics with functionally different, observable effects during table play. The implemented set shall cover different interaction categories rather than being only generic score modifiers—for example: creating additional balls, piercing or damaging targets via a fire trail, magnetically curving the ball toward metal targets, altering flipper/ball movement, charging bumpers, or leaving scoring echoes.
- Each active effect shall be represented both by its icon in the active relic row and by visible in-play behavior or VFX. Text claiming an effect without a corresponding physics, targeting, scoring, or table-interaction change is insufficient.
- Simultaneously active relics shall combine predictably: each retained relic continues to apply unless its rule explicitly limits its duration or trigger, and no choice shall silently remove a previously collected relic.

## 8. Feedback, Readability, and Presentation

- At 1280x720, the ball, both flippers, drain, targets, bumpers, mechanisms, hazards, and relic effects shall be visually distinct at normal play speed. Gameplay objects shall not be hidden by the HUD or overlap one another in a way that obscures their state.
- The ball shall have a readable silhouette and smooth motion, with a multi-frame trail or equivalent motion cue that allows its trajectory to be followed against the table surface.
- Flipper motion, bumper kicks, target damage, target destruction, mechanism activation, relic effects, chamber transitions, and reward selection shall use multi-frame animation or VFX rather than only instant state swaps.
- Multiple collision types shall provide localized, visually differentiated feedback using authored combinations of sparks, particles, flashes, pulses, debris, screen shake, trails, and score bursts. Feedback shall persist long enough to be perceived across multiple rendered frames without hiding the ball.
- Menus, HUD panels, overlays, relic cards, and result screens shall share a coherent arcane-mechanical palette, typography, iconography, frames, line weights, spacing, and animation timing. Text shall remain legible and controls unambiguous at 1280x720.
- The ball, flippers, rails, glass/table surface, stone targets, mechanisms, relic icons, boss elements, and UI shall form one original visual language. Final screens shall not expose raw default Godot widgets, debug text, placeholder graphics, or mismatched asset styles.

## 9. State and Boundary Conditions

- A chamber clear and a ball drain shall be mutually exclusive outcomes for the same resolved physics event. Once a chamber is cleared, drain processing shall not consume another ball.
- Target health and mechanism state shall not process duplicate hits after an object is destroyed, disabled, or removed.
- Portal exits, relaunches, and split/multiball spawning shall place balls in valid, unobstructed table positions with playable velocity.
- Input outside active table play shall not move flippers or launch balls. Repeated confirm input shall not select multiple relics, start overlapping transitions, or create duplicate runs.
- All overlay transitions shall preserve a single authoritative run state. Retry shall create a clean initial score, chamber, ball/life allowance, mechanism state, and relic loadout; return-to-title shall leave no active table simulation underneath the title screen.

# Acceptance Criteria

The game is accepted when all of the following can be observed in the built project at 1280x720:

- **BUILD:** `godot --headless --path /workspace/game --quit-after 5` exits with code 0 and reports no fatal error.
- **M1:** From a visible launch state, input sends a non-decorative ball moving continuously around a bounded authored table; it bounces from table surfaces and can visibly drain.
- **M2:** Independent left and right inputs visibly animate their flippers, and ball contact with a moving flipper changes the ball’s trajectory enough to make saves and aimed shots possible.
- **M3:** In live play, at least three collision classes have visibly and mechanically different responses, including rail bounce, bumper kick, and target damage/destruction.
- **M4:** Contact with a target visibly changes its intact/cracked/cleared state and updates score or objective progress; cleared targets no longer behave as intact targets.
- **M5:** One uninterrupted table session demonstrates launch, player flipper contact, multiple physical collisions, objective progress or target clearing, score feedback, and either recovery after a drain or progression out of the chamber.
- **D1:** The run contains at least six distinct functional table-element/target classes, with at least four visible together on one live board; their identity is communicated by distinct authored game-piece art, not labels or color swaps alone.
- **D2:** At least two non-identical playable layouts plus a final boss layout are reachable through normal run flow, and later play visibly increases pressure through layout, mechanism, hazard, target, or objective changes.
- **D3:** A switch/gate, spinner/multiplier, and paired portal can each be triggered. For each, a tester can observe an animated activation, a before/after state where applicable, and its stated routing, scoring, or relocation consequence.
- **D4:** A chamber clear leads to a reward view with at least three selectable cards, each showing a distinct icon/portrait, name, and concise rule; selecting a specific card grants that card rather than acting as a generic Continue control.
- **D5:** The selected relic appears in the active relic row in the next chamber and causes a visible gameplay change that persists for the remainder of the run.
- **D6:** Across one run or repeated runs, at least three relics can be selected and verified to produce functionally different physics, targeting, scoring, ball-count, or table-interaction effects.
- **D7:** The boss presents a visible special rule requiring a mechanism, timing window, route, or sequence before damage/progress can be made; simply hitting a higher-health version of a normal target is not sufficient.
- **V1:** A tester can navigate title → play → reward → later play → result using only shipped controls and without debug access or application restart.
- **V2:** Both winning and exhausting the run allowance stop table play, show distinct styled outcome screens, and provide working Retry and Return to Title actions.
- **V3:** During live play, all critical objects, states, effects, and the drain remain distinguishable at 1280x720 and the HUD does not obscure the ball path or table objective.
- **V4:** Collision feedback remains visible across multiple frames and differentiates several events through ball trails, flipper motion, sparks/particles, bumper pulses, target cracks/flashes, debris, score popups, or restrained screen shake.
- **V5:** Title controls, HUD values, objective text, active relics, relic cards, overlays, and result actions are readable, styled, non-overlapping, and unambiguous at 1280x720, including the longest relic text used by the game.
- **A1:** Title, tables, targets, ball, relics, HUD, boss, and results share an original and consistent arcane-arcade palette, typography, iconography, spacing, line treatment, animation timing, and effects, with no placeholder or default-widget-dominated screen.
- **A2:** Each table reads as a deliberately authored arcade board with glass/surface treatment, rails, flippers, bumpers, target banks, lanes, mechanisms, drain, and background details rather than loose primitives on an empty field.
- **A3:** Relics and target types are identifiable designed pieces with unique icons/forms, consistent frames and energy treatment, and clear inactive, damaged, active, selected, or cleared states where relevant.
- **A4:** Smooth ball and flipper movement, multi-frame impact/relic effects, and animated chamber/reward transitions visibly reinforce gameplay outcomes and run progression.
