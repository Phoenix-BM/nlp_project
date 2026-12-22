# Overview

Siege Engineer is a polished, physics-based medieval siege strategy micro-game built in Godot 4. The player enters a campaign of increasingly complex castles, selects a siege weapon, aims by controlling angle and power, and uses a limited ammunition allowance to destroy enough of each castle to pass its destruction threshold. Projectiles must travel through the scene under physics, structures must visibly take damage and lose support, and results must be determined from the player's actual performance.

The playable flow is: title screen → campaign level select → siege gameplay → victory or defeat result → retry, level select, or next unlocked level. This loop must operate continuously without requiring the game to be relaunched.

## Game Purpose

The game challenges the player to solve demolition puzzles through weapon choice, shot placement, projectile trajectory, and exploitation of structural weaknesses. Its tension comes from limited shots and progressively harder castle geometry, materials, environmental conditions, and defenders. Its presentation must evoke medieval engineering through illustrated wood-and-iron machines, textured fortifications, detailed terrain, masonry damage, dust, debris, and physical collapse.

# Functional Requirements

## 1. Application and Game States

- The project shall launch successfully in Godot 4 and present a functional title screen rather than entering a disconnected test scene.
- The title screen shall provide an obvious action that opens the campaign level-select screen.
- Level select shall display at least five distinct campaign levels as castle-themed entries or thumbnails. It shall visibly distinguish locked, unlocked, completed, and currently selected levels.
- At initial play, the first level shall be unlocked. Completing an unlocked level shall unlock the next level immediately and preserve that unlock when returning to level select and across subsequent launches.
- Selecting an unlocked level shall start its playable siege scene. Selecting a locked level shall not start it and shall provide visible locked feedback.
- Gameplay shall end in victory when the level's required destruction threshold is met. It shall end in defeat when no shots remain and the threshold has not been met, after all damage and collapse caused by the final shot has resolved.
- A styled result screen shall show victory or defeat, final destruction percentage, shots used, and stars earned. It shall provide Retry and Level Select actions; a victorious non-final level shall also provide a Next Level action.
- Retry shall reset the selected level's castle, projectiles, shot count, destruction value, repairs, wind, and transient effects to their starting state. Next Level shall load the newly unlocked next level. No transition may depend on relaunching the application.

## 2. Level Layout and Camera

- Every gameplay level shall clearly place the active siege weapon on the left, the target castle on the right, and traversable projectile space and terrain between them.
- The camera and playfield framing shall keep the weapon, aiming direction, intervening terrain, and meaningful castle target area readable during aiming and firing. Camera motion, if used to follow a projectile, shall return control and readable framing after the shot resolves.
- Terrain shall have collision. Later-level terrain obstacles shall physically intercept projectiles rather than act only as decoration.
- Each castle shall be composed of multiple destructible blocks arranged into walls, towers, supports, and elevated sections. Level layouts shall be authored as distinct structures rather than repetitions of one template.

## 3. Aiming and Firing

- Before each shot, the player shall select one of the weapon types available in that level and adjust both firing angle and firing power.
- Angle and power shall be controllable through a drag interaction or clearly styled slider controls. The current values shall be visually represented while aiming.
- While the player aims, a visible trajectory preview shall render a sequence or line of predicted projectile positions from the active weapon. It shall update immediately when angle, power, selected weapon, or current wind changes.
- The trajectory preview shall use the same launch velocity, gravity, and wind influence as the actual projectile closely enough to support shot planning. It shall stop at or visually account for the first predicted collision with terrain or castle geometry.
- Firing shall be allowed only while the game is in an aiming-ready state and at least one shot remains. One firing action shall consume exactly one shot and launch exactly one projectile.
- Further firing and aim changes shall be disabled while the current shot and its resulting impacts/collapse are resolving. Control shall return only after the projectile is spent and the structure has reached a reasonable settled state, unless the shot has ended the level.

## 4. Siege Weapons

- The game shall provide three selectable weapon types with distinct illustrated appearances and mechanically different launch profiles:
  - **Trebuchet:** a high-arc weapon with a heavy projectile, suited to clearing walls and attacking from above.
  - **Ballista:** a fast, relatively flat direct-fire weapon with a narrow impact area.
  - **Catapult:** a medium-arc, medium-range bombardment weapon with a blast radius distinct from the other weapons.
- Weapon configuration shall make projectile weight, launch speed or power scaling, typical arc, and blast radius observably different among all three types. Weapon choice shall therefore alter both the preview and the outcome of a shot.
- The player shall be able to change the selected available weapon before firing. The selected weapon shall be visually highlighted and named in the HUD.
- Weapon selection shall have material consequences: narrow/direct impacts, heavy impacts, and blast damage shall interact differently with castle layouts and resistant materials. Iron defenses in particular shall resist most ordinary attacks, making weapon and target choice relevant.

## 5. Projectile Physics and Collision

- A fired projectile shall begin at the active machine's release point with initial velocity derived from selected weapon, aim angle, and power.
- Projectiles shall travel continuously and visibly under gravity. Levels with wind shall apply a horizontal influence to both the actual projectile and trajectory prediction.
- Projectiles shall not teleport to a target or resolve damage without visible flight and collision.
- The projectile shall collide with terrain, obstacles, and castle blocks. A castle impact shall apply direct damage based on the projectile/weapon and may apply radial damage according to that weapon's blast radius.
- Projectiles shall visibly rotate or spin in flight in a manner appropriate to their type.
- On firing, the active machine shall animate its firing mechanism, such as an arm swing, rope release, counterweight motion, or ballista recoil. The projectile shall leave the machine in synchronization with that animation.

## 6. Castle Materials, Damage, and Structural Collapse

- Castle blocks shall use at least three mechanically and visually distinct materials:
  - **Wood:** lowest durability and easy to break.
  - **Stone:** higher durability and normally requires multiple ordinary hits.
  - **Iron/armored:** highest durability and resistant to most weapons.
- Each material shall have distinct textured artwork that allows the player to identify it without relying only on labels or solid color.
- Blocks shall retain damage between shots within a level. Their appearance shall progress through visible intact, cracked/damaged, and broken states as applicable.
- When durability reaches zero, a block shall break apart or become debris; it shall not merely vanish without impact feedback.
- Castle support shall be evaluated after blocks are damaged or removed. Blocks that no longer have valid support from terrain or connected load-bearing structure shall become physics-driven bodies and fall under gravity.
- Falling blocks shall be able to tumble visibly and contribute to destruction; collision or falling debris may damage or destabilize other castle blocks where supported by the implementation.
- The game shall wait for damage chains and structural collapse from a shot to resolve before deciding that the player has failed due to running out of shots.
- Impacts and breakage shall create visible dust clouds, chips, and debris appropriate to the struck material. Damage and collapse feedback shall be spatially tied to the impact or failing structure.

## 7. Shot Limit, Destruction, and Outcome Rules

- Each level shall define a finite starting shot allowance appropriate to its challenge.
- The gameplay HUD shall continuously show remaining shots using a medieval-themed counter and icon. It shall decrease as soon as each valid shot is fired and never become negative.
- Destruction percentage shall measure destroyed castle content against the level's initial destructible castle content. A block shall count as destroyed when it is broken or otherwise removed from the viable fortification according to one consistent implementation rule.
- The displayed destruction percentage shall update during damage and collapse, not only at the end of a shot. It shall be clamped to 0–100%.
- Each level shall define and clearly display its required destruction threshold. Reaching or exceeding that threshold shall produce victory after the current impact sequence resolves.
- If the final shot resolves without reaching the threshold, the level shall produce defeat. A projectile still in flight or a collapse still in progress shall not trigger premature defeat.

## 8. Campaign Content and Difficulty Progression

- The campaign shall contain at least five selectable and fully playable levels.
- Levels shall increase in fortification complexity from simple walls to multi-tower fortresses, using different silhouettes, support arrangements, terrain, and distributions of wood, stone, and iron.
- Later levels shall introduce gameplay-affecting environmental or defensive challenges, including:
  - Wind that changes projectile paths, with direction and strength communicated in the HUD and incorporated into trajectory preview.
  - Terrain obstacles that can block low or poorly aimed shots and can be countered through angle, power, or weapon choice.
  - Armored wall sections that resist ordinary damage and encourage selection of an effective weapon or structural weak point.
  - Defenders in later levels that visibly repair damaged, unbroken castle blocks between resolved shots. Repair behavior shall be limited and communicated visually so the player can account for it; it shall not reverse blocks already counted as destroyed.
- Environmental and defensive changes shall create different shot-planning problems; they shall not exist only as labels, background art, or non-colliding scenery.

## 9. Star Rating and Persistence

- Victory shall award one to three stars from the player's actual destruction percentage and number of shots used in that attempt.
- Three stars shall require meeting the level's destruction goal with that level's optimal or explicitly defined high-efficiency shot target. Lower successful efficiency shall award fewer stars; defeat shall not award a new completion rating.
- The rating calculation shall be deterministic and shall not statically grant the same stars to every win.
- The result screen shall show earned stars and the performance values used to determine them.
- The best earned star rating for each completed level shall persist. Replaying with a worse result shall not reduce it.
- Level select shall display each completed level's persisted best rating using styled star symbols.

## 10. HUD, Menus, and Visual Communication

- Gameplay HUD regions shall not overlap each other or obscure the aiming origin, trajectory preview, or primary target. They shall show:
  - Remaining shots with a themed ammunition/shot icon and framed counter.
  - Current destruction percentage and required threshold with a themed progress gauge.
  - Current weapon through its name and illustrated selector icon.
  - Wind direction and strength through a themed indicator whenever wind can affect the level; calm conditions may be shown explicitly.
  - Angle and power through styled aiming indicators or gauges.
- Menus, controls, level thumbnails, result panels, meters, stars, and weapon selectors shall use a coherent medieval-engineering theme and shall not appear as unstyled default Godot widgets or debug labels.
- Weapon selector icons shall depict the three machines rather than distinguish them by text or color alone. Level-select entries shall use castle thumbnails or equivalent illustrated castle imagery.
- Interactive controls shall provide visible hover, pressed, selected, disabled, and locked states where those states apply.

## 11. Art, Animation, and Atmosphere

- The game shall use authored illustrated or pixel-art assets for siege weapons, projectiles, castle materials, terrain, UI, menus, results, and effects. Plain programmatic shapes, solid fills, and placeholder/default assets shall not be the primary presentation.
- Siege machines shall visibly include recognizable wooden frames and type-specific details such as ropes, counterweights, arms, bows, or iron fittings.
- Castle blocks shall use coherent stone, wood, and iron textures plus readable cracked/damaged variants.
- Gameplay backgrounds shall be illustrated landscapes with sky, layered hills or other depth cues, grass, and detailed ground surfaces between weapon and castle. The background shall not be a single flat color.
- Ambient motion shall include drifting clouds and/or birds, without obscuring aiming information.
- Firing, flight, impact, cracking, collapse, meter changes, screen transitions, and result presentation shall use visible animation or transitions rather than all changing instantaneously.
- All screens and assets shall share a consistent medieval engineering palette, line treatment, scale, and level of detail.

## 12. Robustness and Boundary Conditions

- Input during screen transitions, result presentation, and unresolved shots shall not consume additional ammunition or create duplicate projectiles.
- A projectile that leaves the playable bounds or comes to rest without hitting the castle shall be treated as a spent shot and allow the level to continue or conclude normally.
- Destruction, shot, star, and unlock values shall remain within their valid ranges and shall not be incremented more than once for the same event.
- Repair, collapse, and simultaneous block destruction shall not prevent the level from reaching a stable aiming, victory, or defeat state.
- Persistent campaign data shall tolerate a first launch or missing save by initializing the first level as unlocked and all other levels as locked with zero stars.

# Acceptance Criteria

1. **[BUILD] Launch:** Running `godot --headless --path /workspace/game --quit-after 5` exits successfully with no fatal error.
2. **[M1] Aim and preview:** In gameplay, a tester can independently change angle and power through the visible aiming interface, and a visible trajectory line updates to reflect both controls, selected weapon, and wind before firing.
3. **[M2] Physics and destruction:** A fired projectile visibly follows a gravity-driven arc and collides with the castle; repeated or sufficiently strong impacts visibly crack and break blocks, and removing a load-bearing block causes unsupported blocks above it to fall and tumble under physics.
4. **[M3] Limited shots:** Every playable level begins with a finite, visible shot count; each valid fire reduces it by one, and resolving the last shot below the target threshold opens a defeat result.
5. **[M4] Destruction objective:** The HUD displays current destruction percentage and a clear target threshold; the value changes during block breakage/collapse, and meeting the threshold opens a victory result.
6. **[M5] Complete loop:** A tester can traverse title → level select → gameplay → result, then retry or return to level select; winning unlocks the next level immediately, earned stars are shown, and the next level can be started without relaunching.
7. **[D1] Three weapons:** Trebuchet, ballista, and catapult are selectable before firing, have recognizably different illustrated machines/projectiles, and demonstrate different arcs, speeds, projectile properties, and blast radii under equal or comparable aim settings.
8. **[D2] Materials:** Wood, stone, and iron blocks are visually distinguishable by authored textures and exhibit increasing resistance: wood breaks easily, stone survives more ordinary damage, and iron resists most attacks.
9. **[D3] Campaign depth:** Level select contains at least five playable levels; inspection and play show distinct castle layouts with increasing wall/tower complexity and varied material placement, and unlocks persist after leaving the game.
10. **[D4] Later challenges:** Later levels include wind and/or shot-blocking terrain with visible HUD cues and real physics effects; angle, power, or weapon choice provides counterplay. Later content also demonstrates armored defenses and visible between-shot defender repair as described by the campaign design.
11. **[D5] Performance stars:** Winning attempts with different shots used or destruction achieved can produce different star ratings; three stars require the defined efficient performance, and the best rating remains visible on level select after replay or relaunch.
12. **[V1] HUD:** During play, themed, non-overlapping HUD elements simultaneously communicate shots, destruction/threshold, selected weapon, and wind; angle and power are also readable, and the display is not composed solely of plain labels or default widgets.
13. **[V2] Scene readability:** The siege machine is unmistakable on the left, the castle on the right, and detailed terrain lies between them; material textures are distinct and the aiming trajectory remains clearly visible over the scene.
14. **[V3] Action feedback:** Firing animates the machine, the projectile remains visible and spins through its arc, impact creates dust/debris, blocks visibly crack before breaking when durability permits, unsupported pieces fall instead of instantly disappearing, and the destruction gauge updates with the damage.
15. **[A1] Coherent art direction:** Title, level select, siege scene, weapons, castle, terrain, HUD, results, and effects consistently read as one medieval-engineering visual style with no prominent placeholder or default-Godot presentation.
16. **[A2] Illustrated game objects:** Each weapon is depicted as an authored wood/rope/iron siege machine, and wood, stone, and iron blocks use authored textured artwork rather than plain colored shapes.
17. **[A3] Environment art:** Every gameplay scene has an illustrated sky and layered landscape with atmospheric depth, grass and surface detail on the ground, rather than a flat-color background.
18. **[A4] Themed UI:** The shot counter has a medieval frame/icon, the destruction objective uses a themed bar, weapon choices use illustrated icons, level choices use castle imagery, and controls do not retain default Godot styling.
19. **[A5] Animation and atmosphere:** A normal shot visibly demonstrates machine motion, projectile rotation, impact dust/debris, and physical block tumbling; gameplay also includes ambient drifting clouds and/or birds.
20. **Source-intent completeness:** Across the five levels, a tester can observe escalating castle complexity, limited ammunition strategy, material and structural weak points, later wind/obstacles/armor/repairs, and a performance-based victory-results-progression loop.
