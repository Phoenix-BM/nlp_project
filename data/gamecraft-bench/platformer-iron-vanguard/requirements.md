# Overview

Iron Vanguard is a complete, playable 2D top-down, grid-based tactical tank-defense micro-game built in Godot 4. The player controls a lone tank defending a command core from escalating enemy waves across multiple selectable defense zones. Deliberate positioning, terrain management, target prioritization, and restrained firing define play: movement follows the battlefield grid and only one player shell may be active at a time.

The complete player flow is title screen → tactical map and zone selection → combat → victory or defeat result → tactical map. Winning a zone unlocks further zones, and unlock progress persists between application sessions.

## Game Purpose

The game shall create tense, readable tactical defense encounters in which the player balances intercepting enemy columns against remaining close enough to protect the command core. Brick barricades provide temporary cover, steel walls create permanent lanes and choke points, and mud penalizes careless movement. A single enemy shell striking the core ends the defense immediately, while damage to the player consumes armor and eventually lives. The intended presentation is a polished gritty-dieselpunk vertical slice using rusted iron, textured industrial surfaces, deep shadows, neon hazard accents, and strong impact effects rather than placeholder geometry or default UI.

# Functional Requirements

## 1. Application Flow and Persistent Progression

- **FR-1.1 — Startup:** Launching the project shall open a themed title screen without requiring editor interaction. The title screen shall identify the game as **Iron Vanguard** and provide a clear action to enter the tactical map. [Trace: M5, V4, A1, A3]
- **FR-1.2 — Tactical map:** The tactical map shall show at least two named defense zones as visually distinct locations. It shall clearly distinguish selectable/unlocked zones from locked zones and allow the player to start any unlocked zone. [Trace: M5, D3, V4, A3]
- **FR-1.3 — Zone differentiation:** Each playable zone shall use a different grid layout, wall placement, and enemy-wave composition. These differences shall create distinct movement lanes and tactical priorities rather than cosmetic variations of one battlefield. [Trace: D3]
- **FR-1.4 — Unlocking:** The first zone shall be available on a new save. Winning a zone shall unlock the next zone. Unlock state shall be saved locally and restored after the application is closed and relaunched. Locked zones shall not be startable. [Trace: M5]
- **FR-1.5 — Results loop:** Combat shall end in a victory or defeat presentation. The result presentation shall provide a clear way to return to the tactical map without relaunching the game. [Trace: M4, M5, V4]
- **FR-1.6 — Transition polish:** Changes between title, map, combat, and result states shall use a fade, wipe, or equivalent eased visual transition rather than an unexplained hard cut. [Trace: A4]

## 2. Battlefield and Player Control

- **FR-2.1 — Grid:** Combat shall occur on a visible, bounded two-dimensional grid. Grid boundaries and occupied cells shall be readable during play. Tanks shall not leave the battlefield. [Trace: M1, V1]
- **FR-2.2 — Movement input:** Arrow keys and/or WASD shall move the player tank in discrete, grid-aligned steps. A move into an impassable cell, another tank, or beyond the battlefield shall be rejected without changing the tank's cell. [Trace: M1, D1]
- **FR-2.3 — Facing:** The player tank and turret shall visibly face the most recent valid directional input. The illustrated turret/hull orientation shall make all four firing directions discernible. [Trace: M1, A2, A4]
- **FR-2.4 — Movement animation:** Movement between adjacent cells shall be visibly interpolated rather than instantaneous teleportation, and tank treads shall animate while the tank is moving. Input shall not allow movement interpolation to bypass grid collision. [Trace: A4]
- **FR-2.5 — Firing:** Pressing Space shall fire a shell in a straight line from the tank's muzzle in its current facing direction. Firing shall produce a visible muzzle flash, shell sprite, and travel trail. [Trace: M1, V3, A4]
- **FR-2.6 — Single-shell limit:** No more than one player-owned shell shall exist at any time. Space presses received while that shell remains active shall not create another shell. The player may fire again after the existing shell is destroyed by collision or leaves the battlefield. [Trace: M1]

## 3. Terrain Rules

- **FR-3.1 — Brick barricades:** Brick barricades shall block tank movement and shells. A player shell striking a brick barricade shall destroy the affected barricade entity or destructible segment, remove its collision from game state, and show a brick-specific impact with scattered debris. [Trace: M3, D1, V3, A4]
- **FR-3.2 — Steel walls:** Steel walls shall block player tanks, enemy tanks, and all shells. Steel walls shall take no damage and shall remain present after impacts; shell impact feedback shall visibly differ from brick damage. [Trace: M3, D1, V3]
- **FR-3.3 — Mud:** Mud/hazard patches shall be traversable but shall visibly reduce tank movement speed while a tank crosses them. They shall not be treated as walls. [Trace: D1]
- **FR-3.4 — Terrain readability:** Brick, steel, and mud shall all occur in playable battlefields, have materially different textured/illustrated assets, and be identifiable without relying on text labels or simple color swaps. [Trace: D1, V1, A2]

## 4. Enemies and Waves

- **FR-4.1 — Spawn zones:** Enemies shall enter from designated spawn cells at the top/screen edge of the battlefield. Spawn locations shall be visually indicated and shall not place enemies inside walls or other tanks. [Trace: M2]
- **FR-4.2 — Wave structure:** Each zone shall contain multiple discrete waves. Enemies shall enter according to the active wave's spawn schedule rather than all appearing simultaneously. The next wave shall begin only according to a clearly defined wave sequence, and victory shall not occur while later queued enemies remain. [Trace: M2, D5]
- **FR-4.3 — Escalation:** Within each zone, later waves shall be more difficult than earlier waves through at least one observable change: more enemies, tougher enemy types, or shorter spawn intervals. [Trace: D5]
- **FR-4.4 — Autonomous navigation:** Every active enemy shall autonomously pursue either the command core or the player according to its type. Its route selection shall navigate around brick and steel obstacles and shall not pass through walls. [Trace: M2]
- **FR-4.5 — Enemy attack:** When an enemy has an unobstructed horizontal or vertical firing line to its current target, it shall be capable of firing a linear enemy shell toward that target. Walls and other valid collision targets shall intercept that shell. [Trace: M2, M3]
- **FR-4.6 — Enemy variety:** At least three mechanically and visually distinct enemy types shall appear across the game:
  - a fast scout that prioritizes rushing the command core;
  - a heavy tank that requires multiple player-shell hits to destroy; and
  - a visibly cargo-bearing carrier that drops salvage when destroyed.
  Differences shall include behavior or combat statistics, not color alone, and each type shall use a distinct illustrated armored silhouette. [Trace: D2, A2]
- **FR-4.7 — Enemy destruction:** When an enemy's durability reaches zero, it shall be removed from movement, targeting, collision, and the remaining-enemy count, and shall display a multi-frame or particle-burst explosion. [Trace: M3, V3, A4]

## 5. Projectiles, Damage, Lives, and Core

- **FR-5.1 — Projectile collision:** Shell collision shall be evaluated against tanks, the command core, brick barricades, steel walls, and battlefield bounds. A shell shall be removed after its first blocking collision or after leaving the battlefield and shall not damage objects behind that collision. [Trace: M3]
- **FR-5.2 — Player attacks:** Player shells shall damage enemies and destroy destructible brick barricades. Player-shell impacts on enemies, bricks, and steel shall have visibly distinct feedback. [Trace: M3, V3]
- **FR-5.3 — Player armor:** Enemy shells striking the player shall remove armor/hull durability one layer at a time and visibly degrade the tank's hull or armor indicator. [Trace: M3, V2, V3]
- **FR-5.4 — Life loss:** When player armor reaches zero, one life shall be spent. If at least one life remains, the player shall be restored to a valid player spawn cell with armor restored for continued play and brief, clearly visible recovery protection sufficient to prevent immediate repeated damage at respawn. [Trace: M4]
- **FR-5.5 — Lives defeat:** If armor reaches zero when no additional life remains, combat shall end in defeat. [Trace: M4]
- **FR-5.6 — Core failure:** The command core shall be visually prominent, glowing, and adjacent to the player's initial deployment area. Its gameplay health is one hit: the first enemy shell collision with the core shall trigger a critical alarm and immediate defeat. Enemies that successfully reach or attack the core must therefore create an immediate terminal threat. [Trace: M3, M4, V1, V2, V3, A2]
- **FR-5.7 — Entity cleanup:** Destroyed shells, tanks, and barricades shall cease all movement, collision, targeting, and damage behavior and shall be removed from active game state after their destruction feedback completes. [Trace: M3]

## 6. Salvage and Power-Ups

- **FR-6.1 — Carrier drops:** Destroying a carrier shall create a visible collectible salvage item on a valid battlefield cell at or near the carrier's destruction location. Salvage shall not apply automatically. [Trace: D4]
- **FR-6.2 — Collection:** The player shall collect salvage by moving the tank onto its cell. Collection shall remove the item and show an icon/effect and explicit pickup confirmation. Enemy movement over salvage shall not grant it to the player. [Trace: D4, V3]
- **FR-6.3 — Variety:** At least two visually distinct salvage types shall be obtainable, each providing an observable tactical advantage. Supported effects shall be selected from the following source-intended set:
  - **Armor repair:** immediately restores one or more missing armor layers without exceeding maximum armor.
  - **Fortification:** creates visibly temporary defensive barricades around valid open cells neighboring the command core; it shall not overwrite tanks, the core, or permanent steel.
  - **EMP:** visibly freezes all active enemies for a limited duration while leaving the player controllable.
  Each implemented effect shall have its own illustrated pickup asset rather than a label or color swap alone. [Trace: D4]
- **FR-6.4 — Effect state:** Temporary effect activation and remaining duration/status shall be visible in the combat HUD, and expiration shall visibly restore normal behavior or remove temporary fortifications as applicable. [Trace: V2, D4]

## 7. Victory, Defeat, and Metrics

- **FR-7.1 — Victory:** A zone shall trigger victory only after every enemy scheduled in every wave has spawned and been destroyed. Victory shall stop combat simulation and unlock the next zone when one exists. [Trace: M4, M5]
- **FR-7.2 — Defeat:** Core destruction or exhaustion of player lives shall trigger defeat immediately, stop combat simulation, and shall not unlock a new zone. [Trace: M4]
- **FR-7.3 — Results:** The result presentation shall clearly state victory or defeat and show accuracy metrics derived from the completed attempt, including player shots fired, successful hits, and hit percentage. The metrics shall be framed and legible. [Trace: V4]
- **FR-7.4 — Post-result navigation:** The player shall be able to acknowledge the result and return to the tactical map, where persisted unlock state and zone availability are updated. [Trace: M4, M5]

## 8. HUD, Readability, and Feedback

- **FR-8.1 — Persistent HUD:** During combat, stable non-overlapping HUD regions shall continuously show the current zone name, current/max player armor, remaining lives, remaining enemies including queued and active enemies, command core status, and active temporary power-up effects. [Trace: V2]
- **FR-8.2 — Battlefield identification:** Player tank, each enemy type, command core, bricks, steel, mud, shells, salvage, and grid cells shall remain distinguishable at a glance through silhouette, texture, iconography, and animation—not text labels alone. [Trace: V1]
- **FR-8.3 — Combat feedback:** Player firing shall show muzzle flash and shell motion; enemy and barricade destruction shall show explosions/debris; steel shall show a non-destructive ricochet or spark; player hits shall show hull degradation; salvage collection shall show confirmation; and a core hit shall trigger a visually urgent critical alarm. [Trace: V3]
- **FR-8.4 — Layout safety:** Title, tactical map, HUD, and result components shall remain inside the visible viewport, use readable contrast, and neither overlap one another nor obscure critical battlefield cells. No debug output shall appear in the shipped interface. [Trace: V4]

## 9. Visual and Presentation Requirements

- **FR-9.1 — Art direction:** All screens shall share a coherent gritty-dieselpunk treatment based on rust-iron plating, dark industrial shadows, textured concrete/metal, and restrained neon hazard-line accents. Bright generic placeholder colors and mismatched asset styles shall not be used. [Trace: A1]
- **FR-9.2 — Authored game art:** Battlefield tiles, tanks, turret/hull details, command core, shells, salvage, explosions, and debris shall use authored pixel-art, illustrated, or textured assets. Tanks shall have recognizable armored silhouettes and turret/hull separation. Primary gameplay objects shall not be plain rectangles, circles, solid fills, or untextured primitives. [Trace: M1–M5, D1–D5, V1–V3, A2]
- **FR-9.3 — Themed UI:** The title menu, tactical map, combat HUD, armor/life indicators, zone controls, and result panel shall use custom industrial frames, borders, icons, and a legible military-industrial type treatment. They shall not appear as naked default Godot controls or plain floating labels. [Trace: V2, V4, A3]
- **FR-9.4 — Effects:** Shells shall have visible trails; explosions shall use multi-frame or particle animation; bricks shall scatter debris when destroyed; tank movement shall animate treads; turrets shall visibly reorient; and screen transitions shall be eased. Effects shall preserve gameplay readability and not obscure essential state for extended periods. [Trace: V3, A4]

## 10. Technical and Runtime Requirements

- **FR-10.1 — Engine/project:** The game shall be a Godot 4 project located at `/workspace/game/` in the evaluation runtime. [Trace: instruction, BUILD]
- **FR-10.2 — Launch health:** `godot --headless --path /workspace/game --quit-after 5` shall exit with code 0 and produce no fatal errors. [Trace: BUILD]
- **FR-10.3 — Complete slice:** All required screens and gameplay systems shall be connected and usable in a normal run; no editor manipulation, manual file editing, or relaunch shall be required to complete a combat attempt and return to zone selection. [Trace: M4, M5]

# Acceptance Criteria

- **AC-1 — Build and boot:** Given the completed project, when the prescribed headless launch command runs, then it exits successfully without fatal errors; when launched interactively, the Iron Vanguard title screen appears. [Covers: BUILD, FR-1.1, FR-10.1–10.2]
- **AC-2 — Complete navigation loop:** Given a new save, when the player enters the tactical map, selects the first unlocked zone, completes combat, views the result, and acknowledges it, then the game returns to the tactical map without relaunching. [Covers: M4, M5, FR-1.1–1.5, FR-7.3–7.4]
- **AC-3 — Persistent unlock:** Given the player wins the first zone, when the application is closed and relaunched, then the next zone remains unlocked and selectable. A defeat does not unlock an additional zone. [Covers: M5, FR-1.4, FR-7.1–7.2]
- **AC-4 — Distinct zones:** When each playable zone is entered, then at least two zones exhibit different grid layouts, wall placements, and wave compositions that change usable routes or target priorities. [Covers: D3, FR-1.2–1.3]
- **AC-5 — Grid controls and facing:** Given combat is active, when a directional control is pressed, then the player advances only to an adjacent legal grid cell and visibly faces that direction; attempts to enter a wall, occupied cell, or out-of-bounds cell do not change grid position. [Covers: M1, FR-2.1–2.4]
- **AC-6 — One-shell rule:** Given the player has fired and that shell remains active, when Space is pressed repeatedly, then no second player shell appears; after the shell collides or leaves bounds, the next Space press fires normally in the facing direction. [Covers: M1, FR-2.5–2.6]
- **AC-7 — Terrain mechanics:** When tanks and shells interact with terrain, then brick blocks both until destroyed by a player shell, steel always blocks both and remains intact, and crossing mud visibly takes longer than crossing an equivalent normal cell. All three use visibly distinct authored assets. [Covers: M3, D1, FR-3.1–3.4]
- **AC-8 — Enemy waves and navigation:** Given combat begins, then enemies spawn over multiple scheduled waves from designated edge cells, route around walls toward their assigned core/player target, and fire when aligned with a clear path. No enemy passes through a wall, and later waves are observably harder. [Covers: M2, D5, FR-4.1–4.5]
- **AC-9 — Enemy variety:** Across playable content, the player encounters a visually distinct fast core-rushing scout, a multi-hit heavy, and a cargo-bearing salvage carrier, with their stated differences observable in play. [Covers: D2, FR-4.6]
- **AC-10 — Collision outcomes:** When a player shell hits an enemy or brick, it causes the corresponding damage/destruction; when any shell hits steel, steel survives; when an enemy shell hits the player, armor decreases; and destroyed entities no longer collide, attack, or count as active. [Covers: M3, FR-3.1–3.2, FR-5.1–5.3, FR-5.7]
- **AC-11 — Lives and core defeat:** Given player armor reaches zero with another life available, then one life is consumed and the player safely respawns with restored armor. Given no lives remain, then armor depletion causes defeat. Given any enemy shell hits the core, then a critical alarm and defeat occur on that first hit. [Covers: M4, FR-5.4–5.6]
- **AC-12 — Salvage:** Given a carrier is destroyed, then collectible salvage appears and does not activate until the player occupies its cell. Across play, at least two pickup types can be collected, use distinct art, show pickup feedback, update the HUD where applicable, and produce their specified observable advantage. [Covers: D4, FR-6.1–6.4]
- **AC-13 — Terminal states:** Given enemies remain active or queued, victory does not occur. When the final queued/active enemy is destroyed, victory occurs and combat stops. When the core is hit or lives are exhausted, defeat occurs and combat stops. Both outcomes expose a return-to-map action. [Covers: M4, FR-7.1–7.4]
- **AC-14 — Accuracy:** Given a finished attempt, the result panel displays shots fired, successful hits, and a hit percentage consistent with those counters, along with the correct victory/defeat state. [Covers: V4, FR-7.3]
- **AC-15 — HUD:** At every point during combat, armor, lives, total remaining enemies, zone name, one-hit core status, and active power-up effects are legible in stable regions without overlapping each other or critical play space. [Covers: V2, V4, FR-8.1, FR-8.4]
- **AC-16 — Action feedback:** Visual inspection confirms muzzle flash and shell trails, distinct enemy/brick/steel impacts, animated enemy explosions, progressive player hull damage, salvage pickup confirmation, brick debris, and an urgent core alarm. [Covers: V3, A4, FR-8.3, FR-9.4]
- **AC-17 — Visual readability:** In a representative combat frame, the player, all enemy types, core, brick, steel, mud, shells, salvage, and grid are identifiable without labels and without confusing tanks with terrain. [Covers: V1, A2, FR-8.2]
- **AC-18 — Presentation quality:** Visual inspection across title, tactical map, combat, and results confirms one coherent rust-iron/neon dieselpunk style, textured or illustrated battlefield and unit assets, themed framed UI, readable contrast, animated movement/effects, and eased transitions. Default Godot styling, debug text, raw geometry, clipping, and UI overlap are absent. [Covers: A1–A4, V4, FR-9.1–9.4]
