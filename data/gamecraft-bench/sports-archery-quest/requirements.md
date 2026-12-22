# Overview

Sports Archery Quest shall be a complete, playable Godot 4 fantasy archery micro-game. The game shall connect a title screen, progressively unlocked world map, varied target and monster stages, area-ending boss encounters, rewards, and a bow-upgrade shop into one continuous session. Its central skill test shall be drawing to the desired power, aiming while accounting for gravity, distance, and changing wind, then releasing a visibly arcing arrow toward targets or creature weak points.

The game shall be implemented as a launchable Godot project at `/workspace/game/`. It shall start and remain operable without fatal errors when run with `godot --headless --path /workspace/game --quit-after 5`.

## Game Purpose

The player is an archer progressing through fantasy lands by completing precision challenges, hunting approaching monsters, and defeating bosses. The intended experience emphasizes the tension and satisfaction of a well-judged shot: the player must manage draw time, aim, wind, distance, incoming threats, and a limited quiver. Successful play earns gold and unlocks stronger bows and elemental arrow capabilities that visibly and mechanically change combat.

# Functional Requirements

## 1. Game Flow and Navigation

- On launch, the game shall display a title screen rather than entering gameplay directly.
- The title screen shall show the name **Sports Archery Quest**, use runic- or fantasy-styled title lettering, depict a forest clearing with a target and embedded-arrow imagery, and present an interactive arrowhead-shaped Play button.
- Activating Play shall transition to the world map through a brief fade animation.
- The world map shall provide selectable stage nodes grouped into four visually identifiable areas: **Forest**, **Canyon**, **Ruins**, and **Dragon's Peak**.
- Each area shall contain multiple stage nodes. The available stages shall include target challenges, monster hunts, and an area-ending boss encounter; challenge details may differ by area.
- At the start of a new game, only the initial Forest progression shall be available. Completing a stage shall unlock its next stage, and completing an area's boss shall unlock the next area. Locked nodes shall be visibly distinguishable and non-selectable.
- Selecting an unlocked stage shall open that stage. Completing or failing a stage shall provide a result state and a functional route back to the map or to retry, without requiring an application restart.
- The map and result flow shall provide access to the shop. The player shall be able to traverse the entire loop—title, map, stage, boss, next-area unlock, and shop—within one running session.
- All screen changes, including title-to-map, map-to-stage, stage-to-results, and shop navigation, shall use a brief fade or comparable multi-frame transition rather than a hard cut.

## 2. Player Aiming and Firing

- During a stage, holding the designated draw input shall begin drawing the bow and continuously fill a visible power meter from minimum toward full power. Releasing the input shall fire one arrow using the power reached at release.
- Directional input shall adjust the player's aiming angle while drawing. The current bow direction shall be visually apparent.
- Draw power shall affect launch speed and effective range: a more complete draw shall produce a faster, longer shot than a partial draw.
- Every fired arrow shall appear as a distinct projectile and travel continuously through the scene along a gravity-driven arc. It shall not move as a straight-line or instantaneous hit scan.
- Each stage shall have wind with both direction and strength. Wind shall apply a visible lateral influence to arrow flight. Wind may change while the bow is being drawn, requiring the player to reassess the shot.
- The HUD shall continuously show wind direction and strength with a themed indicator, and shall update the indicator whenever wind changes.
- Bow drawing, power-meter filling, arrow launch, arrow rotation/flight, and impact shall be animated over multiple frames.

## 3. Quiver and Arrow Recovery

- The player shall begin every stage with a finite number of arrows. The remaining arrow count shall be visible in the HUD at all times during play.
- Firing shall immediately consume one arrow. An arrow that misses or leaves the playable area shall remain spent and shall not automatically return to the quiver.
- The player shall be unable to fire at zero arrows. If the stage objective remains incomplete and no recoverable arrows remain, the stage shall enter a failure state.
- Defeated monsters may drop recoverable arrows, and target-stage environments shall include or award recoverable arrow pickups. Collecting one shall visibly increase the HUD count, up to the stage's defined quiver capacity.

## 4. Target Challenge Stages

- The game shall contain non-combat target stages in addition to monster and boss stages.
- Target content shall implement at least two distinct challenge types, including a moving-target challenge and at least one of the following: bullseyes placed at increasing distances or targets reached by threading arrows through narrow gaps.
- Moving targets shall visibly change position during play; target-stage content shall not consist only of stationary targets.
- A target hit shall be scored by accuracy using its distance from the bullseye or intended impact point. Bullseyes shall yield the highest per-shot accuracy value.
- The stage result shall visibly report the player's accuracy-based score. Time may contribute to the score or a bonus, consistent with the brief's emphasis on accuracy and speed, but shall not replace accuracy scoring.
- Each target stage shall define a clear completion condition, such as hitting all required targets or reaching a displayed score within the available arrows, and a clear failure condition.

## 5. Monster Hunting

- Monster-hunt stages shall spawn recognizable fantasy monsters from the right side or distant right portion of the play area. Monsters shall move toward the player while the player aims.
- The game shall include multiple monster types. At least two monster types shall differ in movement pattern and in the body location of their weak point.
- Every monster shall have a visible glowing weak point. Collision detection shall distinguish weak-point hits from ordinary body hits.
- A weak-point hit shall deal greater damage than a body hit and shall produce distinct feedback, including a pronounced flash or particle burst. A body hit shall use less intense, visibly different feedback.
- Monster health shall visibly change after a damaging hit. Defeat shall play a multi-frame death animation, grant a visible reward such as gold, and may spawn recoverable arrows.
- A monster reaching its attack range shall threaten or damage the player. Player health shall be displayed in the themed HUD, and reaching zero health shall fail the stage.
- A monster-hunt stage shall complete after all required monsters are defeated and rewards are resolved.

## 6. Boss Encounters

- Every area's final stage shall be a boss encounter. The game shall contain at least two mechanically or visually distinct bosses across its areas.
- A boss shall be a large creature with multiple individually visible weak points. The weak points shall become valid targets in a defined sequence; striking the currently required point shall advance the sequence, while other hits shall not count as completion of that step.
- Boss weak points shall have shot windows during which they can be damaged, with visible indication of whether the current point is vulnerable.
- Each boss shall alternate between vulnerable/aiming windows and attack phases. During an attack phase, the boss shall perform an animated attack pattern and the player shall be able to dodge by moving vertically.
- A boss attack that intersects the player shall reduce player health; a successful vertical dodge shall avoid damage.
- Boss attacks, weak-point activation, hit reactions, and defeat shall use continuous multi-frame animation. Defeating the boss shall complete the area, award gold, and unlock the next area when one remains.

## 7. Rewards, Shop, and Upgrades

- Completed challenges and defeated monsters or bosses shall award gold. The current gold total shall be visible on the map/shop interface, and purchases shall deduct their displayed cost.
- The shop shall list available upgrades, purchase state or level, price, and a clear before-versus-after stat comparison for the selected upgrade.
- The shop shall offer at least these three upgrade categories: longer range or bow power, faster draw speed, and elemental arrows. Purchased upgrades shall persist across subsequent stages during the running game.
- The range/power upgrade shall measurably increase arrow launch performance or damage. The draw-speed upgrade shall measurably reduce the time required to reach full power.
- Elemental arrows shall include **fire**, **ice**, and **lightning**, with a way to select an unlocked arrow type before or during a stage.
- Fire arrows shall have a distinct fire visual effect and deal extra damage. Ice arrows shall have a distinct frost visual effect and slow a struck monster for a visible duration. Lightning arrows shall have a distinct electrical visual effect and chain damage from the struck target to another eligible nearby target when one exists.
- Locked or unaffordable upgrades shall be visibly identified and shall not be purchasable. A successful purchase shall immediately update gold, displayed stats, and upgrade state.

## 8. HUD, Feedback, and Presentation

- The gameplay HUD shall continuously display remaining arrows, player health, and wind direction/strength. It shall also display stage-relevant information such as target score, monster/boss health, objective progress, or required boss weak point.
- HUD panels, meters, counters, buttons, and indicators shall be visually styled to match the fantasy setting and shall not appear as raw default Godot controls.
- Environments shall use illustrated or textured backgrounds appropriate to their area. Forest, canyon, ruins, and Dragon's Peak shall be visually distinguishable while sharing a coherent natural, adventurous fantasy palette.
- Monsters and bosses shall be recognizable illustrated or detailed sprites rather than solid-color primitive shapes. The player bow and arrows shall be visually distinct from the environment.
- World-map nodes, environments, creatures, effects, and interface elements shall share one coherent fantasy visual language; unrelated photorealistic, neon, or obvious placeholder assets shall not be used.
- The complete shot and reward loop shall communicate every state change visually: draw begins, power rises, aim/wind changes, arrow flies, collision type is shown, health changes, monster dies, and rewards or recovered arrows are collected.
- Weak-point flashes, body-hit reactions, particle impacts, monster death, boss attacks, bow draw, and transitions shall use tweened or sprite-based multi-frame animation; these events shall not snap from start to finish in one frame.

## 9. State and Boundary Rules

- Input shall only affect controls valid for the current screen and state; for example, firing shall be disabled on menus, during fades, after stage completion, and while the player has no arrows.
- One release of a completed or partial draw shall create at most one arrow and consume exactly one arrow.
- A projectile shall resolve at most one primary impact. Its damage, score, and reward effects shall not be applied repeatedly after resolution.
- Stage completion and failure shall be mutually exclusive and shall stop active monster movement, attacks, scoring, and firing before the result interface appears.
- Gold, purchased upgrades, completed stages, and unlocked areas shall remain consistent while navigating among the title flow, map, shop, and stages in the same session.
- All interactive controls shall provide visible hover/focus/pressed or selected feedback and shall remain operable with the game's declared input method.

# Acceptance Criteria

1. **Build and launch (BUILD):** Running `godot --headless --path /workspace/game --quit-after 5` exits successfully with code 0 and produces no fatal error; normal launch begins at the styled title screen.
2. **Draw, trajectory, and wind (M1):** In a playable stage, holding draw visibly fills the power meter, directional input changes aim, and release consumes one arrow and launches a visible projectile on a gravity arc. Changing wind is displayed by direction and strength and measurably changes arrow flight.
3. **Monster weak points (M2):** At least two monster types approach from the right with different movement and weak-point placement. A weak-point hit deals more damage and produces stronger distinct visual feedback than a body hit.
4. **Limited arrows (M3):** The HUD always shows a finite arrow count; every shot reduces it, misses remain spent, zero arrows prevents firing and can cause failure, and collecting an environmental pickup or defeated-monster drop restores arrows.
5. **Progressive world map (D1):** The map visibly contains Forest, Canyon, Ruins, and Dragon's Peak, each with multiple stages. Later stages/areas begin locked, completed stages unlock the next node, and an area boss unlocks the following area.
6. **Target variety and scoring (D2):** Dedicated target stages include moving targets plus at least one other challenge type—distance bullseyes or narrow gaps. Hits receive an accuracy value, bullseyes score best, and results display an accuracy-based score.
7. **Boss depth (D3):** At least two distinct bosses are playable. Each has multiple visible weak points that must be hit in sequence, alternates shot windows with animated attacks, and lets the player avoid those attacks through vertical movement.
8. **Upgrade system (D4):** Earned gold purchases range/power, draw-speed, and elemental upgrades through a shop showing price and before/after stats. Fire, ice, and lightning arrows have distinct visuals and respectively provide extra damage, slowing, and eligible-target chain damage.
9. **Connected combat loop (V1):** Without leaving the active session, the player can draw, aim against wind, release an arcing arrow, hit a weak point, defeat a monster, see its death animation, and collect displayed gold or arrow rewards; every step visibly updates state.
10. **Connected game loop (V2):** Without restarting, the player can use the title Play button, select an unlocked map stage, complete challenges, defeat an area boss, observe the next area unlock, enter the shop, buy an upgrade, and use its effect in a later stage.
11. **Title presentation (A1):** The title shows the game name in fantasy/runic styling over a non-default forest-clearing scene with target/arrow imagery; its arrowhead-shaped Play button is interactive and transitions to the map.
12. **Coherent visual language (A2):** Environments, creatures, projectiles, world map, and interface consistently use a natural, adventurous fantasy style, with no incompatible asset styles or obvious unthemed placeholder geometry.
13. **Art and UI quality (A3):** Backgrounds are illustrated or textured; monsters are recognizable detailed sprites; bow and arrows are distinct; and wind, arrows, health, score, and other primary HUD elements use styled themed widgets rather than default controls.
14. **Animation polish (A4):** Bow draw, arrow arc, hit impact, weak-point flash, monster death, boss attacks, and screen transitions can each be observed progressing across multiple frames. Navigation uses fades and none of these required moments occurs as an instantaneous visual snap.
