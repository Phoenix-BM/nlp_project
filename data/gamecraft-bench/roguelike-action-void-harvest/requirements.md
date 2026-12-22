# Overview

Void Harvest is a complete, compact survivor-like action game implemented in Godot 4. A fragile hero enters a hostile cosmic arena, moves to evade increasingly dense enemy swarms, and attacks entirely through automatic weapons. Defeated enemies leave collectible XP shards; collecting enough XP pauses or visibly slows combat and presents three upgrade choices that alter the current run. The run advances through a visible, time-based difficulty ladder and ends in victory after the final threat is overcome or in defeat when the hero loses all HP.

The game must present a coherent, original visual identity built around void insects, rust alchemy, signal technology, magnetic weapons, tether drones, and crystalline hazards. All major gameplay objects and screens must use authored illustrated or pixel-art assets rather than relying primarily on default Godot controls, solid-color rectangles, or untextured geometric primitives. The design must not resemble a direct visual or thematic reskin of Vampire Survivors or another established survivor game.

## Game Purpose

The player must survive by making two kinds of meaningful decisions: real-time positioning and level-up selections. The player does not aim or fire manually. Hero selection establishes the initial strategy through a unique starting weapon and passive, while upgrades progressively transform the hero into a visually and mechanically distinct weapon system. Increasing enemy density, varied enemy roles, and a boss or elite mechanic must force continued movement rather than allow the player to remain stationary and absorb damage.

# Functional Requirements

## 1. Game Flow and Screens

- The game must launch at a styled title screen branded **Void Harvest**, not directly in the arena.
- The title screen must provide an in-game control that proceeds to character selection.
- Character selection must occur before every new run and must present at least three original heroes. Each hero entry must visibly show a distinct name, authored portrait or silhouette, starting weapon, and gameplay-affecting passive or stat difference.
- Selecting a hero and confirming the choice must start the arena immediately with that hero's stated starting weapon and passive/stat modifier active.
- The complete flow—title, character selection, arena, and result screen—must be navigable through functional in-game UI without restarting the application.
- Reaching zero HP must halt combat and open a styled defeat screen. Completing the final survival objective or defeating the designated final threat must halt combat and open a styled victory screen.
- Both result screens must state the outcome and offer functional **Retry** and **Return to Title** controls. Retry must start a new run through character selection or repeat the run with a clearly indicated hero choice; Return to Title must restore the title screen.
- Title-to-selection, selection-to-arena, level-up, and arena-to-result transitions must use visible fades, slides, scaling, tweening, or equivalent multi-frame treatment rather than untreated hard cuts.

## 2. Player Control and Arena

- The player must move continuously and responsively using WASD, arrow keys, or both. Holding two perpendicular directions must produce smooth diagonal movement rather than teleportation or grid-step movement.
- The playable arena may be bounded or scrolling. Collision or position clamping must prevent the hero from leaving its playable limits.
- The hero's movement must have readable multi-frame animation or authored tweened motion, and the hero must remain visually distinguishable from enemies, attacks, pickups, and hazards.
- The player must not have a manual fire control. Positioning and upgrade selection are the only required combat inputs.
- Enemy contact, hostile projectiles, and boss/elite hazards must be capable of reducing hero HP. Damage must respect a defined hit interval or invulnerability window so a single overlap does not remove the entire HP pool in one frame.
- When damaged, the hero must show multi-frame feedback such as a flash, impact animation, particles, knock response, or screen shake, and the HUD HP display must update.

## 3. Enemy Spawning and Combat Roles

- During active combat, enemies must spawn continuously from outside the visible play area or from identifiable arena-edge spawn points. They must not spawn directly on the hero.
- Spawn groups must become large enough to create survivor-like crowd pressure, while preserving visible gaps that can be navigated through player movement.
- Enemies must pursue or otherwise threaten the hero and must collide or interact with the hero and the player's attacks.
- The game must include at least four visually distinct enemy archetypes with different authored silhouettes and readable behavior roles. Differences must be mechanical and visual, not only names, colors, or numeric stats.
- At least two of the four archetypes must use behavior beyond direct pursuit. The roster must include suitable roles such as a telegraphed charger, ranged attacker, splitter, shield bearer, summoner, burrower, or hazard layer.
- Each non-pursuit behavior must have readable anticipation and execution. For example, a charger must signal its path before accelerating, a ranged unit must visibly launch a hostile projectile, and a splitter must visibly create smaller enemies on death.
- Enemies must have finite HP. Player weapon impacts must reduce HP, and surviving enemies must provide visible hit feedback through a flash, spark, recoil, damage tick, or enemy HP indicator.
- Enemy death must use a visible multi-frame effect or animation rather than an unexplained single-frame disappearance.

## 4. Automatic Weapons and Damage

- The selected hero's starting weapon must begin attacking automatically after the arena starts, without clicks or repeated attack-button input.
- At least one weapon must independently select or aim toward an enemy while the hero is moving.
- Every attack must have a visible authored effect—such as a projectile, beam, pulse, mine, drone, or burst—that makes its origin, travel or active area, and impact understandable.
- Weapon effects must detect valid enemies, apply damage, and visibly contribute to enemy defeat. Purely decorative weapon effects do not satisfy this requirement.
- The arsenal must expose at least five original weapon identities by distinct name and icon. Their presentation and behavior should draw from the game's void-technology identity; acceptable identities include magnetic rail bursts, signal flares, tether drones, shard mines, and rust-alchemy pulses.
- Weapon identities must not all reuse the same attack with renamed labels or stat changes. Across the arsenal, implementations must include clearly different logic such as targeted bursts, delayed mines, bouncing shots, chained beams, orbiting drones, or radial pulses.
- A single run must allow at least three different weapon identities to be active and visibly attacking at the same time.
- Weapon upgrades must visibly alter their related attacks where applicable, including changes such as projectile count, arc width, attack cadence, area, range, chaining, duration, orbiting object count, or a new attack pattern.

## 5. XP, Levels, and Upgrade Economy

- Every defeated standard enemy must drop at least one visible XP shard, gem, or thematically equivalent energy pickup into the arena. A drop must exist as an arena object; XP must not be granted invisibly at the moment of enemy death.
- XP pickups must remain visible until collected or until a documented cleanup rule converts or combines them without losing their XP value.
- When the hero enters collection range, pickups must visibly travel toward the hero over multiple frames before collection. Collection must produce a flash, particle, sound-compatible visual cue, or similar perceptible effect.
- Collecting a pickup must increase the permanently visible XP meter. The meter fill must animate rather than jump without feedback.
- When the XP threshold is reached, the hero's level must increase and active combat must pause or visibly slow enough that the player can safely choose an upgrade.
- Every level-up must display a styled overlay containing exactly or at least three simultaneously available choices. Each choice must show a name, distinct icon, and concise text describing its gameplay effect.
- The choice pool must support all three categories described by the game vision: a new weapon, a stat boost, and a weapon improvement or evolution. A particular offer need not contain one of each category if the run state makes that impossible, but the overall upgrade system must expose all categories during play.
- Selecting one choice must close the overlay, resume combat, and immediately apply the stated effect for the remainder of the run. The effect must be observable in gameplay or the HUD.
- If enough XP is collected to gain multiple levels, the game must preserve the excess XP and resolve each earned upgrade choice without discarding progress.
- Weapon evolutions must produce a conspicuous persistent change in attack behavior or presentation, not only a hidden numeric increase.

## 6. Time-Based Difficulty and Final Threat

- A permanently visible survival timer and a wave or phase label must communicate run progression.
- The run must contain at least three legible time-based phases, such as early, escalation, and final. Phase changes must occur during one continuous replay and must be announced through the HUD and a visible transition cue.
- Each phase transition must change at least two pressure variables. Eligible variables are spawn rate, number of concurrent enemies, enemy composition, elite presence, arena hazards, or movement constraints.
- Early combat must establish basic swarm navigation. Later phases must introduce mixed enemy roles and greater density or speed. The final phase must introduce an elite, mini-boss, or boss-like threat.
- At least one elite or final-wave enemy must have a bespoke mechanic that forces repositioning rather than functioning only as a larger, higher-HP normal enemy.
- The bespoke mechanic must present a visible warning across multiple frames before impact and visible impact feedback afterward. Valid mechanics include telegraphed area attacks, summons, shields, lane sweeps, projectile patterns, pull/push zones, or temporary arena hazards.
- The elite/final threat must be capable of damaging the hero and must execute its mechanic repeatedly or for long enough that the player can observe and respond to it.
- The victory condition must be explicit and achievable, tied to surviving the defined duration, defeating the final threat, or both. Combat must not continue indefinitely after the condition is met.

## 7. Combat HUD and Information

- At 1280×720, the arena HUD must permanently display the following during active combat: current and maximum HP, an XP/level bar, current level, survival timer, current phase or wave, and a weapon loadout strip.
- The weapon loadout strip must show the icon and identity of every currently owned weapon; weapon rank or evolution state must be shown where relevant.
- HUD elements must occupy styled, deliberate regions and must not overlap one another, the level-up choices, or required result-screen controls at 1280×720.
- HP and XP changes must be readable through animated bars or equivalent multi-frame indicators. Critical values must not rely exclusively on transient floating text.
- Paused/slow-motion level-up state and terminal victory/defeat state must be visually distinct from active combat.

## 8. Visual Readability, Art, and Feedback

- Title, hero portraits, hero sprites, enemy archetypes, elite/final threat, weapon icons and effects, XP pickups, arena, HUD, upgrade overlay, and result screens must share a coherent cosmic void/rust/signal art direction.
- Player, enemies, elite enemies, friendly projectiles, hostile projectiles, XP pickups, and hazards must be distinguishable at 1280×720 through silhouette, scale, color palette, animation, or a combination of these. Color alone must not be the sole distinction between enemy archetypes.
- Authored sprites, illustrated elements, textures, and icons must carry the presentation. Default Godot widgets and raw programmatic shapes may be used as structural support but must not dominate the visible game.
- Enemy and player movement, attacks, pickup attraction, deaths, level-up presentation, elite warnings, and result transitions must use smooth multi-frame animation or tweening.
- Weapon hits must show impact feedback; pickups must show attraction and collection feedback; level-up must show an arrival and selection response; elite attacks must distinguish warning from impact; and results must use a visible transition.
- Visual effects must preserve gameplay readability: effects may not obscure the hero, imminent hazards, or navigable gaps for sustained periods.

## 9. Continuous Run and State Integrity

- The complete survivor loop must function continuously in a single run: movement, enemy spawning and pursuit, automatic attack, damage, enemy death, XP drop, pickup collection, XP fill, level-up choice, upgrade application, and resumed combat.
- Opening a level-up choice must freeze or consistently slow all hostile simulation, including enemies, hostile attacks, spawn timing, and damaging hazards; the player must not take unavoidable full-speed damage while choosing.
- Gameplay timers and enemy spawning must stop once victory or defeat is declared.
- Starting a retry or new run must reset transient run state, including HP, XP, level, timer, phase, enemies, pickups, hazards, temporary upgrades, and weapon loadout, then apply only the newly selected hero's starting configuration.
- UI input during title, character selection, level-up, and result states must not accidentally move the hero, fire a manual attack, or activate hidden arena controls.

## 10. Technical and Delivery Requirements

- The delivered game must be a Godot 4 project located at `/workspace/game/` in its evaluation environment.
- Running `godot --headless --path /workspace/game --quit-after 5` must exit with code 0 and produce no fatal errors.
- The default project configuration must render the UI and gameplay correctly at 1280×720.
- All screens, assets, and gameplay required above must be part of the normal playable flow rather than isolated debug scenes or evaluator-only demonstrations.

# Acceptance Criteria

The implementation is accepted when all of the following can be observed in a normal launch and continuous play session:

1. The Godot 4 project passes the specified headless launch command without fatal errors and opens on a styled Void Harvest title screen.
2. In-game navigation reaches a selection screen containing at least three original heroes, each with a distinct authored portrait/silhouette, name, starting weapon, and visible gameplay difference; the selected configuration is active when the arena begins.
3. WASD and/or arrow-key input moves the hero smoothly in cardinal and diagonal directions, and the hero cannot leave the arena bounds.
4. Enemies continuously enter from beyond the view or arena edges, pursue or threaten the player, and form survivor-like groups without spawning on the hero.
5. At least four visually and behaviorally distinct enemy archetypes appear in the run, and at least two demonstrate a readable non-pursuit behavior.
6. The starting weapon attacks without manual firing, at least one attack independently targets enemies while the hero moves, visible impacts reduce enemy HP, and hits and deaths have multi-frame feedback.
7. Enemy deaths leave visible XP pickups; pickups remain in the arena, visibly magnetize toward the hero, animate on collection, and increase the always-visible XP/level meter.
8. Filling the XP meter pauses or clearly slows all hostile action and displays a styled level-up overlay with at least three choices, each with a name, icon, and effect description. Selecting a choice visibly and persistently changes the run before combat resumes.
9. The arsenal exposes at least five named and iconized weapon identities with genuinely different attack logic, and upgrades permit at least three distinct weapons to attack concurrently in one run.
10. A visible timer and phase/wave indicator communicate at least three phases in a single run. Every phase changes at least two pressure variables, and later phases visibly increase density and enemy-role variety.
11. An elite, mini-boss, or final threat uses a bespoke, damaging positioning mechanic with a multi-frame warning and impact, and is not merely a scaled-up normal enemy.
12. At 1280×720, current/max HP, XP bar and level, survival timer, phase/wave, and current weapon loadout remain readable in styled, non-overlapping HUD regions throughout active combat.
13. Player, standard enemies, elite threats, friendly and hostile attacks, hazards, and XP rewards remain distinguishable during dense combat, and visual effects do not hide actionable warnings or movement gaps.
14. The player can reach both terminal outcomes: zero HP produces defeat and satisfying the final objective produces victory. Each outcome halts combat and displays a styled screen with working Retry and Return to Title controls.
15. Retrying or starting another run resets all prior run state and reapplies only the newly selected hero's initial weapon and passive/stat configuration.
16. The full title-to-result experience uses a consistent original cosmic void aesthetic, authored visual assets, and multi-frame motion/feedback for movement, attacks, damage, deaths, pickups, level-ups, elite warnings, and screen transitions.
