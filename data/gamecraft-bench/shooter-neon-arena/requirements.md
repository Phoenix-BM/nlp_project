# Overview

Neon Arena is a complete, polished twin-stick arena shooter built in Godot 4. The player pilots a neon ship inside a sealed geometric arena, survives escalating enemy waves, and pursues a high score by chaining kills under time pressure. Aggressive play preserves and increases the score multiplier; taking damage breaks the chain. Limited bombs provide emergency screen clearing at the cost of enemies that could otherwise extend the chain. Multiple arenas, changing hazards, upgrades, and recurring bosses require the player to adapt throughout a run.

The game shall present a cohesive neon-wireframe visual identity across gameplay, menus, HUD, effects, and all content. Primary game objects and content variants shall use authored sprite or illustrated assets, carefully composed textured visuals, and distinct silhouettes rather than relying entirely on untextured primitives, solid-color rectangles, raw geometric drawing, or default Godot controls.

## Game Purpose

The game shall deliver a short, replayable score-attack experience in which the player balances survival against the risk of maintaining a kill chain. A complete run shall support the uninterrupted flow from title screen through arena selection, gameplay, between-wave upgrades, boss encounters, and a final performance summary without requiring the executable to restart.

# Functional Requirements

## Application and Screen Flow

- **FR-01 — Startup:** Normal startup shall open on a pulsing, animated title screen that prominently displays the name **Neon Arena** and neon-geometric themed imagery. It shall not begin directly in gameplay.
- **FR-02 — Arena selection:** The title flow shall provide an arena-selection interface containing at least three selectable arenas. Each selection shall communicate the arena's distinct layout or hazards visually before play begins.
- **FR-03 — Run start:** Confirming an arena shall start gameplay in that arena immediately, with the player ship initially positioned near the arena center.
- **FR-04 — Continuous flow:** The game shall transition between the title screen, arena selection, gameplay, upgrade prompts, resumed gameplay, and game-over summary within one running session. Transitions shall remain visually styled and shall not expose incomplete scenes or require workarounds.
- **FR-05 — Replay navigation:** From game over, the player shall be able to begin another run or return to arena selection without restarting the executable.

## Player Control and Combat

- **FR-06 — Movement:** The player ship shall move freely and responsively in all directions within the traversable bounds of the selected arena. Arena walls shall prevent the ship from leaving the playable area.
- **FR-07 — Independent aiming:** Movement and aiming shall be independent. Keyboard controls shall support WASD for movement and arrow keys for aim direction; equivalent twin-stick gamepad input shall use one stick for movement and the other for aiming.
- **FR-08 — Continuous fire:** While a non-zero aim direction is supplied, the ship shall fire continuously in that direction at the currently configured fire rate. Aim direction shall not be locked to movement direction.
- **FR-09 — Weapons:** Player shots shall damage hostile targets on contact. The default weapon and every upgraded form shall provide visible projectile art and trails that make direction, spread, and special behavior readable.
- **FR-10 — Bomb activation:** The player shall have an explicit bomb input. Activating it when bomb stock is greater than zero shall consume exactly one bomb and clear active enemies and hostile projectiles from the playfield.
- **FR-11 — Bomb limits and replenishment:** Bomb use shall be limited by a small visible stock. Stock shall not regenerate freely; it may be replenished by collectible bomb pickups or the extra-bomb upgrade. Bomb stock shall never exceed the implementation's clearly defined maximum.
- **FR-12 — Bomb feedback:** A bomb shall produce a dramatic, screen-wide neon effect that is visibly distinct from ordinary shots and explosions. Attempting to activate a bomb with zero stock shall not clear the screen or reduce stock below zero.

## Lives, Damage, and Respawn

- **FR-13 — Damage sources:** Contact with an enemy, hostile projectile, or active damaging arena hazard shall cost one life unless the player is currently protected by respawn invulnerability.
- **FR-14 — Damage response:** A hit shall trigger a clearly visible hit/death effect, remove one life, reset the active kill-chain bonus to zero, and return the effective score multiplier to its 1× baseline.
- **FR-15 — Respawn:** If at least one life remains after a hit, the ship shall respawn at a valid safe position with a visible respawn animation and a brief, visibly indicated invulnerability period that prevents immediate repeated life loss.
- **FR-16 — Game over:** If no lives remain, active play shall stop and the game shall transition to the game-over summary. Lives shall never display a negative value.

## Score, Multiplier, and Graze Systems

- **FR-17 — Score:** Destroying an enemy shall award points. Awarded kill points shall be multiplied by the effective multiplier active at the moment of the kill, and the HUD score shall update immediately.
- **FR-18 — Kill chain:** Each consecutive kill made before the chain timer expires shall increase the visible chain and score multiplier. The multiplier shall therefore produce observably larger point awards for otherwise equivalent kills.
- **FR-19 — Chain window:** Every qualifying kill shall refill or restart a short, visible multiplier timer. A continuously depleting timer bar shall show the remaining chain window.
- **FR-20 — Chain expiration:** If the chain timer reaches zero before another qualifying kill, the accumulated chain bonus shall end and the effective scoring multiplier shall return to 1×. Taking any player damage shall perform the same reset immediately, regardless of remaining timer.
- **FR-21 — Multiplier feedback:** Multiplier increases and resets shall animate or flash prominently in the HUD so that the player can distinguish them during combat.
- **FR-22 — Graze bonus:** A hostile projectile passing within a defined near-miss radius of the ship without hitting it shall count as a graze and add to a secondary graze bonus. A projectile shall award at most one graze per pass, and an actual hit shall not also award a graze. The current graze result shall be visible during play and included in scoring or the final score breakdown.
- **FR-23 — Run statistics:** During a run, the game shall track at minimum final score, multiplier-related performance, highest kill chain, waves survived, graze performance, selected arena, and arena-specific leaderboard position or performance rank.

## Waves and Enemies

- **FR-24 — Wave structure:** Enemies shall enter in discrete numbered waves. Every wave shall begin with a clear, readable wave-start announcement before or as spawning begins.
- **FR-25 — Edge spawning:** Regular enemies shall spawn from arena edges or designated edge entry points, not directly on top of the player. Spawn placement shall preserve a reaction opportunity and shall not place an enemy inside blocking geometry.
- **FR-26 — Escalation:** Later waves shall increase challenge through greater enemy counts, tougher combinations, new enemy types, faster or denser attacks, or compatible combinations of these factors.
- **FR-27 — Enemy roster:** The game shall include at least five visually distinct enemy types with genuinely different behavior:
  - darts that rush or charge the player;
  - hexagons that split into smaller threats when destroyed;
  - diamonds that home toward the player;
  - shielded rings whose shield visibly blocks damage until its protection is bypassed or broken;
  - ranged shooters that circle, strafe, or maintain distance while firing hostile projectiles.
- **FR-28 — Enemy readability:** Each enemy type shall have distinct authored artwork or composed visuals, silhouette, movement cues, and attack feedback sufficient to identify its behavior during combat. Merely recoloring behaviorally identical enemies shall not constitute a distinct type.
- **FR-29 — Defeat feedback:** Enemy destruction shall immediately remove or transform the defeated threat, award its scoring result, and trigger a visible neon explosion or equivalent destruction animation.

## Arenas and Dynamic Hazards

- **FR-30 — Arena roster:** The game shall provide at least three playable arenas. The arenas shall differ in traversable layout, wall configuration, and hazard placement, not solely in name or color.
- **FR-31 — Strategic differences:** Each arena's geometry and hazards shall require a meaningfully different movement strategy, such as navigating lanes or obstacles, avoiding periodically unsafe regions, or compensating for localized movement forces.
- **FR-32 — Authored presentation:** Each arena shall use visually distinct authored background, wall, and hazard assets or carefully composed textured elements while retaining the common neon-geometric art direction.
- **FR-33 — Arena shifts:** During gameplay, an arena may change state through clearly telegraphed events including retracting walls, igniting hazard zones, or appearing gravity wells. Any geometry change shall avoid trapping the player in blocking geometry.
- **FR-34 — Hazard telegraphing:** Damaging or movement-altering hazards shall visually warn the player before activation, visibly distinguish inactive, warning, and active states, and animate while active. Gravity wells shall visibly communicate their area and pull direction or effect.

## Between-Wave Upgrades

- **FR-35 — Upgrade timing:** At designated wave completions, gameplay shall pause or otherwise prevent combat damage while a brief, styled upgrade prompt is displayed. Resolving the prompt shall resume the same run in the next wave.
- **FR-36 — Upgrade choice:** The prompt shall offer a clear choice among available upgrades and shall describe each option's effect. The player shall be able to select one offered upgrade using supported input.
- **FR-37 — Upgrade variety:** The upgrade system shall contain at least four distinct, functional modifications drawn from the following set, with at least four represented in a run's upgrade pool:
  - wider spread, adding or widening multiple projectile paths;
  - faster fire rate, reducing time between shots;
  - piercing shots, allowing shots to pass through and damage additional targets;
  - homing shots, visibly steering shots toward valid hostile targets;
  - extra bomb, immediately increasing bomb stock by one up to its maximum.
- **FR-38 — Observable effects:** A selected upgrade shall alter gameplay immediately and visibly; upgrades shall not be cosmetic or text-only. Weapon upgrades shall be reflected in projectile patterns, timing, trajectories, or hit behavior, and bomb upgrades shall update the HUD stock.
- **FR-39 — Upgrade art:** Upgrade choices shall use styled panels and distinct icons or illustrated elements consistent with the neon theme rather than raw default widgets or plain text alone.

## Boss Encounters

- **FR-40 — Boss cadence:** A boss encounter shall occur every few waves according to a consistent cadence that is communicated through the wave flow.
- **FR-41 — Boss identity:** A boss shall be visually and behaviorally distinct from regular enemies, with authored boss visuals, a clear entrance, and visible health or phase-state feedback.
- **FR-42 — Multi-phase behavior:** Each boss encounter shall contain at least two discernibly different phases. A health threshold, elapsed phase interval, or equivalent defined trigger shall transition the boss to a new attack pattern.
- **FR-43 — Patterned attacks:** Boss attacks shall use recognizable projectile or movement patterns distinct from ordinary enemy behavior. Phase changes shall alter the pattern, timing, movement, or compatible combination and provide a visible transition cue.

## HUD, Results, and Presentation

- **FR-44 — Combat HUD:** During gameplay, the HUD shall simultaneously and legibly display score, effective multiplier, multiplier timer bar, remaining lives, bomb stock, and current wave number in stable, non-overlapping screen regions. Graze status shall also be visible without obscuring required information or the playfield.
- **FR-45 — HUD styling:** HUD panels, prompts, and buttons shall use a coherent custom neon theme with glowing borders, custom or deliberately styled fonts, icons, and authored decorative elements. Raw Godot default controls shall not remain visible in the shipped presentation.
- **FR-46 — Game-over summary:** The game-over screen shall show a readable breakdown containing final score, multiplier statistics, highest chain, waves survived, graze performance, the selected arena, and the player's arena-specific leaderboard position or performance rank. It shall show more than a single total-score value.
- **FR-47 — Visual feedback:** Firing shall show projectile trails; kills shall show explosions; multiplier changes shall pulse or flash; player damage and respawn shall show dedicated effects; bombs shall have screen-wide payoff; and active hazards and enemies shall animate.
- **FR-48 — Visual consistency:** Title, arena selection, arenas, player, enemies, projectiles, effects, HUD, upgrade prompt, and game-over screen shall share a consistent neon-wireframe/geometric palette and rendering style. Gameplay actors shall have distinct, readable silhouettes.

## Runtime and Boundary Behavior

- **FR-49 — Paused overlays:** While an upgrade prompt or game-over overlay is active, ordinary gameplay input shall not move, fire, damage, or otherwise advance the player state behind the overlay.
- **FR-50 — Playfield integrity:** Player movement, enemy spawning, respawning, pickups, and dynamic arena changes shall respect current walls and playable boundaries.
- **FR-51 — Runtime stability:** The Godot 4 project shall launch successfully from `/workspace/game/`, enter its normal startup flow, and run without fatal errors.

# Acceptance Criteria

- **AC-01 (FR-01–FR-05, V1–V2):** Launching the game displays a pulsing, styled **Neon Arena** title screen; a tester can select one of at least three arenas, play, receive an upgrade prompt, reach game over, and navigate to another run without restarting the executable.
- **AC-02 (FR-06–FR-09, M1):** Using WASD moves the ship horizontally, vertically, and diagonally within the arena while arrow-key aim independently changes the continuous firing direction. Equivalent gamepad twin-stick control is available, and walls contain the ship.
- **AC-03 (FR-17–FR-21, M2):** Consecutive kills before the visible timer expires increase the displayed multiplier and increase awarded points. Timer expiration or one damaging hit clears the accumulated bonus and returns scoring to 1×; the HUD visibly signals each change.
- **AC-04 (FR-24–FR-29, M3, D2):** Waves are numbered and announced, spawn threats from arena edges, and demonstrably escalate. Across play, at least five distinct enemies exhibit rushing, splitting, homing, shielded, and ranged/circling behaviors with distinguishable authored visuals.
- **AC-05 (FR-10–FR-12, M4):** A bomb with available stock consumes one unit, removes active enemies and hostile projectiles, and plays a dramatic screen-wide effect. With zero stock, the input performs no clear. A pickup or extra-bomb upgrade can replenish stock.
- **AC-06 (FR-13–FR-16, M5):** Enemy contact, a hostile projectile, or an active damaging hazard removes one life and produces visible death/hit and respawn feedback. Temporary respawn protection prevents immediate repeat damage. Losing the last life opens game over.
- **AC-07 (FR-22–FR-23):** Passing close to a hostile projectile without collision visibly awards one graze at most for that projectile; a collision does not award a graze, and graze performance is retained for the run summary.
- **AC-08 (FR-30–FR-34, D1):** At least three selectable arenas have demonstrably different wall layouts and hazard placements, distinct authored presentation, telegraphed animated hazards, and different viable movement routes. They are not identical layouts with color swaps.
- **AC-09 (FR-35–FR-39, D3):** A protected between-wave prompt offers functional choices from a pool containing at least four of spread, fire-rate, piercing, homing, and extra-bomb upgrades. Selecting each available option produces an immediate, observable combat or stock change.
- **AC-10 (FR-40–FR-43, D4):** A boss enters after a defined multi-wave interval, presents boss-specific patterned attacks, and visibly transitions through at least two distinct attack phases.
- **AC-11 (FR-44–FR-46, V3, D5):** During play, score, multiplier, multiplier timer, lives, bombs, wave number, and graze status remain readable and non-overlapping. Game over reports final score, multiplier performance, highest chain, waves survived, graze performance, selected arena, and arena-specific position or rank.
- **AC-12 (FR-47–FR-48, V4, A1–A4):** The complete game uses a coherent neon-geometric art direction and styled UI. Player, enemy, projectile, arena, and content variants use distinct authored or carefully composed textured visuals; firing trails, explosions, multiplier pulses, damage/respawn effects, screen-wide bomb effects, movement animation, and hazard animation are visibly present. Default widgets, unstyled rectangles, and untextured programmatic shapes do not dominate the presentation.
- **AC-13 (FR-49–FR-50):** Upgrade and game-over overlays prevent hidden gameplay activity, and no player spawn, enemy spawn, pickup, or arena shift places an entity outside bounds or inside blocking geometry.
- **AC-14 (FR-51, BUILD):** Running `godot --headless --path /workspace/game --quit-after 5` exits with code 0 and produces no fatal errors.
