# Overview

Spelunk Depths is a complete, playable vertical slice of a side-view procedural platformer roguelike for Godot 4. A run begins at the surface and sends an explorer downward through randomized cave floors. The player navigates hazards, fights creatures, collects treasure, manages scarce ropes and bombs, manipulates physics objects, visits shops, and searches for the exit at the bottom of each floor. Remaining on one floor too long summons an invincible ghost. Death permanently ends the current run, while earned shortcut unlocks provide long-term progression by allowing later runs to begin deeper underground.

The game must present a coherent spelunking-adventure aesthetic at a 1280x720 viewport. The title screen, terrain, characters, objects, traps, shops, HUD, and results interface must use authored illustrated or pixel-art assets and themed UI rather than relying on unstyled Godot controls, flat geometric placeholders, or text labels as substitutes for art.

## Game Purpose

The game must create short, replayable descents in which procedural layouts and interacting systems produce different tactical situations each run. The intended decisions are whether to spend limited equipment, risk traps for treasure, use nearby objects as weapons or trigger tools, purchase or steal shop goods, and continue exploring before the ghost forces an immediate escape. The player succeeds moment to moment by reaching the bottom exit of each floor; the run continues through progressively deeper floors until the explorer dies.

# Functional Requirements

## 1. Application States and Run Flow

- **FR-1.1 Title:** On launch, the game must display a styled title screen containing the name “Spelunk Depths,” an illustrated cave entrance, visible depth markers, and a control that starts a run.
- **FR-1.2 New run:** Starting a normal run must place the explorer on floor 1 with 4 ropes, 4 bombs, zero run gold, zero enemies defeated, and the default starting health and equipment defined by the game. The HUD must immediately reflect these values.
- **FR-1.3 Continuous flow:** The playable flow must support title screen → floor gameplay → floor exit/next floor → shop encounters where generated → death/results → retry or title, without requiring the application to restart.
- **FR-1.4 Floor completion:** Each floor must place its exit in the lower portion of the generated level. Entering the exit must preserve the explorer’s current health, gold, inventory, equipment, shopkeeper hostility state, and run statistics, increment the floor, generate a new floor, reset the per-floor ghost timer, and place the explorer at the new floor entrance.
- **FR-1.5 Permadeath:** Reaching zero health or another lethal condition must immediately end the run. No checkpoint, floor restart, or recovery of that run’s health, gold, tools, weapons, or accessories is permitted.
- **FR-1.6 Results:** Run termination must display a themed game-over screen showing at least the deepest floor reached, total gold collected during the run, enemies defeated, and a specific cause of death.
- **FR-1.7 Retry:** The game-over screen must provide a retry action that starts a fresh run and resets all run-scoped state to its starting values. Permanently unlocked shortcuts must remain available.

## 2. Explorer Controls and Combat

- **FR-2.1 Movement:** The explorer must support left/right running, jumping, falling under gravity, and collision with solid terrain and platforms. Controls must remain responsive throughout ordinary floor gameplay.
- **FR-2.2 Whip:** The player must be able to perform a short-range whip attack. A successful hit must damage or defeat vulnerable enemies and provide visible and audible hit feedback.
- **FR-2.3 Damage:** Enemy attacks, active traps, explosions, crushing, spikes, and other lethal hazards must damage or kill the explorer according to their defined effects. Temporary hit feedback must make damage apparent and prevent a single continuous overlap from draining health without the game’s intended recovery interval.
- **FR-2.4 Persistent health:** Damage taken must remain lost when moving between floors in the same run. Health may increase only through an explicit healing effect or purchased health item, up to the defined maximum.
- **FR-2.5 Animation:** The explorer must have visibly distinct idle, run, jump/fall, whip, carry/throw, hurt, and death feedback, with at minimum authored run, jump, and whip animations.

## 3. Consumable Tools and Destructible Terrain

- **FR-3.1 Rope inventory:** Ropes are consumable. Using a rope when at least one remains must decrement the rope counter by one and deploy a visible climbable line upward from the deployment point. Attempting use at zero must not create a rope and must provide clear unavailable feedback.
- **FR-3.2 Rope traversal:** A deployed rope must stop at an obstruction or its defined maximum length and allow the explorer to grab, climb up or down, and dismount it to reach otherwise inaccessible vertical areas.
- **FR-3.3 Bomb inventory:** Bombs are consumable. Placing a bomb when at least one remains must decrement the bomb counter by one and create a physical, visibly armed bomb with a short fuse. Attempting use at zero must not create a bomb and must provide clear unavailable feedback.
- **FR-3.4 Explosion:** At fuse expiry, a bomb must produce a visible blast and particles, damage nearby player characters, enemies, shopkeepers, and physics objects as applicable, and destroy nearby destructible terrain while leaving explicitly indestructible boundaries intact.
- **FR-3.5 Chain reactions:** An explosion must ignite or immediately detonate other bombs and explosive entities inside its blast area. Terrain and objects released by destroyed supports must fall or move under physics.
- **FR-3.6 Scarcity:** Floors may offer limited opportunities to find or buy replacement ropes and bombs, but neither tool may be unlimited. Their finite HUD counts and their ability to bypass terrain must make their use a resource decision.

## 4. Physics Objects and System Interaction

- **FR-4.1 Object set:** Floors must contain authored, visually distinct pots, crates, and skulls implemented as physical world objects rather than decorative scenery.
- **FR-4.2 Carrying:** When within interaction range and not already carrying an object, the explorer must be able to pick up a pot, crate, or skull. A carried object must move with the explorer and prevent simultaneous carrying of another object.
- **FR-4.3 Throwing:** The player must be able to throw or drop the carried object. A thrown object must follow a physics trajectory, collide with terrain, traps, enemies, the explorer where applicable, and other physics objects, and transfer an observable impact.
- **FR-4.4 Object effects:** A sufficiently forceful thrown object must damage or defeat vulnerable enemies, may activate traps that respond to physical targets, and must react according to type. At minimum, pots and crates must break on a sufficiently strong impact; crates must visibly release their contents when configured to contain an item or treasure.
- **FR-4.5 World physics:** Loose rocks and unsupported movable objects must tumble or fall when supporting terrain is destroyed. Explosions, moving crush blocks, and thrown objects must be able to affect other eligible physical entities.

## 5. Procedural Floors and Themes

- **FR-5.1 Generation:** Every floor must be generated at run time from randomized components. Across separate runs, the arrangement of platforms or chambers, traversable routes, traps, enemies, objects, treasure, and the bottom exit must vary; a fixed level with only cosmetic or minor placement variation is not sufficient.
- **FR-5.2 Solvability:** Generated floors must always provide at least one route from the entrance to the exit using the explorer’s current movement and the run’s guaranteed starting capabilities. The entrance and exit must not spawn inside solid terrain, traps, enemies, or inaccessible sealed areas.
- **FR-5.3 Valid placement:** Generation must prevent required traversal gaps from exceeding supported jump/climb limits unless the needed tool is guaranteed available, and must avoid overlapping placements that make entities unusable or cause unavoidable immediate damage at spawn.
- **FR-5.4 Theme schedule:** The environment theme must change every 5 floors. The game must contain at least three complete themes selected from the intended caves, jungle, ice, and temple progression; supporting all four is the target content set.
- **FR-5.5 Theme identity:** Each implemented theme must use a distinct authored tileset/background style, palette, environmental dressing, enemy selection, and trap configuration. A theme change must alter gameplay content as well as appearance.
- **FR-5.6 Readability:** At 1280x720, the explorer, solid and destructible terrain, enemies, traps, physics objects, exits, shop goods, and collectibles must remain distinguishable by silhouette and authored artwork. Foreground and background must have sufficient visual separation for hazards and routes to be read during movement.

## 6. Traps

- **FR-6.1 Trap variety:** The game must implement at least four visually distinct trap types: arrow traps, spike pits, crush blocks, and dart blowers. Each must have a different trigger condition or avoidance strategy.
- **FR-6.2 Arrow traps:** An arrow trap must detect an eligible entity crossing its line or trigger region, show a readable wind-up, and fire a physical projectile along its facing direction. The projectile must damage eligible characters and may be triggered or intercepted by a thrown physics object.
- **FR-6.3 Spike pits:** Exposed spikes must damage an entity that falls or moves onto them. Their fixed location and visible points must allow avoidance by jumping, climbing, bridging, or taking an alternate route; dropped or thrown objects must collide with them.
- **FR-6.4 Crush blocks:** A crush block must visibly react when an eligible target enters its trigger zone, then move along its configured path with enough force to crush or damage entities caught between it and terrain. Its wind-up and recovery must create a timing-based avoidance opportunity, and movable objects may trigger or obstruct it as defined by collision rules.
- **FR-6.5 Dart blowers:** A dart blower must use a trigger or firing cadence distinct from the arrow trap, display a visible pre-fire cue, and launch damaging darts that interact with characters and physical objects.
- **FR-6.6 Shared interaction:** Trap projectiles and moving trap bodies must be able to hit enemies, the explorer, shopkeepers, and eligible physics objects without treating only the player as a valid collision target.

## 7. Enemies

- **FR-7.1 Enemy variety:** The game must contain at least five visually distinct enemy types with materially different behaviors: a ground patroller, a jumper, a flyer, a ranged spitter, and an exploder.
- **FR-7.2 Behaviors:** Patrollers must traverse platforms and turn at walls or unsafe edges; jumpers must use periodic leaps; flyers must pursue or patrol without platform dependence; spitters must attack from range with avoidable projectiles; exploders must approach or react to the explorer and detonate with an observable warning.
- **FR-7.3 AI:** Enemies must use simple deterministic state changes appropriate to their type, including detection, movement/attack, taking damage, and death. They must not remain inert when the explorer is in their effective area.
- **FR-7.4 Interactions:** Enemies must receive damage from applicable whip attacks, thrown objects, trap projectiles, crushing, spikes, and explosions. Enemy bodies and attacks must interact with terrain and physics objects according to their type.
- **FR-7.5 Feedback:** Every enemy must use authored movement animation and visible feedback for attacking, taking damage, and dying. Defeating an enemy must increment the run’s enemies-defeated statistic exactly once.

## 8. Treasure, Gold, and Shops

- **FR-8.1 Treasure:** Gems and chests must appear as collectible or interactable treasure. Collecting gems and taking chest treasure must add a visible amount to both current spendable gold and total gold collected for the run, with audiovisual pickup feedback.
- **FR-8.2 Shop occurrence:** Shops must appear on a predictable “every few floors” cadence chosen by the implementation and communicated through the level layout. A shop area must contain a shopkeeper and multiple clearly displayed goods with prices.
- **FR-8.3 Inventory categories:** Across shops, purchasable goods must include health, tools such as ropes or bombs, weapons, and accessories. Each good must show its price and have an observable effect when acquired.
- **FR-8.4 Purchase:** Acquiring a good through its purchase interaction must succeed only if the explorer has enough gold, subtract the displayed price exactly once, apply or add the item, and remove or mark that individual good as sold. Insufficient funds must leave both gold and item unchanged and provide clear feedback.
- **FR-8.5 Stealing:** Removing a shop good without completing payment, attacking the shopkeeper, or deliberately damaging the shop must count as theft/aggression. The event must make the shopkeeper hostile and set a run-persistent hostility state.
- **FR-8.6 Shopkeeper hostility:** Once hostility is triggered, the current and subsequent shopkeepers must remain aggressive for the rest of that run, pursue or attack the explorer, and no longer behave as normal passive vendors. Retrying after death must clear this run-scoped hostility.
- **FR-8.7 Shop readability:** Shopkeeper, goods, prices, affordability, sold state, and interaction prompts must use styled, themed presentation and remain legible at 1280x720.

## 9. Ghost Time Pressure

- **FR-9.1 Timer:** A separate elapsed-time counter must begin at floor entry and reset only after transitioning to another floor or ending the run.
- **FR-9.2 Warning:** Before the 3-minute limit, the HUD must give a visible escalating ghost warning so the player can identify that the limit is approaching.
- **FR-9.3 Spawn:** At approximately 180 seconds on the same floor, a visible ghost must enter with a menacing animation and begin pursuing the explorer. The timer alone is not a substitute for the pursuer.
- **FR-9.4 Pursuit:** The ghost must continuously home toward the explorer, ignore or pass through ordinary terrain as needed to prevent safe hiding, and remain active until the explorer exits or dies.
- **FR-9.5 Invincibility:** Whips, bombs, thrown objects, enemies, and traps must not kill, stun-lock, or permanently divert the ghost. Contact with the ghost must impose a severe or lethal consequence that clearly forces forward progress.

## 10. HUD, Feedback, and Presentation

- **FR-10.1 HUD contents:** During gameplay, the HUD must continuously display current health, spendable gold, rope count, bomb count, and current floor. It must also show the ghost warning described in FR-9.2.
- **FR-10.2 Accuracy:** HUD values must update during the same gameplay event that changes their underlying state and must never show negative tools, gold, or health.
- **FR-10.3 Themed UI:** HUD chrome, counters, prompts, shop interface, transitions, pause presentation if provided, and game-over screen must use a consistent authored cave-adventure treatment rather than raw default Godot widgets.
- **FR-10.4 Art direction:** Title, floors, characters, traps, objects, shops, and UI must share a coherent spelunking aesthetic led by an earthy palette. Theme-specific colors may vary while maintaining consistent rendering scale, outline/detail treatment, and visual language.
- **FR-10.5 Effects:** Trap activation must have visible wind-up, bombs must show fuse and explosion particles, the ghost must have an entrance effect, pickups and purchases must visibly acknowledge success, and damage, kills, destruction, and floor transitions must not occur silently or without visual feedback.
- **FR-10.6 Transitions:** Starting a descent, entering a new floor, entering a shop area, summoning the ghost, dying, and retrying must use smooth, non-blocking visual/audio transitions that preserve the correct state and do not expose an unfinished or empty scene.

## 11. Shortcut Progression

- **FR-11.1 Unlock conditions:** The game must define and display specific milestone conditions for at least one shortcut, such as reaching a designated floor or completing a stated delivery/challenge. A condition must be based on observable player progress and must not unlock arbitrarily.
- **FR-11.2 Persistence:** Once its condition is met, a shortcut must remain unlocked after death and application relaunch through persistent save data.
- **FR-11.3 Selection:** The title/start flow must identify unlocked shortcut destinations and allow the player to choose floor 1 or an unlocked later starting floor. Locked destinations must be visibly locked and not selectable.
- **FR-11.4 Shortcut run:** Choosing a shortcut must start on its advertised floor with an explicitly defined balanced starting loadout. It must not restore resources, gold, or equipment from a dead run.

## 12. Reliability and Boundary Conditions

- **FR-12.1 Godot project:** The deliverable must be a Godot 4 project located at `/workspace/game/` and must start successfully both in the editor/runtime and with `godot --headless --path /workspace/game --quit-after 5`, exiting without fatal errors.
- **FR-12.2 Input safety:** Context-sensitive actions must affect at most one eligible target per activation unless an attack is explicitly area based. Invalid actions—such as buying without funds, using a depleted tool, or picking up while already carrying—must not corrupt state.
- **FR-12.3 Entity cleanup:** Destroyed terrain, spent projectiles, broken objects, defeated enemies, sold goods, expired effects, and prior-floor entities must be cleaned up or disabled so they cannot award duplicate statistics, damage invisible targets, or degrade play across floor transitions.
- **FR-12.4 Pause/focus:** If pause functionality is provided, gameplay timers, physics, AI, bomb fuses, and ghost pursuit must pause together and resume without state jumps.

# Acceptance Criteria

- **AC-1 (BUILD):** Running `godot --headless --path /workspace/game --quit-after 5` exits with code 0 and reports no fatal project, scene, script, or resource errors. Traces to FR-12.1.
- **AC-2 (M1):** Starting multiple runs produces visibly different playable floor layouts, with randomized platforms/routes, traps, enemies, objects, treasure, and a reachable exit in the lower area. The floors use authored tile/sprite art rather than geometric placeholders. Traces to FR-5.1–FR-5.3 and FR-5.6.
- **AC-3 (M2):** A new normal run displays 4 ropes and 4 bombs. Deploying each decrements its counter; ropes form usable upward climb paths, and bombs destroy eligible terrain and support chain reactions. Neither action works when its count is zero. Traces to FR-1.2 and FR-3.1–FR-3.6.
- **AC-4 (M3):** The explorer can pick up and throw a pot, crate, and skull. Thrown objects follow physics, can strike enemies and trigger/intercept traps, and a thrown crate or pot breaks on sufficient impact. Traces to FR-4.1–FR-4.5.
- **AC-5 (M4):** Remaining on one floor for approximately 180 seconds first produces a visible warning and then a menacing animated ghost that relentlessly follows through the level, cannot be defeated by available attacks or hazards, and remains until exit or death. Traces to FR-9.1–FR-9.5.
- **AC-6 (M5):** Health lost on one floor remains lost on the next. Death ends the run, shows the required statistics, and retry starts a clean run at floor 1 unless an unlocked shortcut is deliberately selected. Traces to FR-1.4–FR-1.7 and FR-2.4.
- **AC-7 (D1):** Arrow traps, spike pits, crush blocks, and dart blowers all occur in playable floors, have distinct authored appearances, triggers, cues, and avoidance patterns, and interact with physics objects and non-player entities. Traces to FR-6.1–FR-6.6.
- **AC-8 (D2):** Shops recur after a defined number of floors and offer priced health, tools, weapons, and accessories through a styled interface. Valid purchases spend gold and grant the item. Taking goods without payment or attacking the shopkeeper makes shopkeepers actively hostile for all remaining floors of that run. Traces to FR-8.2–FR-8.7.
- **AC-9 (D3):** At least three environment themes are playable, change on each 5-floor boundary, and have genuinely different authored tiles/backgrounds, enemy selections, and trap configurations. Traces to FR-5.4–FR-5.5.
- **AC-10 (D4):** The game includes visually distinct patroller, jumper, flyer, spitter, and exploder enemies. In play, each demonstrates its specified behavior, can interact with traps and physical objects, and provides animated movement/combat feedback. Traces to FR-7.1–FR-7.5.
- **AC-11 (D5):** The game-over screen accurately reports deepest floor, total collected gold, enemies defeated, and cause of death. Meeting a displayed shortcut condition permanently unlocks a selectable later-floor start, including after death and relaunch. Traces to FR-1.6 and FR-11.1–FR-11.4.
- **AC-12 (V1):** Launch presents a styled title screen—not immediate gameplay—with the Spelunk Depths name, cave-entrance illustration, depth markers, and start control. Traces to FR-1.1.
- **AC-13 (V2):** A player can complete the full title → descent → floors → shop → death → game-over → retry loop without restarting the application; floor and ghost transitions are smooth and maintain correct state. Traces to FR-1.3–FR-1.7 and FR-10.6.
- **AC-14 (V3):** At 1280x720, gameplay always presents readable health, gold, ropes, bombs, and floor values, and shows an unmistakable warning before ghost arrival. Values update immediately and accurately. Traces to FR-9.2 and FR-10.1–FR-10.2.
- **AC-15 (V4):** At 1280x720, the explorer, each enemy/trap/object category, terrain, exits, and collectibles remain distinguishable during movement and combat through authored silhouettes, sprites, and foreground/background separation. Traces to FR-5.6.
- **AC-16 (A1–A3):** Title, every theme, characters, shops, HUD, shop interface, and results screen use consistent authored pixel or illustrated art and themed UI chrome; default controls, solid ColorRects, untextured geometry, and plain labels do not dominate the visible result. Traces to FR-8.7 and FR-10.3–FR-10.4.
- **AC-17 (A4):** The explorer visibly animates running, jumping, and whipping; enemies animate movement and attacks; all traps telegraph activation; bombs show fuse and particle-rich explosions; and the ghost uses a menacing entrance animation. Traces to FR-2.5, FR-6.2–FR-6.5, FR-7.5, and FR-10.5.
