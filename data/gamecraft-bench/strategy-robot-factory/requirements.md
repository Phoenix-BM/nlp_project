# Overview

Robot Factory is a complete, playable Godot 4 strategy micro-game set in a retro-futuristic robot factory. The player assembles a team from distinct robot chassis, programs each robot with ordered if/then behavior rules, places the team on a grid arena, and then watches both teams execute their programs autonomously and simultaneously. The product shall provide a polished end-to-end loop rather than a mechanics prototype: title screen, game-mode and challenge selection, workshop programming, tactical deployment, automated battle, results, progression, replay, and return/continue navigation shall all be functional.

The game shall be runnable as a Godot 4 project from `/workspace/game/` and shall launch without fatal errors in headless mode.

## Game Purpose

The game shall reward prediction, rule ordering, team composition, and positioning rather than direct control during combat. A player should be able to author a behavior such as “if an enemy is adjacent, attack; otherwise, if health is low, retreat; otherwise advance,” deploy that robot, and observe the robot consistently follow the first applicable rule on every turn. Because both sides reveal and execute their programs together, outcomes shall arise from the interaction of programmed behaviors, robot capabilities, placement, and terrain.

The campaign shall teach these systems through escalating playable challenges. Skirmish mode shall let the player freely test team builds against AI-controlled teams. The visual and audio presentation shall communicate a chunky industrial-factory setting through illustrated or pixel-art robots, textured floor tiles, mechanical animation, sparks, gears, steam, hazard markings, and industrial interface styling.

# Functional Requirements

## 1. Game Modes and Flow

- The title screen shall visibly identify the game as **Robot Factory** and provide access to Campaign, Skirmish, and an exit action where supported by the platform.
- Campaign shall present multiple selectable, playable challenges. Challenges shall escalate through materially different enemy formations, behaviors, terrain layouts, or newly introduced mechanics; they shall not be duplicate battles distinguished only by numeric stat changes.
- Initially available campaign content shall be clearly identified. Winning a challenge shall unlock its intended next challenge immediately in the same running session. Locked challenges shall be visibly distinguished and shall not start until unlocked.
- Skirmish shall allow the player to enter the workshop, create a team/program configuration, and battle an AI team without requiring campaign progression.
- The complete playable flow shall be: title or mode selection -> challenge/skirmish setup -> workshop programming -> deployment -> automated battle -> result screen -> next unlocked challenge, retry, or menu.
- Both victory and defeat shall be possible consequences of simulated combat. Results shall be calculated from the surviving teams, not selected in advance or triggered by a fixed script.
- Retry shall return to a state where the player can revise programming and placement to counter the observed opponent. Returning to the menu and continuing to an unlocked challenge shall not require relaunching the game.

## 2. Robot Chassis and Team Composition

- The playable roster shall include at least three mechanically and visually distinct chassis: **Heavy**, **Light**, and **Support**.
- Each chassis shall have a distinct illustrated or pixel-art silhouette, visible mechanical equipment/weaponry, and recognizable damage state. Chassis shall not be represented only by recolored geometric shapes, labels, or stat changes.
- Chassis shall differ in all of the following design dimensions: maximum HP, movement capability or speed, weapon/capability, battlefield role, and available instruction-slot count.
- Heavy robots shall have comparatively high HP and fewer instruction slots and shall function as durable front-line units.
- Light robots shall move faster than Heavy robots, have comparatively low HP, and shall function as mobile but fragile units.
- Support robots shall be able to heal an adjacent damaged ally and shall have stats and a silhouette that distinguish them from Heavy and Light robots.
- Every robot shall have between three and five ordered instruction slots, with the exact count determined by chassis. The workshop shall show each robot's chassis, HP/max HP, movement or speed, weapon/capability, and instruction-slot capacity.

## 3. Visual Rule Programming

- The workshop shall provide a visual rule-card or rule-slot interface for every selected robot. Each slot shall contain one condition selector and one action selector, presented as an explicit **IF [condition] THEN [action]** pair.
- The interface shall offer at least four distinct conditions, including **enemy in range**, **health below a displayed threshold**, and **ally adjacent**. Any additional condition shall test a clearly observable battle state and shall have a readable label and distinct icon.
- The interface shall offer at least five actions: **move forward**, **attack**, **turn**, **heal**, and **wait**. Retreat may also be offered as a separate movement action so that low-health retreat programs can be authored.
- Condition and action choices shall use themed, recognizable icons plus readable labels; the assigned rules shall remain visible as ordered cards rather than as raw debug text.
- The player shall be able to assign or replace both parts of every available slot before deployment. Changes shall be reflected immediately in the displayed robot program.
- At the start of each simulation turn, a living robot shall evaluate its rules from the first slot to the last and select the action belonging to the first true condition. Lower rules shall not run after a higher rule matches.
- The system shall define a deterministic fallback for a robot whose conditions are all false: the robot waits for that turn. Empty or incomplete slots shall not trigger actions.
- Identical battle states and programs shall produce consistent choices; neither player nor enemy behavior shall choose actions randomly.
- Different authored rule combinations shall cause visibly different decisions when their conditions differ, allowing the player to validate and refine a program.

## 4. Deployment and Arena

- After programming, the game shall enter a visually distinct deployment phase and display a clearly delineated factory-floor grid.
- The player shall manually place each player robot onto an unoccupied, legal cell on the player's half of the grid. Deployment shall reject enemy-half cells, occupied cells, walls, and any other explicitly non-traversable cell with visible feedback.
- The player shall be able to reposition a deployed robot before confirming readiness. Battle shall not start until all required player robots have legal positions and the player explicitly confirms deployment.
- Initial position shall have tactical consequences: front-line cells shall permit earlier exposure or engagement, while rear cells shall require additional movement or provide protection through distance and obstacles. The simulation shall use the selected cells as the actual starting positions.
- Player and enemy halves, legal placement cells, selected cells, occupied cells, and invalid targets shall be visually distinguishable.
- The arena shall contain mechanically active terrain with distinct illustrated appearances:
  - **Walls** shall block occupancy and movement/pathing and shall not be treated as traversable floor.
  - **Hazard tiles** shall visibly damage a robot according to a consistent rule when triggered; the HP change and hazard activation shall be shown.
  - **Repair stations** shall visibly restore HP to a damaged robot according to a consistent rule when triggered and shall never heal above maximum HP.
- Multiple authored arena layouts shall arrange walls, hazards, and repair stations differently so that routes, safe positions, and viable programs change between battles. Terrain shall not be decorative only.

## 5. Turn Simulation and Robot Actions

- After deployment is confirmed, battle shall run automatically. The player shall have no commands that directly move, turn, attack with, heal with, or otherwise control a robot during combat.
- Each turn shall have a shared evaluation phase followed by resolution: all living robots on both teams evaluate their programs from the same pre-resolution turn state, commit one action, and then have those committed actions resolved as the same turn.
- Resolution shall not give a team a systematic first-mover advantage. Valid opposing actions, including attacks that would destroy their actor during the same turn, shall still resolve for that turn when committed from the shared state.
- Movement shall update grid occupancy according to chassis movement capability, facing, terrain, and collision rules. Robots shall not finish in walls or outside the grid. Conflicting attempts to occupy the same cell shall use one consistent, team-neutral conflict rule and shall receive visible blocked/conflict feedback.
- Turning shall visibly change a robot's facing. “Move forward” shall use that facing, so turning and movement order materially affect later behavior.
- Attack shall require the target to satisfy the robot's weapon range and targeting rules. A successful attack shall reduce target HP by the weapon's defined damage and shall visibly connect attacker and target through mechanical motion, a projectile or strike effect, sparks, and HP-bar change.
- Heal shall require a valid damaged ally within the healer's supported range; Support robots shall be able to heal adjacent allies. Healing shall visibly identify source and target and shall not increase HP beyond the target's maximum.
- Wait shall preserve the robot's position and facing while providing a visible wait/current-action indication.
- Terrain effects shall be applied at a documented, consistent point in every turn and shall participate in simultaneous resolution without depending on team order.
- Battle playback shall be paced so a viewer can distinguish turn boundaries, each robot's selected rule/action, movement, attacks, healing, terrain triggers, damage, and destruction.

## 6. Health, Destruction, and Round End

- Every robot shall have current and maximum HP. Current HP shall decrease by resolved attacks and damaging hazards, increase through valid healing/repair effects, and remain clamped between zero and maximum HP.
- A robot whose HP reaches zero shall be destroyed, shall cease participating after the current simultaneous resolution completes, and shall be removed from active grid occupancy.
- Destruction shall have a clearly visible explosion or mechanical breakdown effect with sparks/debris and a recognizable destroyed/damaged visual state.
- After each turn resolves, the game shall test whether either team has any living robots. The round shall end when all robots on one side are destroyed.
- If only the enemy team has no living robots, the result shall be victory; if only the player team has no living robots, the result shall be defeat. If simultaneous resolution eliminates both teams, the game shall present an explicit draw result rather than arbitrarily awarding either side a win.

## 7. Enemy Programming and Counter-Play

- Every enemy robot shall use an ordered rule program governed by the same condition evaluation and action-resolution principles as player robots.
- Different enemy units or encounters shall use materially different strategies, such as aggression, low-health retreat, ally protection/healing, or positional defense. Enemy behavior shall not be random and all enemies shall not share one identical program.
- During battle, enemy actions and current-action indicators shall make the effects of enemy rules observable. The result/replay experience shall expose enough information about decisive enemy behavior for the player to revise rules or placement on retry.

## 8. Battle HUD, Feedback, Replay, and Results

- During battle, every active robot shall have a readable team identity and visible current/max-HP representation or HP bar. Player and enemy robots shall be distinguishable by more than a text label alone.
- A current-action indicator shall show what each robot is doing, and the selected/matched rule shall be highlighted or otherwise associated with that action during execution.
- Movement shall use visible mechanical motion between cells; attacks shall show strikes/projectiles and sparks; healing shall show a distinct repair effect; damage shall show impact feedback and HP reduction; destruction shall show an explosion; and blocked actions shall show why no movement/action occurred.
- The simultaneous nature of a turn shall be legible through shared turn staging, synchronized intent/action cues, or an equivalent presentation that does not look like alternating player/enemy turns.
- The result screen shall display Victory, Defeat, or Draw and shall show per-robot performance statistics. At minimum, statistics shall include damage dealt, damage taken, healing performed, and survival/destruction status; values shall be accumulated from the battle that just occurred.
- The result screen shall present replay highlights of the completed battle. Highlights shall use captured battle events or replay data and shall identify notable real events such as destructions, high-damage attacks, or significant heals rather than displaying unrelated canned text.
- From results, the player shall be able to retry, continue to the next unlocked campaign challenge when applicable, or return to the relevant menu.

## 9. Visual and Audio Presentation

- Robots, arena, workshop, menus, HUD, results, terrain, and effects shall share one coherent retro-futuristic industrial visual language. Default Godot controls, plain colored shapes, untextured geometry, and mixed placeholder art shall not be the shipped presentation.
- Robot artwork shall show recognizable mechanical characters, distinct chassis proportions, visible weapons/tools, facing, and damage states.
- Arena cells shall use authored textured factory-floor art with details such as metal grating, hazard stripes, plates, seams, oil stains, or wear. Walls, hazards, and repair stations shall each have immediately distinguishable illustrated or pixel-art assets.
- Interface elements shall use styled industrial panels, frames, rule slots, buttons, selectors, status panels, condition/action icons, menu treatments, and result cards. Text and icons shall maintain sufficient contrast and size to be read during normal play.
- Workshop, deployment, battle, and results shall be compositionally distinct while remaining visually coherent, and each phase shall have an explicit heading or state indicator.
- Robots shall animate with mechanical movement. Attacks, healing, damage, and explosions shall have distinct animation/effect treatments. The arena shall include ambient industrial animation such as steam vents, blinking machinery lights, moving gears, or equivalent factory activity that does not obscure gameplay.
- Sound shall reinforce UI selection, mechanical movement, attacks, repairs, damage, destruction, victory, and defeat. Music and ambience shall support the factory tone, and repeated effects shall not prevent critical battle feedback from being heard.

## 10. Robustness and Boundary Behavior

- The interface shall prevent starting a battle with illegal or incomplete required deployment state and shall explain the blocked requirement onscreen.
- Rules with no valid target shall fail safely without changing an unintended robot or cell; the acting robot shall visibly perform no action for that turn.
- No action shall move a robot outside the grid, through a wall, onto an illegally occupied destination, heal above maximum HP, or allow a destroyed robot to act on a later turn.
- Phase transitions and repeated retries shall reset battle-only state, statistics, effects, and HP while retaining the player's applicable program choices and unlocked campaign progress.
- Buttons and selectors shall provide visible hover/focus/pressed/selected/disabled states, and essential flow actions shall remain usable with mouse input.

# Acceptance Criteria

The implementation is accepted when all of the following observable checks pass. Bracketed identifiers provide traceability to `tests/rubric.json`.

1. **Build and complete loop [BUILD, M5]:** `godot --headless --path /workspace/game --quit-after 5` exits successfully without fatal errors. From the title screen, a tester can enter Campaign or Skirmish, program and place a team, watch a battle reach a computed result, then retry, return to a menu, or enter an unlocked next challenge without relaunching. Both victory and defeat can be produced through gameplay.
2. **Rule authoring [M1, D2, V1]:** A tester can select a robot and visually fill its three-to-five ordered IF/THEN slots. At least four conditions—including enemy in range, low health, and ally adjacent—and at least five actions—including move, attack, turn, heal, and wait—are available as readable themed cards/icons. In battle, the first true rule runs, lower rules are skipped, and changing rule order or choices changes observable behavior.
3. **Tactical deployment [M2]:** A tester manually positions all player robots on legal cells on the player half, can revise positions before confirming, cannot place on illegal/occupied cells, and sees those exact positions used in battle. Front and rear placement demonstrably alter time to contact, exposure, or protection.
4. **Simultaneous autonomy [M3]:** Once battle begins, direct robot controls are unavailable. Both teams evaluate from a shared turn state and resolve committed actions without a team-first advantage; a robot validly committing an attack can complete it even if destroyed by an opposing attack in that same turn. Robot choices follow their displayed ordered programs.
5. **Health and outcome [M4]:** Attacks visibly reduce HP, healing cannot exceed maximum HP, zero-HP robots visibly explode/break down and no longer participate, and elimination of a team ends the round with the appropriate Victory, Defeat, or simultaneous-elimination Draw result.
6. **Distinct chassis [D1, A2]:** Heavy, Light, and Support are playable and have visibly different authored mechanical silhouettes, weapons/tools, damage states, HP, movement capability/speed, roles, and instruction capacities. Heavy is durable with fewer slots, Light is faster and fragile, and Support can heal an adjacent ally.
7. **Campaign depth [D3]:** Multiple selectable campaign challenges are playable. Progression unlocks in-session after victory, and successive challenges introduce materially different mechanics, enemy configurations/strategies, or terrain arrangements rather than only changing displayed statistics.
8. **Counterable AI [D4]:** Enemy robots use deterministic ordered programs, and at least two encounters or enemy roles demonstrate different strategies. Current actions and replay/results evidence allow a tester to identify enemy patterns and counter them on retry.
9. **Functional terrain [D5, A3]:** Multiple authored factory layouts contain illustrated walls, hazard tiles, and repair stations. Walls alter movement/pathing, hazards visibly inflict damage, repair stations visibly restore HP, and changed arrangements alter viable routes or positions.
10. **Readable battle state [V1, V2]:** The grid, occupancy, teams, terrain, phase, robot HP, and current actions are readable at a glance. Workshop stats and assigned rules remain understandable without raw debug displays; player/enemy units and all terrain types are visually distinct.
11. **Action feedback [V3, A5]:** A tester can visually identify moving, turning, attacking, healing, waiting, taking damage, being blocked, and being destroyed. Mechanical animation, projectiles or strikes, sparks, repair effects, explosions, and shared turn staging make both the action and simultaneous resolution clear. Ambient factory animation is visible without masking game state.
12. **Results and replay:** Results report actual per-robot damage dealt, damage taken, healing, and survival status. Replay highlights refer to events that occurred in the completed battle, and all result navigation actions work.
13. **Cohesive shipped presentation [A1, A4]:** Title, workshop, deployment, battle HUD, terrain, robots, and results use coherent authored retro-futuristic factory art and styled industrial controls. The shipped view does not rely on default Godot grey widgets, raw rectangles/text, plain grids, untextured shapes, or placeholder assets for core presentation.
