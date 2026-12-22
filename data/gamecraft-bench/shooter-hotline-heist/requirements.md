# Overview

Hotline Heist is a complete, polished top-down fast-action shooter built in Godot 4. The player enters compact building floors, rapidly clears armed enemies, and survives by combining precise aim, aggressive movement, door kicks, and improvised use of limited weapons. Every hit is lethal to ordinary enemies and to the player, so each room is both a tactical puzzle and a speed challenge.

The game shall provide a continuous title-to-campaign-to-gameplay-to-results experience suitable for a short commercial vertical slice. It shall include at least eight distinct floors, five weapon categories, multiple enemy behaviors, campaign progression, persistent best results, authored sprite-based presentation, readable combat feedback, and an action-themed interface.

## Game Purpose

The intended experience is a cycle of observation, decisive room entry, rapid elimination, instant failure recovery, and score improvement. Players should be encouraged to take risks by a time-sensitive combo multiplier and a weapon-variety bonus, while scarce ammunition, differing weapon behavior, patrol routes, and instant death require tactical improvisation. Completing floors unlocks increasingly dense and constrained challenges and gives the player visible records to improve.

# Functional Requirements

## 1. Application and Screen Flow

- The project shall be a Godot 4 game located at `/workspace/game/` and shall start without fatal errors.
- Normal startup shall open a styled title screen rather than entering gameplay directly.
- The title screen shall visibly present the name **Hotline Heist**, action-themed imagery, and a control that leads to campaign floor selection.
- The floor-selection screen shall show at least eight floors. For every floor it shall visibly identify whether the floor is locked, unlocked, or completed and shall show the saved best score for completed floors.
- Selecting an unlocked floor shall start that floor without restarting the executable. Selecting a locked floor shall not start it and shall provide visible locked-state feedback.
- The complete flow shall operate in one executable session: title screen → floor selection → gameplay → floor-clear score screen → floor selection or next unlocked floor.
- The score screen shall offer a clear way to continue to the campaign selection and a clear way to replay the completed floor.

## 2. Player Controls and Camera

- Gameplay shall use a top-down camera that frames the complete playable floor plan, including its rooms, corridors, and doors.
- The player shall move in the four cardinal directions using WASD, with simultaneous keys allowing diagonal movement.
- The player shall aim toward the current mouse position. The character and held weapon shall visibly communicate the aim direction.
- A mouse click shall use the currently held weapon in the aim direction.
- A clearly communicated door-kick input shall kick a door within short range in front of the player. The chosen binding shall appear in an instructions or control-hint display.
- The player shall spawn alive outside the building entrance at the designated start point for the selected floor.
- Walls and closed doors shall block movement. The player shall remain within the playable floor boundaries.

## 3. Combat, Damage, and Death

- A successful enemy attack shall kill the player in one hit.
- A successful player hit shall kill standard guards, patrol guards, dogs/fast rushers, and gunners in one hit.
- An armored enemy may require a distinct armor-breaking interaction or additional hit, but it shall visibly communicate its armored state and the state change when protection is removed.
- Melee attacks, projectiles, and thrown weapons shall respect walls and other solid level geometry; attacks shall not damage targets through solid walls.
- Each attack shall provide immediate visible feedback appropriate to the weapon, such as a swing, muzzle flash, projectile/tracer, pellet spread, or thrown-weapon motion.
- A hit shall produce a visible impact effect. An enemy kill shall produce a distinct spray/death effect and death animation.
- Player death shall produce a distinct death animation or visual effect and then automatically restart the same floor from its initial state without opening a menu or showing a loading screen.
- Restarting after death shall reset player position, enemy state and placement, doors, pickups, ammunition, timer, score, and the current combo for that attempt.

## 4. Doors and Room Entry

- Floors shall contain doors that separate rooms or hallways and can change from closed to open.
- Kicking a valid closed door shall visibly and rapidly open it.
- A kicked door shall create a stun area immediately behind the opening door. Any susceptible enemy in that area shall enter a visibly distinct stunned state and temporarily be unable to move or attack.
- Door movement, the kick impact, and the enemy stun shall each have visible feedback. A kick that has no valid nearby door shall not affect distant doors or enemies.
- Open doors shall no longer block passage or attacks through the doorway.

## 5. Weapons and Pickups

- Weapon pickups shall be visibly identifiable on the floor and collectible by the player. Collection shall visibly update the held weapon and HUD.
- The game shall include at least these five behaviorally distinct weapon types:

  - **Bat:** short-range melee attack with no ammunition, requiring close engagement.
  - **Pistol:** accurate single-shot firearm with a limited magazine/ammunition supply.
  - **Shotgun:** limited-ammunition firearm that releases a spread capable of threatening multiple nearby targets and generates a loud alert over a larger area.
  - **SMG:** limited-ammunition firearm with rapid fire and lower per-shot precision than the pistol.
  - **Thrown knife:** a ranged thrown weapon that is consumed on use and follows a visible path toward the aim point.

- Firearms shall consume ammunition whenever fired and shall be unable to fire when their ammunition reaches zero. Empty-fire feedback shall make this state clear.
- The thrown knife shall be single-use. The bat shall remain usable because it is a melee weapon; it shall still differ tactically from firearms through its short range.
- The HUD shall always identify the current weapon and, where applicable, its remaining ammunition or single-use availability.
- Picking up and successfully using different weapon types during one floor attempt shall contribute to the weapon-variety scoring component.
- Loud weapons, including the shotgun, shall alert enemies across a larger area than the silenced pistol. The silenced pistol shall preserve surprise outside its smaller alert area.

## 6. Enemy AI and Types

- Every living enemy shall have an awareness state that is visually readable during play. Required states are unaware/patrolling, alerted, stunned where applicable, and dead.
- Unaware mobile enemies shall follow authored patrol routes. At least some guards shall stand at assigned posts while others pace along set routes.
- An enemy shall become alerted when it detects the player or hears a weapon within that weapon's alert range.
- Alerted enemies shall actively pursue or reposition toward the player and shall attack when their enemy-specific attack conditions are met.
- The campaign shall use at least three visually and behaviorally distinct enemy types. Across the campaign it shall include the source-described escalation types—armored enemies, dogs, and gunners—in addition to ordinary stationary or patrolling guards:

  - **Guard:** stands at a post or follows a patrol route and uses a standard armed attack when alerted.
  - **Dog/fast rusher:** rapidly closes distance and attacks at close range.
  - **Gunner:** attacks from range with more sustained or rapid fire than a standard guard.
  - **Armored enemy:** visibly resists the normal one-hit elimination rule until its armor is defeated, requiring a different engagement decision.

- Distinct enemy types shall differ in both appearance and combat behavior; a label or color swap alone is insufficient.
- Enemy attacks shall have readable anticipation or firing feedback so that the player can understand the lethal threat.

## 7. Floor Design and Campaign Content

- The campaign shall contain at least eight playable, self-contained floors.
- Every floor shall contain between four and eight rooms connected by doors and hallways.
- Each floor shall use a distinct authored layout, changing room shapes/configurations, corridor arrangements, door locations, enemy placements, patrol paths, and weapon placement rather than merely changing enemy count.
- From the exterior spawn and during play, the top-down presentation shall make the floor geometry clear and shall make at least portions of rooms, corridors, enemies, and patrol activity visible for tactical planning.
- Difficulty shall escalate over the campaign through denser guard placement, tighter layouts, more demanding patrol overlap, and the introduction or increased use of armored enemies, dogs, and gunners.
- Every floor shall have a known total number of enemies and shall be complete only when no living enemies remain.
- Clearing all enemies shall stop active combat and transition to the floor-clear score screen; surviving enemies shall prevent completion.

## 8. Combo and Score Rules

- Each valid enemy kill shall award score and start or refresh a visible combo timer.
- Consecutive kills completed before the combo timer expires shall increase the visible combo chain and multiplier. The multiplier shall therefore reward rapid kills rather than total kills alone.
- If the player fails to score another kill before the combo window expires, the active multiplier shall decay or reset to its base value. This change shall be visible on the HUD.
- A combo increase shall trigger a noticeable HUD flash or escalating visual treatment.
- The floor attempt shall track elapsed completion time, the highest combo chain achieved, and the number of distinct weapon types successfully used for kills.
- The final score calculation shall reward faster completion, a longer best combo chain, and greater weapon variety. It shall produce a visible overall score and grade/rank.
- The floor-clear screen shall separately display completion time, best combo chain, weapon-variety bonus, overall score, and overall grade. These values shall not be collapsed into a single unexplained number.
- The grade shall use a visible ordered ranking scale so the player can recognize better and worse results.

## 9. Campaign Progression and Persistence

- On a new campaign, the first floor shall be unlocked and at least one later floor shall be locked.
- Completing a floor for the first time shall visibly mark it completed and unlock the next floor in campaign order.
- Completing a floor shall save its best score. Replaying with a lower result shall not overwrite a higher saved score.
- Completion state, unlocked-floor state, and best scores shall remain available after returning to the title/floor-selection screens and after restarting the game.
- Unlocking a floor or setting a new best score shall produce explicit feedback on the results or campaign screen.

## 10. HUD and Player Feedback

- During gameplay, the HUD shall simultaneously and legibly show the current combo multiplier/chain, current weapon, remaining ammunition or use state, and number of enemies remaining.
- HUD regions shall not overlap one another, the mouse aim point, or essential gameplay at the supported window size.
- The interface shall communicate important state changes without relying exclusively on sound: weapon pickup, empty weapon, alert, stun, hit, kill, combo increase/expiry, player death, floor clear, floor unlock, and new best score shall all have visible feedback.
- Patrol motion, attacks, door interactions, deaths, and combo escalation shall be animated rather than represented solely by instantaneous static changes.

## 11. Visual and Presentation Requirements

- The title screen, campaign screen, all floors, characters, weapons, doors, HUD, and score screen shall share a coherent gritty action-game art direction and palette.
- Primary game objects—including the player, enemy types, each weapon type, doors, and floor tiles—shall use real authored sprite or illustrated assets with distinct silhouettes. Untextured geometric primitives, solid-color rectangles, and default Godot widgets shall not serve as the finished presentation.
- Each weapon and enemy type shall have genuinely distinct artwork appropriate to its function, not only a color variation or text label.
- Floors shall include authored tile and environmental artwork sufficient to distinguish their layouts and maintain visual cohesion.
- UI panels and controls shall use themed fonts, framed panels, icons, and/or action-styled decoration. Raw default Label and Button presentation shall not remain in the shipped screens.
- Text, icons, sprites, effects, and floor geometry shall remain readable and non-overlapping in normal title, selection, gameplay, death/restart, and results states.

# Acceptance Criteria

1. Running `godot --headless --path /workspace/game --quit-after 5` exits with code 0 and reports no fatal errors.
2. On normal startup, the player sees a styled **Hotline Heist** title screen with action imagery and can navigate to a styled campaign selector without restarting the executable.
3. The selector lists at least eight floors, visibly distinguishes locked/unlocked/completed states, and shows saved best scores for completed floors; a new campaign does not expose every floor as playable.
4. Starting an unlocked floor places the player outside its entrance in a top-down view of a distinct four-to-eight-room layout. Across the campaign, all eight layouts visibly differ in geometry, doors, placements, and patrol arrangements.
5. In gameplay, WASD moves the player, the mouse controls aim, clicking attacks, and the displayed door-kick control opens a nearby door and stuns a susceptible enemy positioned behind it.
6. A hit from an enemy kills the player, while one valid hit kills each unarmored enemy. Player death has distinct visual feedback and automatically restores the same floor to its initial state without menu navigation or a loading screen.
7. Guards visibly alternate between patrol/unaware and alerted behavior. Once alerted by sight or weapon noise, they pursue or reposition and attack. Dogs/fast rushers, gunners, and armored enemies provide visibly different behavior from ordinary guards.
8. The floor provides collectible, visually distinct bat, pistol, shotgun, SMG, and thrown-knife weapons. The four non-bat weapons have limited ammunition or a single use; firing consumes that resource, and an empty weapon cannot continue firing.
9. Weapon behavior is tactically distinct: the bat is close-range, the pistol is accurate and quiet, the shotgun spreads and creates a larger alert, the SMG fires rapidly with lower precision, and the knife is thrown and consumed.
10. Rapid consecutive kills visibly raise the combo chain and multiplier and refresh a timed combo window; waiting past that window visibly decays or resets the multiplier. A combo increase produces a visual flash or escalation.
11. The gameplay HUD concurrently shows combo, held weapon, ammunition/use state, and enemies remaining in readable, non-overlapping themed regions.
12. Attacks, hits, kills, kicked doors, stunned enemies, combo changes, and player death each produce distinct visible feedback, including authored animations or effects.
13. Eliminating the final enemy transitions to a styled score screen that separately shows completion time, best combo chain, weapon-variety bonus, overall score, and an understandable ranked grade.
14. Completing a floor marks it completed, unlocks the next floor with visible feedback, and records a new best score only when the result exceeds the stored score. These records persist after an application restart.
15. The player can replay the cleared floor or return to campaign selection from the score screen, and can continue through the full campaign without restarting the executable.
16. The finished game consistently uses authored sprites/illustrations for characters, enemy variants, weapons, doors, tiles, effects, and action-themed UI; primary elements are not presented as default controls, plain labels, solid fills, or untextured geometric placeholders.
