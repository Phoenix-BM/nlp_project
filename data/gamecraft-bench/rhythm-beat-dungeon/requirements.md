# Overview

Rhythm Beat Dungeon is a complete, polished Godot 4 micro-game in which the player crosses tile-based dungeon floors and performs movement, attacks, and defensive actions in time with a persistent musical beat. Combat combines readable grid positioning with rhythmic timing: accurate inputs succeed and receive stronger feedback, while inaccurate inputs are penalized. Enemies use visually telegraphed beat patterns, defeated enemies provide loot, equipment changes combat, later floors increase the challenge, and the connected run culminates in a boss encounter and either victory or death.

The game shall launch successfully as a Godot 4 project from `/workspace/game/` using `godot --headless --path /workspace/game --quit-after 5`, exit with code 0, and produce no fatal errors. The implementation shall be suitable for presentation as a shippable vertical slice rather than a prototype. [Source: instruction; BUILD]

## Game Purpose

The game shall create the fantasy of a warrior-dancer weaving through danger with musical precision. The player's goal is to descend through at least five dungeon floors, learn and counter enemy rhythms, collect gold and equipment, improve their combat capabilities between floors, defeat a rhythmically complex boss, and reach the victory state before their health is depleted. [Source: instruction; D4; V3]

# Functional Requirements

## 1. Game States and Complete Run

- **FR-1.1 — Title state:** The game shall open on a title screen rather than entering gameplay directly. It shall show the name “Rhythm Beat Dungeon,” an interactive Play button, and a dark illustrated or textured dungeon backdrop with animated torchlight or an equivalent atmospheric effect. The title treatment shall visibly pulse in time with the beat. Activating Play shall transition into the first floor. [Source: instruction §1; A1]
- **FR-1.2 — Gameplay state:** The player shall be able to move, attack, avoid or block attacks, defeat enemies, collect loot, and reach a floor exit while the rhythm continues. [Source: instruction §§2–5; V3]
- **FR-1.3 — Floor progression:** The game shall contain at least five distinct, sequentially playable floor levels. Completing a floor shall lead through a between-floor upgrade opportunity and then into the next floor or, at the end of a dungeon section, a boss encounter. No application restart shall be required. [Source: instruction §§6–7; D4; V3]
- **FR-1.4 — Terminal states:** Depleting the player's health shall enter a clearly identified death/defeat state. Defeating the final boss shall enter a clearly identified victory state. Each outcome shall be reachable in the same launched application as the title screen and preceding run. [Source: V3]
- **FR-1.5 — Transitions:** Title-to-gameplay, floor changes, shop-to-floor changes, boss entry, death, and victory shall use a brief animated fade, wipe, or equivalent multi-frame transition; they shall not be single-frame hard cuts. [Source: A4]

## 2. Rhythm and Input Resolution

- **FR-2.1 — Persistent rhythm:** A repeating rhythm track and a synchronized beat clock shall remain active throughout dungeon gameplay. A prominent animated beat indicator—such as a bouncing marker, metronome bar, or pulsing icon/border—shall make every beat visually identifiable. [Source: instruction §2; M1; V1]
- **FR-2.2 — Timing grades:** Every actionable player input shall be evaluated relative to the beat and classified into at least **Perfect**, **Good/early-late**, or **Miss/off-beat**. Timing windows shall be defined consistently for the current floor, and later floors may tighten them. [Source: instruction §2; V2; D4]
- **FR-2.3 — Immediate feedback:** The timing grade shall be visually apparent during the action itself: Perfect shall use a gold flash and a strong particle or pulse reward; Good shall use a visibly lesser, non-gold effect; Miss shall use a negative red or otherwise contrasting flash plus a stumble indication. Perfect and Miss shall never share the same presentation. [Source: instruction §2; V2]
- **FR-2.4 — Turn cadence:** Player and enemy actions shall resolve against discrete beats. On each beat the player may move one tile in a cardinal direction, attack, use the available defensive action, or take no action. Diagonal movement shall not occur. [Source: instruction §§2–3; M1; M2]
- **FR-2.5 — Difficulty tempo:** Later floors shall provide a perceptible challenge increase through one or more explicit parameters: higher beat tempo, tighter timing windows, denser enemy combinations, or more complex telegraph patterns. At least one such parameter shall increase between the early and late floors. [Source: D4]

## 3. Grid Movement and Defense

- **FR-3.1 — Tile movement:** The dungeon shall use a visible tile grid. A successful direction input shall move the player exactly one unblocked tile up, down, left, or right, with a smooth multi-frame movement animation. Walls, closed boundaries, and occupied impassable tiles shall prevent entry. [Source: instruction §3; M1; A4]
- **FR-3.2 — Accurate movement:** Perfect- or accepted on-beat movement shall complete the requested grid step and display the corresponding positive timing feedback. Perfect movement shall specifically flash gold. [Source: instruction §§2–3; M1]
- **FR-3.3 — Missed movement:** A direction input outside the accepted timing window shall not change the player's grid cell. It shall consume that action opportunity, play a smooth stumble animation, and show negative timing feedback in a colour distinct from gold. [Source: instruction §3; M1; V2; A4]
- **FR-3.4 — Avoidance:** Enemy attack zones shall be positionally readable. The player shall be able to avoid damage by leaving a telegraphed danger tile on the required beat or by using an implemented block/dodge action on the required beat. A mistimed response may leave the player vulnerable. [Source: instruction core vision and §7; M2]

## 4. Combat

- **FR-4.1 — Base attack:** An attack action shall target an enemy in the equipped weapon's attack pattern. The default attack shall be capable of hitting an adjacent enemy. [Source: instruction §§3, 5–6; M2]
- **FR-4.2 — Damage by timing:** A valid on-beat attack shall deal full base damage. A Perfect attack shall deal bonus damage beyond the normal on-beat amount. An off-beat attack shall deal less damage than the normal on-beat amount and shall not receive the Perfect bonus. Damage values shall be deterministic and configured so the ordering `Perfect > normal on-beat > off-beat` is observable. [Source: instruction core vision and §5; M2]
- **FR-4.3 — Hit feedback:** Full/Perfect attacks shall play a strong multi-frame slash, hit flash, and/or particle burst; off-beat attacks shall play a visibly weaker effect. Enemy health loss and defeat shall be perceptible. [Source: instruction §5; M2; V2; A4]
- **FR-4.4 — Player damage:** When an enemy's telegraphed attack resolves and the player remains in its affected cell without a successful defense, player health shall decrease and visible hit feedback shall play. Health shall never display below zero. [Source: M2; V1]

## 5. Regular Enemies

- **FR-5.1 — Enemy count and identity:** At least four regular enemy types shall be present across the run. Each shall have a unique authored sprite silhouette and its own multi-frame idle/movement, wind-up/telegraph, attack, and hit or defeat animation set; a colour swap or text label alone shall not constitute a distinct type. [Source: instruction §4; D1; A3]
- **FR-5.2 — Skeleton:** A skeleton shall attack on a repeating two-beat cadence and visibly wind up before its strike. [Source: instruction §4]
- **FR-5.3 — Slime:** A slime shall move on off-beats relative to the player's primary beat, making its displacement rhythmically distinct from the skeleton's attack cadence. [Source: instruction §4]
- **FR-5.4 — Wraith:** A wraith shall teleport on a repeating four-beat cadence, showing a visual wind-up before disappearing and reappearing at another legal tile. [Source: instruction §4]
- **FR-5.5 — Fourth type:** A fourth regular enemy shall have its own authored appearance and a rhythm behaviour materially different from the preceding three in attack frequency, movement pattern, or telegraph timing. [Source: D1]
- **FR-5.6 — Telegraph contract:** Before a damaging regular-enemy action resolves, the enemy shall show an animated wind-up and indicate the threatened tile(s) or direction with enough lead time for a player response on a subsequent beat. Enemy types shall differ in their cadence and/or telegraph duration so that the player must adapt rather than use one rhythm for all enemies. [Source: instruction §4; M2; D1]

## 6. Loot, Equipment, and Shop

- **FR-6.1 — Drops:** Every defeated enemy shall produce gold and/or an equipment pickup. Equipment drops may be occasional, but the run shall make equipment obtainable. Drops shall appear in the world, animate when collected, and update the player's inventory, equipment, or gold total. [Source: instruction §§5–6; M3; A4]
- **FR-6.2 — Gold:** Gold shall persist across floor transitions within the current run and serve as the purchase currency. The HUD gold count shall update immediately after pickups and purchases and shall not become negative. [Source: instruction §6; V1]
- **FR-6.3 — Upgrade opportunity:** Between floors, a themed shop or chest interface shall offer purchasable upgrades. Each offer shall identify its name, effect, and price. A purchase shall succeed only when the player has sufficient gold, deduct its price once, and immediately apply or grant the item; insufficient funds shall leave both gold and ownership unchanged and provide visible feedback. [Source: instruction §6; M3]
- **FR-6.4 — Minimum equipment set:** At least three equipment items with distinct gameplay effects shall exist and be obtainable, including:
  - a **Spear** whose attack reaches along a cardinal direction up to two tiles;
  - a **Dagger** that performs two strikes during one accepted attack beat;
  - **Armour** that reduces incoming damage or increases maximum health.
  A health potion shall also be purchasable and shall restore health without exceeding the player's maximum health. [Source: instruction §6; M3]
- **FR-6.5 — Visible equipment:** Equipping a weapon or armour shall visibly change the player's sprite, overlay, held item, and/or attack animation. The Spear and Dagger shall visibly express their different attack patterns, not merely change hidden numeric values. [Source: instruction §6; M3]

## 7. Floors and Environments

- **FR-7.1 — Themes:** The five or more levels shall collectively use at least three visually distinct dungeon themes, such as crypt, cavern, and fortress. Each theme shall have a genuinely different authored tile set, background/environment art, decorative details, and enemy composition; palette swaps alone are insufficient. [Source: D2]
- **FR-7.2 — Layout variety:** Floor layouts shall be hand-crafted or procedurally arranged and shall visibly vary in traversable paths, walls, enemy placement, loot placement, and exit placement. Consecutive levels shall not present an identical layout. [Source: D2]
- **FR-7.3 — Progress readability:** The current level shall be identified as a floor number in the HUD, and floor transition feedback shall make descent to the next level clear. [Source: V1; V3]

## 8. Boss Encounter

- **FR-8.1 — Boss identity:** At least one dungeon section shall end in a boss fight. The boss shall use a unique authored sprite larger than regular enemies, unique animation/effects, a dedicated labelled health bar, and an arena presentation that distinguishes the encounter from normal floors. [Source: instruction §7; D3]
- **FR-8.2 — Multi-beat pattern:** The boss shall execute a repeatable multi-beat attack sequence containing multiple differently timed attacks or simultaneous rhythmic layers. The sequence shall be more complex than any regular enemy's single cadence. [Source: instruction core vision and §7; D3]
- **FR-8.3 — Sequence telegraph:** Before the sequence resolves, the boss shall present a unique animated visual sequence that communicates the order and/or locations of upcoming attacks. Telegraphs and attack resolutions shall align to beats, allowing the player to memorize the sequence and dodge rhythmically. [Source: instruction §7; D3]
- **FR-8.4 — Resolution:** Reducing boss health to zero shall stop its attack sequence, play a distinct multi-frame defeat effect, and lead to victory. Player health reaching zero during the encounter shall lead to death. [Source: D3; V3; A4]

## 9. HUD and Presentation

- **FR-9.1 — Gameplay HUD:** At 1280×720, the HUD shall simultaneously display a prominent always-visible beat indicator with current timing feedback, player current/max health, current floor number, and gold count. These elements shall be readable, remain within the viewport, and not overlap one another or obscure critical play tiles. [Source: V1]
- **FR-9.2 — Styled UI:** The title, buttons, HUD, boss health bar, shop, and result screens shall use themed frames, icons, fonts, and/or textures rather than default Godot widgets, plain unstyled text, or solid rectangles as their final presentation. [Source: A1; A3]
- **FR-9.3 — Cohesive art:** Dungeon tiles, backgrounds, player, enemies, loot, effects, and UI shall use one coherent authored visual language, such as pixel art. The palette shall remain dark and atmospheric with controlled highlights for timing and combat feedback; unrelated photorealistic assets, placeholder primitives, and clashing neon styling shall not appear. [Source: instruction §1; A2; A3]
- **FR-9.4 — Recognisable animation:** The player shall be a recognisable animated warrior sprite. Beat pulses, player movement, attacks, stumbles, enemy telegraphs, enemy attacks, hit reactions, loot pickups, equipment effects, and scene transitions shall all use smooth multi-frame sprite animation or tweening rather than instantaneous state changes. [Source: A3; A4]

# Acceptance Criteria

1. **AC-1 — Build and launch:** Given the finished project at `/workspace/game/`, when `godot --headless --path /workspace/game --quit-after 5` is run, then it exits with code 0 without fatal errors. [Verifies: BUILD]
2. **AC-2 — Styled title:** On launch, a tester sees the game name pulsing with the rhythm, a non-default torchlit or equivalent dungeon illustration, and a working Play button; selecting Play enters floor 1 through an animated transition. [Verifies: FR-1.1, FR-1.5; A1]
3. **AC-3 — Beat-timed grid movement:** During gameplay, the beat indicator remains visible. A cardinal input inside the accepted beat window moves the player exactly one tile with animation and positive feedback; a Perfect input flashes gold. The same input outside the window leaves the player in place, consumes the opportunity, and shows a red/contrasting stumble animation. [Verifies: FR-2.1–2.4, FR-3.1–3.3; M1, V2]
4. **AC-4 — Timing-based attacks:** Against an enemy in range, test attacks in Perfect, normal on-beat, and off-beat windows produce observably descending damage. Perfect/full hits use a strong authored hit effect, while off-beat hits use a weaker distinct effect. [Verifies: FR-4.1–4.3; M2, V2]
5. **AC-5 — Rhythmic telegraphs:** Each regular enemy visibly winds up before damage resolves. A player who reads the threatened area can leave or defend on the required beat and avoid damage; remaining exposed causes health loss. [Verifies: FR-3.4, FR-4.4, FR-5.6; M2]
6. **AC-6 — Four enemy strategies:** A run exposes at least four authored, visually distinct regular enemy types, including a two-beat skeleton, an off-beat-moving slime, a four-beat-teleporting wraith, and a fourth type with a different rhythm rule. Their animations and behaviours allow identification without relying on labels or colour swaps. [Verifies: FR-5.1–5.5; D1]
7. **AC-7 — Loot and economy:** Defeating enemies produces collectible gold and/or equipment with animated pickup feedback. Gold persists into the between-floor upgrade interface, valid purchases deduct the displayed cost once, and insufficient-funds attempts do not alter ownership or gold. [Verifies: FR-6.1–6.3; M3]
8. **AC-8 — Distinct equipment:** The tester can obtain at least the Spear, Dagger, and Armour. The Spear reaches two cardinal tiles, the Dagger visibly strikes twice per accepted attack beat, and Armour changes survivability. Equipping each visibly modifies the player or its attack presentation. A potion restores health without exceeding maximum health. [Verifies: FR-6.4–6.5; M3]
9. **AC-9 — Environment breadth:** At least five floor levels can be entered in one run, collectively showing at least three themes with different authored tiles, backgrounds, decorations, layouts, and enemy compositions. Later levels demonstrate a perceptible increase in at least one declared difficulty parameter. [Verifies: FR-2.5, FR-7.1–7.3; D2, D4]
10. **AC-10 — Boss:** The player can reach a climactic boss with a unique large sprite, arena presentation, boss health bar, and a telegraphed multi-beat sequence more complex than regular-enemy patterns. Correct beat-timed movement or defense avoids its sequence; reducing its health to zero leads to victory. [Verifies: FR-8.1–8.4; D3]
11. **AC-11 — Complete connected loop:** Without restarting the application, a tester can follow Title → Dungeon → timed movement/combat → loot collection → between-floor purchase → descent through floors → boss → victory; losing all health instead leads to death. No transition in either path is broken. [Verifies: FR-1.1–1.5; V3]
12. **AC-12 — HUD:** At 1280×720 gameplay resolution, the beat/timing display, current/max health, floor number, and gold are all simultaneously readable, themed, non-overlapping, and within bounds; the beat indicator remains prominent throughout gameplay and the boss health bar appears during the boss encounter. [Verifies: FR-8.1, FR-9.1–9.2; V1]
13. **AC-13 — Visual coherence:** Inspection of the title, all three environment themes, player equipment variants, four regular enemy types, boss, loot, and UI shows one consistent authored art style with textured or illustrated assets and a dark atmospheric palette; none of these primary elements are final-form programmatic primitives, untextured geometry, or default widgets. [Verifies: FR-5.1, FR-7.1, FR-8.1, FR-9.2–9.4; A1–A3]
14. **AC-14 — Animation polish:** Beat pulses, grid steps, attacks, stumbles, enemy telegraphs, hit reactions, loot pickups, floor changes, and scene transitions remain visible across multiple rendered frames and do not snap or hard-cut directly to their end states. [Verifies: FR-1.5, FR-3.1–3.3, FR-4.3, FR-5.6, FR-6.1, FR-9.4; A4]
