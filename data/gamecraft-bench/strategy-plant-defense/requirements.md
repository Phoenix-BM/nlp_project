# Overview

Plant Defense is a polished, lane-based tower-defense micro-game for Godot 4. A multi-lane garden lawn separates a homestead at the left from creatures entering at the right. The player collects sunlight, spends it to place stationary plant defenders, and survives a finite sequence of waves. An adventure map ties at least five playable levels into a progression loop with escalating threats, plant unlocks, loadout selection, star results, victory, defeat, retry, and return-to-map flows.

The game must launch successfully as a Godot 4 project from `/workspace/game/`, including in headless mode, without fatal startup errors.

## Game Purpose

The player must balance scarce sunlight, cell occupancy, lane coverage, and plant roles. Shooters deal damage, blockers delay ground creatures, producers strengthen the economy, and specialty plants answer threats that a single plant type cannot. Later levels add enemy varieties and conditions—especially reduced natural sunlight at night—so the player learns and uses newly unlocked plants rather than relying on one defense.

# Functional Requirements

## 1. Screens, Navigation, and Persistent Progress

- The title screen shall provide a clear action that enters the adventure map.
- The adventure map shall display a connected trail of at least five selectable level nodes. Each node shall visibly communicate its locked or unlocked state and, for completed levels, its earned star rating. Path connections and node styling shall make campaign progression legible.
- The first level shall be unlocked on a new game. Completing a level shall persist its completion result and unlock the next level node. Locked nodes shall not start gameplay.
- Selecting an unlocked level shall open a pre-level screen that identifies the level, previews the creature types or special conditions expected there, and allows the player to choose a loadout from the plants currently unlocked.
- Starting a level shall use the selected loadout in the gameplay toolbar. The loadout rules shall prevent starting with an invalid selection and shall not expose locked plants as selectable.
- Gameplay shall end on a victory or defeat result screen. The result shall state the outcome; victory shall show the stars earned and any newly unlocked plant, while defeat shall offer retry. Both outcomes shall offer a route back to the updated adventure map.
- Retry shall restart the same level with a valid loadout. Returning after victory shall visibly show the completed node's stars and the newly unlocked next node.

## 2. Lawn and Lane Rules

- The playfield shall be a cell grid with at least five horizontal lanes and enough columns to permit front-, middle-, and rear-position tactical choices.
- Lane boundaries and individual placement cells shall be visually readable. The toolbar/HUD shall occupy a separate, non-overlapping region from the lawn.
- Enemies, ordinary plant attacks, and plant blocking shall operate within one lane. Activity in one lane shall not affect another unless a specialty plant is explicitly presented as having a cross-lane or area effect.
- A grid cell may contain at most one plant. A plant shall remain in its placed cell until destroyed or until an explicitly supplied removal mechanic is used.

## 3. Sunlight Economy and Placement

- The HUD shall continuously show the player's current sunlight total.
- Collectible sunlight shall descend onto the lawn at periodic intervals. It shall remain visibly collectible for a limited or level-defined duration, and clicking or tapping it shall add its displayed value to the sunlight total.
- Collecting sunlight shall animate the collectible moving toward the sunlight counter before or as the counter increases. Uncollected sunlight shall not increase the total.
- Every plant type shall have a positive sunlight cost, shown on its toolbar/loadout card. A card shall clearly indicate when its plant is unaffordable or otherwise unavailable.
- The player shall place a plant by dragging its card from the toolbar onto a valid empty grid cell. During the drag, valid targeting shall be apparent.
- A placement shall succeed only when the destination is an empty cell, the plant is in the chosen loadout and currently available, and the player has at least its cost. On success, the cost shall be deducted exactly once and the plant shall visibly appear in the cell.
- Dropping on an occupied or invalid cell, or attempting placement without enough sunlight, shall create a clear visual and/or audio rejection cue, deduct no sunlight, and create no plant.
- Sunlight shall arrive slowly enough and plant costs shall be significant enough that the player cannot fill the lawn immediately and must make placement choices.

## 4. Plants

- The game shall contain at least four mechanically and visually distinct plant types, each with its own illustrated or pixel-art sprite, silhouette, cost, and communicated role:
  - a shooter that detects targets in its lane and repeatedly launches damaging projectiles toward the right;
  - a sun producer that periodically creates clickable sunlight and thereby provides an alternative economy source;
  - a wall/blocker with substantially greater durability than ordinary plants and no requirement to attack;
  - at least one specialty plant providing area damage, slowing, or an instant-kill effect.
- Placed plants shall perform their functions automatically without additional targeting input.
- Shooter attacks shall use visible traveling projectiles. Plants that attack shall visibly animate when firing or activating.
- Plants shall have health and shall take damage from enemies attacking them. A destroyed plant shall be removed from its cell, making that cell available again.
- Plant types shall unlock through campaign progression rather than all being available initially. At least one later unlock shall expand the player's tactical options, and the result/map flow shall clearly announce or display that unlock.

## 5. Enemies and Combat

- The game shall contain at least three visually and behaviorally distinct enemy types with illustrated or pixel-art character sprites and immediately recognizable silhouettes:
  - a basic walker with baseline health, speed, and attack behavior;
  - an armored enemy that takes less damage from weak or ordinary attacks, or equivalently possesses clearly communicated armor that must be depleted or bypassed;
  - a fast enemy whose movement speed is materially higher than the basic walker's.
- Later campaign content shall introduce the armored and fast types rather than presenting every threat identically from the first level.
- If a flying enemy is included as described by the game vision, it shall bypass ground walls while remaining vulnerable to attacks that can target flying creatures; its preview and visuals shall communicate this behavior.
- Enemies shall spawn at the right side in a specific lane, animate through a walk cycle, and move steadily left while unobstructed.
- When a ground enemy meets a blocking plant in its lane, it shall stop advancing, attack that plant at a repeated interval, and resume moving only after the plant is destroyed or the path becomes clear. Enemies shall not silently pass through blocking plants.
- Enemies shall have finite health. Plant attacks shall reduce enemy health according to attack damage and any armor/resistance rule. Damage shall be observable through a health bar, damage state, hit reaction, or equivalent clear HP-reduction feedback.
- Enemy death shall stop its movement and attacks, play a visible death/removal effect, and remove it from active combat.
- If any living enemy reaches the lawn's left boundary, the level shall immediately enter defeat and cease normal wave combat.

## 6. Waves, Difficulty, and Level Conditions

- Each level shall define a finite sequence of distinct waves. Enemies shall be grouped into waves rather than spawning as an endless uniform stream.
- The HUD shall continuously show the current wave and the total number of waves in an unambiguous form such as `Wave 2 / 4`. Wave-start or wave-complete feedback shall make transitions visible.
- Difficulty shall increase across waves and levels through larger groups, tougher or faster enemy types, more demanding lane distributions, reduced preparation time, special conditions, or a combination of these.
- A level shall be won only after every configured wave has been released and every remaining enemy has been defeated. Victory shall stop normal combat and open the victory result flow.
- At least one later level shall use a visibly nighttime setting. In night conditions, natural falling sunlight shall be reduced relative to daytime, making the unlocked sun producer or another communicated alternative economy plant important.
- Level previews shall disclose enemy types and special conditions sufficiently for the player to make an informed loadout choice.

## 7. HUD, Feedback, and Presentation

- During gameplay, non-overlapping HUD regions shall show the current sunlight total, current/total wave progress, and every plant in the chosen loadout with its cost and availability state. These values shall remain readable during combat.
- Plants, enemies, projectiles, collectible sunlight, placement cells, and lane boundaries shall remain mutually distinguishable at gameplay scale.
- All primary screens shall share a bright, lively garden-defense visual language. The game shall not rely on default Godot controls, plain colored primitives, or text-only substitutes for its primary characters and interface.
- Plants and enemies shall use distinct authored illustrated or pixel-art assets. Plant cards shall have illustrated frames and cost iconography; map nodes and paths shall be themed; title and result screens shall use authored decorative chrome.
- The lawn shall use textured grass tiles with visible row or tile variation rather than a uniform green rectangle. A house, fence, or equivalent homestead backdrop shall establish the defended left side of the setting.
- Required action feedback includes: sunlight floating downward; collected sunlight traveling to the counter; a plant appearing on valid placement; an explicit invalid-placement response; attack animation; visible projectile travel; enemy hit/HP feedback; plant attack feedback; and an enemy death/removal effect.
- Ambient motion shall keep the scene alive without obscuring gameplay, including at least swaying vegetation and/or drifting clouds. Enemy walk cycles and plant attack cycles shall be visible during their respective actions.

## 8. State and Input Safety

- Input shall affect only the active screen. Gameplay input shall be disabled once a result has been determined, preventing additional placement, collection, attacks, or duplicate result transitions.
- Sunlight totals, health, wave indices, and star ratings shall not become negative or exceed their defined bounds.
- A single click/tap or drop event shall be processed once; it shall not award sunlight or place/deduct for a plant multiple times.
- Pausing on a pre-level or result screen shall not allow the underlying level simulation to continue.

# Acceptance Criteria

1. The Godot 4 project launches from `/workspace/game/` and `godot --headless --path /workspace/game --quit-after 5` exits successfully without a fatal error.
2. From a fresh save, a tester can traverse title screen → adventure map → unlocked level → enemy preview/loadout selection → gameplay. Winning leads to a star-bearing victory result and unlocks the next map node; losing by allowing an enemy across the left edge leads to defeat, from which retry works.
3. The adventure map contains at least five playable nodes with visible connections, lock states, completion/star states, escalating content, and persisted progression. All plants are not available initially; campaign completion events unlock additional plant types.
4. Before each level, the tester can see upcoming enemies/conditions and choose a valid loadout containing only unlocked plants. The gameplay toolbar exactly reflects that chosen loadout and displays every plant cost.
5. The lawn visibly contains at least five independent lanes and multiple tactical columns. Dragging an affordable plant card to an empty cell deducts its cost once and places one stationary, automatically functioning plant. Occupied, invalid, and unaffordable drops place nothing, deduct nothing, and show a rejection cue.
6. Natural sunlight periodically floats onto the lawn, is awarded only when clicked/tapped, visibly travels toward the readable counter, and changes that counter. Sun producers create additional collectible sunlight on their defined interval.
7. At least four plants have distinct authored character art and distinct roles: shooter, producer, durable wall, and specialty. Shooters animate and send visible projectiles; walls absorb enemy attacks; producers affect the economy; the specialty plant visibly performs its advertised special behavior.
8. At least three enemies have distinct authored character art and behavior: basic, armored/resistant, and fast. They spawn from the right, remain in their lanes, walk left, stop to attack blocking plants, visibly lose HP when hit, play a death effect at zero HP, and trigger defeat at the left boundary. Any flying enemy bypasses ground walls as advertised.
9. Each level presents discrete, increasingly difficult waves and a readable current/total wave indicator. Victory occurs only after the final wave has spawned and all enemies are dead; no level relies on an endless stream as its completion rule.
10. At least one later level visibly introduces night conditions and measurably reduces natural sunlight relative to daytime. Its preview communicates the condition and progression has made an alternative economy option available.
11. During play, sunlight, wave information, plant cards/costs, and the lawn never obscure one another. Lanes, cells, characters, projectiles, and collectibles remain visually distinguishable.
12. The presentation uses coherent authored garden-defense art: textured and varied grass, a house/fence setting, illustrated plant and enemy characters, framed plant cards, themed map nodes, and styled result screens. Default grey Godot UI and plain geometric stand-ins are not used for primary visuals.
13. Observable animation and feedback cover sun descent and collection, valid and invalid placement, plant attacks, projectile travel, enemy walking and damage, enemy death, and ambient lawn life. Each player action and major combat state change produces a visible response.
