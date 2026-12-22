# Overview

Bullet Cathedral is a complete, shippable Godot 4 bullet-hell roguelike presented as a polished vertical slice. A run sends the player downward through three procedurally arranged cathedral floors. Each floor contains a sequence of confined combat and reward rooms followed by a boss. The central play rhythm is moving and firing in a top-down arena, using a brief invincible dodge-roll to cross dense projectile patterns, and adapting to weapons and upgrades found during the run.

Runs are impermanent. Death ends the current run, discards its weapons, pickups, passive upgrades, and progress, and allows a new run to begin from floor 1. Completing all three floors ends the run in victory.

## Game Purpose

The game shall deliver tense, readable bullet-hell combat in which positioning and precisely timed dodge-rolls determine survival. Procedural room arrangement, branching room choices, varied enemy groups, and weapon pickups shall make successive runs meaningfully different and reward adaptation rather than route memorization. Its gothic cathedral art, animation, interface, feedback, and screen-to-screen flow shall make the result suitable for public presentation rather than feel like a mechanics prototype.

# Functional Requirements

## 1. Application and Run Flow

- **FR-1.1 — Startup:** A normal launch shall open a styled title screen rather than enter combat directly. The screen shall show the name **Bullet Cathedral**, a clearly identifiable **Start Run** control, and gothic cathedral or dungeon imagery.
- **FR-1.2 — Start:** Activating **Start Run** shall initialize all run statistics and transient player state, then place the player in the first room of floor 1.
- **FR-1.3 — Continuous flow:** Title, ordinary rooms, room-to-room transitions, reward opportunities, boss encounters, floor interstitials, the next floor, and run-end screens shall be reachable in one executable session without relaunching the game.
- **FR-1.4 — Floors:** A complete run shall contain exactly three floors. Each floor shall contain 5–7 rooms total and shall end with its boss room.
- **FR-1.5 — Escalation and identity:** Floors shall increase in combat difficulty and shall differ in room theme, enemy composition, and authored visual assets; floor identity shall not rely solely on recoloring, labels, or changes to numeric values.
- **FR-1.6 — Floor completion:** Defeating a floor boss shall show a brief, themed interstitial containing statistics for the run so far. On floors 1 and 2, the interstitial shall provide a clear way to descend to the next floor. Defeating the floor 3 boss shall proceed to victory instead.
- **FR-1.7 — Victory:** Completing floor 3 shall display a dedicated victory screen and the full run summary.
- **FR-1.8 — Death and restart:** When player health reaches zero, combat shall stop and a defeat summary shall appear. Starting again from defeat shall create a fresh run on floor 1 with no weapons, pickups, passive upgrades, room state, or floor progress carried over.

## 2. Room Structure and Progression

- **FR-2.1 — Procedural arrangement:** At the beginning of a run or floor, the game shall arrange rooms into a traversable roguelike structure that can vary between runs.
- **FR-2.2 — Branching choice:** The structure shall include at least one point at which more than one exit leads to different eligible next rooms, allowing the player to choose the next room rather than following only a fixed linear sequence.
- **FR-2.3 — Combat lock:** Entering an uncleared combat room shall confine the player to its arena, spawn its enemy composition, and keep onward exits closed while any required enemy remains alive.
- **FR-2.4 — Room clear:** Defeating every required enemy shall mark the room cleared, play a visible celebration effect, and open its onward exit or exits. Open exits shall be visually distinguishable from locked exits.
- **FR-2.5 — Transition:** Moving through an open exit shall transition the player to the selected connected room without resetting the run.
- **FR-2.6 — Rewards:** Between combat encounters, reward rooms or reward opportunities shall be able to present gun pedestals for weapon swaps, health pickups, and passive upgrades. A reward shall visibly communicate its category before collection.
- **FR-2.7 — Run variation:** Room ordering/layout, offered guns or rewards, and enemy compositions shall vary across runs sufficiently to change the route or tactical decisions.

## 3. Player Controls and Combat

- **FR-3.1 — View and movement:** Gameplay shall use a top-down view. The player shall move within arena boundaries using W, A, S, and D, including diagonal movement, and shall not pass through solid room boundaries.
- **FR-3.2 — Aim and fire:** The player shall aim toward the mouse cursor and fire the equipped gun with the primary mouse button. Player projectiles shall travel in the aimed direction subject to the equipped gun's behavior.
- **FR-3.3 — Dodge input:** Pressing Space while the dodge-roll is available shall initiate a directional dodge-roll, using current movement input and a defined fallback direction when no movement key is held.
- **FR-3.4 — Dodge behavior:** The dodge-roll shall move the player rapidly for a brief interval and grant invincibility frames during a defined portion of the roll. Enemy bullets overlapping the player during those frames shall not deal damage, allowing the player to pass through projectile curtains.
- **FR-3.5 — Dodge cooldown:** After a roll begins, another roll shall be unavailable for a short, finite cooldown. The game shall visibly communicate the roll animation and cooldown/availability state.
- **FR-3.6 — Dodge feedback:** A roll shall produce a readable authored animation plus a motion trail, ghost, or motion-blur effect that distinguishes it from ordinary movement.
- **FR-3.7 — Health:** The player shall have limited health, displayed continuously as HP or hearts. A hostile bullet or damaging enemy contact shall reduce health only when the player is not invincible.
- **FR-3.8 — Damage feedback:** Taking damage shall produce immediate visible feedback on the player and HUD, such as a flash, hit animation, or screen effect. Temporary post-hit protection may be used to prevent one overlap from being counted repeatedly, but it shall not replace the dodge-roll mechanic.
- **FR-3.9 — Enemy hits:** Successful hits on an enemy or boss shall cause a visible flash or equivalent impact response. Defeated targets shall play an explosion or death effect and cease movement, attacks, and collision.

## 4. Weapons and Pickups

- **FR-4.1 — Weapon roster:** The game shall implement at least five gun types. They shall differ in projectile behavior, firing cadence, visual design, and tactical use rather than only in damage values.
- **FR-4.2 — Required archetypes:** The roster shall include a wide multi-projectile shotgun spread, a narrow piercing railgun shot, bouncing orb projectiles, and a rapid-fire gun. At least one additional gun shall use a firing pattern or projectile behavior distinct from all four required archetypes.
- **FR-4.3 — Ammo behavior:** Each gun shall define and visibly communicate its relevant firing/ammunition behavior, such as cadence, magazine/reload behavior, charge behavior, or another limiting mechanic. Different guns shall not all share an indistinguishable firing model.
- **FR-4.4 — Pedestals:** A gun pedestal shall visibly present the offered weapon. Interacting with it shall replace the currently equipped gun with that weapon and update the player weapon visuals and HUD immediately.
- **FR-4.5 — Readability:** Gun pickups and their projectiles shall use distinct authored sprites or illustrated effects and readable silhouettes; color swaps or text labels alone shall not be the sole distinction.
- **FR-4.6 — Other pickups:** A health pickup shall restore health without exceeding the implemented maximum. A passive upgrade shall grant a clearly defined run-long modifier and shall be removed when the run ends.
- **FR-4.7 — Tracking:** Every distinct gun offered or collected, according to the chosen consistent definition, shall contribute to the run's **guns found** statistic.

## 5. Enemies and Bullet Patterns

- **FR-5.1 — Per-floor variety:** Each floor shall feature at least four distinct enemy types. Within that floor, those types shall have different movement behaviors and collectively provide radial, aimed, spiral, and random-burst bullet patterns.
- **FR-5.2 — Dense patterns:** Encounters shall include multi-projectile volleys or sustained curtains that create navigable gaps and require movement or rolling. Enemy offense shall not consist solely of isolated single shots.
- **FR-5.3 — Telegraphs:** Enemy attacks shall have visible windup or firing animation before hazardous patterns emerge. Projectiles shall remain visually distinct from the background, scenery, player shots, and pickups throughout their dangerous lifetime.
- **FR-5.4 — Composition:** Combat rooms shall use enemy combinations appropriate to their floor. Later floors shall escalate through enemy count, pattern density/complexity, movement pressure, durability, or a controlled combination of these factors while preserving dodgeable openings.
- **FR-5.5 — Visual distinction:** Enemy types shall use distinct authored sprite designs and silhouettes tied to the floor's theme, not merely programmatic shapes, recolors, or type-name labels.

## 6. Boss Encounters

- **FR-6.1 — Boss roster:** Each of the three floors shall end with its own visually distinct boss encounter.
- **FR-6.2 — Phases:** Each boss shall have at least three distinguishable attack phases. Phase changes shall be driven by defined encounter progress, such as health thresholds, and later phases shall escalate bullet-pattern complexity.
- **FR-6.3 — Phase content:** Each phase shall alter the boss's attack pattern, combination, timing, or movement in an observable way; three phases shall not be represented by the same attack with damage-only changes.
- **FR-6.4 — Phase feedback:** A boss phase transition shall include a visible animation or effect and shall clearly signal the change before the new phase's hazards become active.
- **FR-6.5 — Completion:** Boss defeat shall clear remaining encounter hazards safely, play a prominent defeat/celebration effect, and trigger the applicable floor interstitial or victory flow.

## 7. HUD, Statistics, and Screens

- **FR-7.1 — Combat HUD:** During gameplay, the HUD shall simultaneously show current health, current gun, current floor number, and a room map or progress indicator.
- **FR-7.2 — Layout:** HUD elements shall occupy stable, readable, non-overlapping regions and shall not obscure the central combat area or each other at the supported window size.
- **FR-7.3 — Room progress:** The map/progress display shall distinguish visited/cleared rooms, the current room, available route progression, and boss progress sufficiently for the player to understand where they are in the floor.
- **FR-7.4 — Statistics:** The run shall track at minimum rooms cleared, enemies defeated, guns found, and highest/current floor reached. Statistics shall reset only when a new run is initialized.
- **FR-7.5 — Run summary:** Both defeat and successful completion shall show all four tracked statistics: **rooms cleared**, **enemies defeated**, **guns found**, and **floor reached**. The outcome shall be unmistakably labeled as defeat or victory, and a control shall allow the player to begin a new run or return to the title screen.

## 8. Visual and Presentation Requirements

- **FR-8.1 — Cohesive direction:** Title screen, floors, rooms, player, enemies, bosses, hostile and player projectiles, guns, HUD, transitions, interstitials, and run-end screens shall share a coherent gothic-cathedral/dungeon palette and visual language.
- **FR-8.2 — Authored assets:** Primary gameplay elements—including player character, enemies, bosses, bullets, guns, pickups, and room tiles—shall use real authored sprite, pixel-art, or illustrated assets with readable silhouettes. Untextured geometry, solid-color primitives, and raw Godot controls shall not serve as the finished presentation of these elements.
- **FR-8.3 — Themed UI:** Buttons, panels, statistics, health display, weapon display, and progress/map elements shall use themed widgets such as gothic frames, iconography, and a readable custom or deliberately styled font. Focus, hover, pressed, enabled, and disabled states shall be visually distinguishable where applicable.
- **FR-8.4 — Animation:** The finished game shall visibly animate player locomotion and dodge-rolls, projectile motion, enemy attack windups, boss phase transitions, impacts, deaths/explosions, and room-clear celebrations.
- **FR-8.5 — Contrast:** Hostile projectiles and telegraphs shall remain easy to identify against every floor background, including during dense patterns and effects. Player shots shall be distinguishable from hostile shots.
- **FR-8.6 — Transition polish:** Room changes, boss introductions, floor interstitials, victory, and defeat shall use deliberate visual transitions and shall not expose blank frames, default UI, unfinished placeholders, or abruptly broken layouts.

## 9. Technical and Boundary Requirements

- **FR-9.1 — Engine and location:** The deliverable shall be a Godot 4 project located at `/workspace/game/` in the evaluation environment.
- **FR-9.2 — Launch stability:** The project shall load its configured main scene and remain free of fatal errors when run headlessly with `godot --headless --path /workspace/game --quit-after 5`.
- **FR-9.3 — Arena cleanup:** Projectiles shall be removed when their lifetime ends, when they leave valid gameplay bounds, or when the encounter transition invalidates them. Room transitions shall not carry unintended enemies, attacks, or projectiles into the next room.
- **FR-9.4 — State safety:** Damage, death, room-clear, boss-defeat, and exit transitions shall each be processed once per triggering event. Simultaneous final-enemy defeat and player damage shall resolve deterministically without opening duplicate transitions or summaries.
- **FR-9.5 — Input continuity:** Required inputs shall remain functional throughout active combat and shall be suppressed when modal title, interstitial, victory, or defeat screens require UI interaction.

# Acceptance Criteria

The implementation is accepted when all of the following observable checks pass. Bracketed identifiers provide traceability to the functional requirements above and to the corresponding evaluation rubric item where one exists.

- **AC-01 — Build:** Running `godot --headless --path /workspace/game --quit-after 5` exits successfully with code 0 and no fatal error. [FR-9.1–FR-9.2; BUILD]
- **AC-02 — Title:** A normal launch presents a fully styled gothic screen with **Bullet Cathedral** and an operable **Start Run** control; it is neither direct-to-gameplay nor plain text on a blank/default UI. [FR-1.1, FR-8.1–FR-8.3; V1, A1, A4]
- **AC-03 — Basic combat:** After starting, the player appears in a confined top-down room, moves with WASD, aims with the mouse, and fires toward the cursor with primary click. Enemies produce dense, visibly patterned projectile spreads that can be dodged. [FR-3.1–FR-3.2, FR-5.2–FR-5.3; M1]
- **AC-04 — Dodge-roll:** Space triggers a visibly animated directional roll. During its invincibility interval, the player can overlap hostile bullets without losing health; a second roll is blocked until the visible short cooldown ends. [FR-3.3–FR-3.6; M2, V4, A3]
- **AC-05 — Health and death:** The HUD exposes finite player health; a non-invincible bullet hit reduces it and produces visible feedback; reaching zero produces defeat and a run summary instead of continuing play. [FR-3.7–FR-3.8, FR-7.1, FR-7.5; M5]
- **AC-06 — Room loop:** A combat room begins with locked exits. Killing all required enemies produces a celebration, unlocks exits, and lets the player enter a connected room. At a branch, the player can choose between at least two next rooms. [FR-2.2–FR-2.5; M3, V4]
- **AC-07 — Permadeath and variation:** After death, beginning another run starts on floor 1 without prior run equipment/upgrades/progress, and repeated runs can produce a different room route, reward offer, or enemy composition. [FR-1.8, FR-2.1, FR-2.7; M3]
- **AC-08 — Weapons:** Across accessible play, at least five swappable weapons can be found, including shotgun spread, piercing railgun, bouncing orbs, and rapid fire. Their cadence, projectile behavior, tactical use, and authored visuals are observably distinct. [FR-4.1–FR-4.5; M4, D2]
- **AC-09 — Rewards:** Between encounters, the player can encounter identifiable gun, health, and passive-upgrade rewards. Gun interaction swaps the equipped weapon and HUD; health never exceeds its maximum; passive effects last for the run and disappear on restart. [FR-2.6, FR-4.4, FR-4.6; M4]
- **AC-10 — Floor depth:** A full successful run traverses three increasingly difficult floors, each containing 5–7 rooms and its end boss. The floors have mechanically different enemy compositions and visibly different authored themes/assets. [FR-1.4–FR-1.6; D1]
- **AC-11 — Enemy depth:** On each floor, at least four visually distinct enemy types demonstrate different movement and attack behavior; the floor's set includes radial, aimed, spiral, and random-burst patterns. [FR-5.1, FR-5.4–FR-5.5; D3]
- **AC-12 — Bosses:** Each floor's distinct boss visibly progresses through at least three different attack phases, with signaled phase transitions and increasingly complex bullet patterns. Defeat leads to the correct interstitial or victory state. [FR-6.1–FR-6.5; D4]
- **AC-13 — Complete flow:** Without restarting the executable, a player can move from title to combat, between rooms, into a boss fight, through a floor-stat interstitial, and onward; floor 3 completion reaches victory. Transitions contain no broken or default-looking intermediate state. [FR-1.3, FR-1.6–FR-1.7, FR-8.6; V2]
- **AC-14 — HUD:** During combat, health, current gun, floor number, and room map/progress are all readable at once in stable non-overlapping themed regions. Current and cleared-room progress can be understood without leaving gameplay. [FR-7.1–FR-7.3; V3, A4]
- **AC-15 — Summary:** Defeat and victory each show rooms cleared, enemies defeated, guns found, and floor reached, clearly identify the outcome, and offer a route to a new run or title. [FR-7.4–FR-7.5; D5]
- **AC-16 — Action feedback:** Rolling creates a ghost/trail or blur, enemies flash when hit, attack windups animate, bullets remain legible, deaths/explosions animate, boss phase changes are signaled, and clearing a room causes a celebration effect. [FR-3.6, FR-3.9, FR-5.3, FR-6.4, FR-8.4–FR-8.5; V4, A3]
- **AC-17 — Finished art:** Inspection of every major state shows a consistent gothic-dungeon presentation using authored sprite/pixel/illustrated art for the player, enemies, bosses, bullets, guns, pickups, and room tiles. Programmatic shapes, unstyled default controls, and mismatched placeholders do not dominate any state. [FR-8.1–FR-8.3; M1–M5, D1–D5, V1–V4, A1–A4]
- **AC-18 — Boundary behavior:** Players and enemies respect arena bounds; stale bullets/enemies do not leak between rooms; invincibility prevents damage only during its defined intervals; pickups respect caps; and clear/death/transition events do not trigger more than once. [FR-3.1, FR-3.4, FR-4.6, FR-9.3–FR-9.5]
