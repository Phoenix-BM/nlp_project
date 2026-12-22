# Overview

Strategy: Skirmish is a complete, single-player dark-fantasy tactical micro-game for Godot 4. The game presents an authored sequence of title screen, tactical briefing, grid battle, and outcome screen without requiring an application restart. Its visual language must use a limited, high-contrast palette and cohesive illustrated or textured assets so that it reads as a polished vertical slice rather than a prototype.

The player controls a small squad of specialists against a numerically superior enemy force. Play is turn-based. On the player phase, the player selects units, evaluates highlighted movement and attack opportunities, and commits actions. The End Turn command begins an autonomous enemy phase in which enemies pursue, flank, or attack the squad. Units retain damage during the battle, deaths are permanent for that battle, and play ends when either faction has no surviving units.

## Game Purpose

The game must create the experience of grim tactical survival: positioning is consequential, squad members cannot be replaced during a battle, enemies apply visible pressure, and victory should feel like a narrow success against unfavorable numbers. Tactical decisions must arise from specialist differences, enemy variety, terrain or another battlefield system, and at least two distinct battle setups.

# Functional Requirements

## Application flow and navigation

- **FR-FLOW-01 — Title screen:** Launching the project shall show a styled title screen that establishes the dark-fantasy tone and provides an obvious command to begin the game.
- **FR-FLOW-02 — Briefing:** Beginning the game shall show a styled tactical briefing before the battlefield. The briefing shall state the squad's objective, the threat, and the consequence of failure, and shall provide an obvious command to enter battle.
- **FR-FLOW-03 — Continuous flow:** Title, briefing, battle, and result states shall transition within one running application. Transitions shall use a fade, tween, or equivalent authored motion rather than an unexplained hard cut.
- **FR-FLOW-04 — Scenario availability:** At least two distinct battle layouts or scenario setups shall be reachable through normal game navigation. They may be selected explicitly or encountered in an authored sequence.
- **FR-FLOW-05 — Result navigation:** A battle result screen shall identify victory or defeat and provide functional controls to retry the concluded battle and return to the title screen. Neither action may require relaunching the application.

## Battlefield and tactical state

- **FR-GRID-01 — Grid:** Each battle shall use a visible cell grid. Every cell shall have an unambiguous gameplay classification such as walkable, blocked, or hazardous, as applicable to the scenario.
- **FR-GRID-02 — Occupancy:** A living unit shall occupy one cell. Living units and blocking terrain shall prevent movement through or onto their cells unless an explicitly presented ability overrides that rule. A dead unit shall vacate its cell and cease blocking it.
- **FR-GRID-03 — Distinct layouts:** The two or more battle setups shall differ in obstacle placement, starting positions, enemy composition, or a combination of these. The differences shall change available routes or tactical priorities, not merely names, colors, or background art.
- **FR-GRID-04 — Additional tactical system:** At least one visible system beyond basic movement and attacks shall affect decisions or outcomes. Valid implementations include mechanically blocking terrain, damaging environmental hazards, timed objectives, cooldown-based abilities, status effects, or consumable skills. If blockers are used, they shall alter pathfinding and legal movement; if hazards are used, their trigger and gameplay consequence shall be visibly communicated.

## Player squad

- **FR-SQUAD-01 — Squad composition:** Every battle shall begin with at least three controllable friendly units or unit types, and the enemy force shall initially contain more units than the player's squad.
- **FR-SQUAD-02 — Specialist differences:** At least three friendly specialists shall differ mechanically in one or more of maximum HP, movement range, attack range, damage, attack pattern, or special ability. Their differences shall create different legal actions or materially different combat outcomes.
- **FR-SQUAD-03 — Identification:** Each specialist shall have a recognizable name or role and distinct authored character art or silhouette. Text labels or simple color swaps alone are insufficient differentiation.
- **FR-SQUAD-04 — Persistent battle state:** Each unit's HP, alive/dead state, position, and per-turn action availability shall persist until changed by a game rule or until the battle is restarted. Lost squad members shall not return during the current battle.

## Selection and movement

- **FR-MOVE-01 — Selection:** During the player phase, clicking or otherwise activating an action-ready friendly unit shall select it and visibly distinguish it from all other units.
- **FR-MOVE-02 — Legal movement display:** Selecting a friendly unit shall highlight all currently legal destination cells within that unit's limited movement range, accounting for terrain, occupancy, and the implemented pathfinding rules.
- **FR-MOVE-03 — Move commitment:** Choosing a highlighted destination shall move the selected unit to that cell through visible interpolation or animation and update occupancy only once the move is committed.
- **FR-MOVE-04 — Invalid movement:** Input on a cell outside the legal movement set shall not move the unit, consume its action, change occupancy, or corrupt turn state. It shall produce a visible rejection cue.
- **FR-MOVE-05 — Cancel and reselection:** Activating the selected unit again shall cancel its selection. Activating a different eligible friendly unit shall cancel the previous selection and select the new unit.
- **FR-MOVE-06 — Action economy:** The game shall track whether each friendly unit is action-ready or spent for the current player phase. A spent unit shall not repeat actions that its action economy disallows. Its availability shall reset when the next player phase begins.

## Attacks, damage, and death

- **FR-COMBAT-01 — Attack legality:** An attack shall be legal only when a living hostile target is within the acting unit's defined attack pattern or range. Ranged attacks shall obey any line-of-sight rule the game presents.
- **FR-COMBAT-02 — Target communication:** When an attack can be chosen, attackable cells or targets shall be clearly indicated and visually different from legal movement cells. The player shall be able to determine attack legality before committing.
- **FR-COMBAT-03 — Resolution:** A committed attack shall reduce the target's persistent HP by the attacker's defined damage and update the displayed health information. Attacks shall not be decorative-only effects.
- **FR-COMBAT-04 — Feedback:** Attacks shall include authored attack motion or effects, a visible impact, and a target hit reaction. Feedback may include particles, tweening, flashes, or screen shake, provided it remains readable.
- **FR-COMBAT-05 — Death:** A unit whose HP reaches zero shall play a visible death effect and then be removed from the active board. It shall no longer occupy a cell, block movement, threaten targets, receive selection or targeting, or act in later phases.
- **FR-COMBAT-06 — Invalid attacks:** An out-of-range, blocked, already-dead, or otherwise illegal target shall not take damage and shall not consume an action; the attempt shall produce a visible rejection cue.

## Turn cycle and enemy behavior

- **FR-TURN-01 — Player phase:** Battles shall begin in a clearly identified player phase unless the scenario explicitly communicates otherwise. Player input shall control friendly selection, movement, and attacks only during this phase.
- **FR-TURN-02 — End Turn:** A persistent, clearly separated End Turn control shall allow the player to finish the player phase even if actions remain. Activating it shall prevent further player commands until the enemy phase finishes.
- **FR-TURN-03 — Enemy phase:** During the enemy phase, every living enemy that can act shall autonomously choose a tactically meaningful action. Enemies shall attack a living friendly unit when it is a legal target; otherwise they shall move purposefully to close distance, seek an attack position, or flank according to their type.
- **FR-TURN-04 — Return of control:** After all eligible enemies finish acting, the game shall begin a new player phase, reset friendly action availability according to the action economy, and restore player control. The player-to-enemy-to-player cycle shall remain repeatable until the battle ends.
- **FR-TURN-05 — Phase feedback:** The HUD and battlefield input state shall make current turn ownership unmistakable throughout both phases. Enemy actions shall animate in sequence or otherwise remain visually understandable rather than resolving as an unreadable instantaneous state change.

## Enemy variety

- **FR-ENEMY-01 — Types:** At least three mechanically distinct enemy types shall appear across the reachable battle setups.
- **FR-ENEMY-02 — Tactical roles:** Enemy types shall require different player responses through differing statistics and behavior, such as fast melee pursuit, slow high-HP pressure, ranged attacks, or flanking movement. They shall not be stat-identical clones.
- **FR-ENEMY-03 — Visual identity:** Each enemy type shall use distinct authored character art or a distinct silhouette that communicates its role. Labels or recolors alone are insufficient.

## Victory, defeat, and reset

- **FR-END-01 — Victory:** Immediately after an action leaves no living enemies, the battle shall end in victory and open a styled victory result screen.
- **FR-END-02 — Defeat:** Immediately after an action leaves no living friendly units, the battle shall end in defeat and open a styled defeat result screen.
- **FR-END-03 — Halt on outcome:** Once either terminal condition is met, remaining actions shall stop, board input and End Turn shall be disabled, and no unit may continue acting behind the result state.
- **FR-END-04 — Retry reset:** Retry shall reconstruct the concluded scenario in its initial state, including unit HP, positions, alive state, action availability, terrain effects, objectives, cooldowns, and turn ownership.

## Interface and visual communication

- **FR-UI-01 — Battle readability:** At 1280×720, grid cells, walkable and blocked terrain, hazards if present, friendly and enemy factions, the selected unit, legal destinations, and attackable targets shall be simultaneously distinguishable without guessing.
- **FR-UI-02 — Persistent combat HUD:** Every living unit shall have an always-readable HP value or health bar. The HUD shall persistently show turn ownership, and every friendly unit shall visibly show action-ready versus spent state.
- **FR-UI-03 — Layout:** HUD panels and the End Turn control shall be visually separated from playable cells and shall not conceal required battlefield information. Title text, briefing text, unit labels, buttons, and result overlays shall not overlap or clip at 1280×720.
- **FR-UI-04 — Themed controls:** Title, briefing, HUD panels, End Turn, HP displays, labels, and result controls shall use custom dark-fantasy styling, including consistent frames, borders, typography, icons, or panel art. Primary UI shall not appear as default Godot controls or debug text.
- **FR-UI-05 — Durable action feedback:** Selection highlights and legal-action overlays shall remain visible while the corresponding choice is active. Movement, attack, hit, death, and invalid-input feedback shall remain visible long enough to be recognized during ordinary play.

## Art and presentation

- **FR-ART-01 — Direction:** Backgrounds, terrain, units, UI, and effects shall share a coherent dark-fantasy visual language using a deliberate limited palette and strong value contrast.
- **FR-ART-02 — Authored assets:** Battlefield terrain shall have illustrated or textured surface detail, and units shall use recognizable illustrated or pixel-art sprites. Plain geometric primitives, flat untextured fills, and colored boxes or circles shall not serve as final battlefield or character art.
- **FR-ART-03 — Faction readability:** Friendly and enemy art shall have distinct faction identity while remaining stylistically cohesive. Unit silhouettes and important state overlays shall remain legible against every reachable terrain tile.
- **FR-ART-04 — Motion polish:** Movement, attacks, hits, deaths, and major scene transitions shall each use multi-frame animation, tweening, particles, fades, screen shake, or equivalent authored motion. Major interactions shall not resolve solely as single-frame snaps.

## Runtime and resilience

- **FR-TECH-01 — Platform:** The game shall be implemented as a Godot 4 project located at `/workspace/game/` in the evaluation environment.
- **FR-TECH-02 — Launch:** Running `godot --headless --path /workspace/game --quit-after 5` shall exit with code 0 and produce no fatal errors.
- **FR-TECH-03 — Input safety:** Input received during animations, enemy processing, scene transitions, or after a terminal outcome shall be ignored or safely queued and shall not produce duplicate actions, illegal occupancy, or phase corruption.

# Acceptance Criteria

- **AC-01 (M1):** In a battle, select an action-ready friendly unit. The selected state and finite legal movement area appear. Choose a highlighted cell and observe animated movement to that cell. Then attempt a cell outside the range and verify that position, occupancy, and action availability remain valid and a rejection cue appears. Verify that reactivating the same unit cancels selection and selecting another eligible unit changes selection.
- **AC-02 (M2):** Take or skip player actions, activate End Turn, and observe autonomous enemies make role-appropriate moves or legal attacks. Verify that the enemy phase completes, a new player phase is announced, friendly action availability resets, and the entire cycle can repeat.
- **AC-03 (M3):** Perform legal attacks and verify persistent visible HP loss, attack impact, and hit reaction. Reduce a unit to zero HP and verify its death effect and removal; in later turns, verify that it neither blocks cells nor acts, threatens, or accepts targeting.
- **AC-04 (M4):** Eliminate every enemy and verify a victory result that halts play. In a separate run, lose every friendly and verify a defeat result that halts play. From each outcome, verify Retry resets the battle and Return to Title navigates correctly without relaunch.
- **AC-05 (D1):** During reachable play, identify at least three visually distinct friendly specialists and demonstrate that differences in HP, movement, attack, damage, pattern, or ability change their legal choices or combat outcome.
- **AC-06 (D2):** Across reachable battles, identify at least three enemies with distinct authored silhouettes and demonstrate distinct statistics or decision behavior that warrants different player responses.
- **AC-07 (D3):** Reach at least two battle layouts and verify a meaningful difference in obstacles, starting positions, or enemy composition that alters routes or tactical priorities.
- **AC-08 (D4):** Demonstrate the additional tactical system in play and verify that it changes a legal action, damage result, unit state, route, timing decision, or battle outcome.
- **AC-09 (V1):** At 1280×720, verify that grid cells, terrain classifications, both factions, selection, movement options, and attackable targets are visually distinct through themed presentation and real assets.
- **AC-10 (V2):** Throughout both player and enemy phases, verify that all living units' health, turn ownership, friendly readiness/spent state, and the separate End Turn control remain visible and readable without opening another panel.
- **AC-11 (V3):** Sample successful and invalid actions and verify recognizable spatial or animated feedback for selection, move preview, movement, attack impact, hit, death, and rejection.
- **AC-12 (V4):** Inspect title, briefing, battle, victory, and defeat at 1280×720 and verify that no required text, control, label, panel, or overlay clips, overlaps another required element, hides necessary board information, or lacks readable contrast.
- **AC-13 (A1):** Verify that all visible scenes use a cohesive limited-palette, high-contrast dark-fantasy direction and contain no prototype placeholders, mismatched packs, or default-looking primary controls.
- **AC-14 (A2):** Verify that dungeon or ruin terrain contains authored surface detail and that friendly and enemy units use recognizable, faction-readable illustrated or pixel-art assets rather than programmatic primitives.
- **AC-15 (A3):** Verify that title, briefing, HUD, End Turn, health displays, labels, and both outcomes use coherent custom frames, typography, borders, icons, or panel art and that no primary UI element retains default Godot styling.
- **AC-16 (A4):** Verify visible authored motion in movement, attack, hit, death, and scene transitions, with no major interaction relying only on an unexplained single-frame snap or hard cut.
- **AC-17 (BUILD):** Execute `godot --headless --path /workspace/game --quit-after 5`; the command exits with status 0 and reports no fatal error.
