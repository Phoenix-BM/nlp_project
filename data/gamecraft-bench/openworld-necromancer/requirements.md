# Overview

Open-World Necromancer is a complete, shippable Godot 4 dark-fantasy micro-game. The player freely explores one connected world as a necromancer, fights living opponents in real time, turns their persistent corpses into an autonomous undead army, conquers defended settlements, and survives increasingly dangerous hero hunters as infamy rises. The title screen, exploration, combat, raising, army management, conquest, resource progression, and hero escalation shall form one uninterrupted playable experience rather than separate demonstrations.

## Game Purpose

The game shall deliver the fantasy that every defeated enemy can become a recruit and every captured battlefield can become part of the player's growing domain. The primary progression loop is: explore a region, defeat active enemies, raise selected corpses into distinct minions, use the enlarged army to overcome stronger defenders, claim territory, gain soul energy, and face stronger opposition caused by increased infamy. Player-caused state changes shall remain observable and relevant later in the same run.

# Functional Requirements

## 1. Startup and Title Screen

- **FR-1.1:** The deliverable shall be a Godot 4 project located at `/workspace/game/` and shall start without fatal errors.
- **FR-1.2:** Startup shall present a composed dark-fantasy title screen containing the game name **Open-World Necromancer**, gothic-styled presentation, an atmospheric graveyard-oriented background with mist and recognizable themed scenery or silhouettes, and an interactive Play button that visibly pulses or emits eerie light.
- **FR-1.3:** Activating Play shall visibly transition into the playable world and initialize a new run. It shall not lead to a static showcase or disconnected scenario selector.

## 2. Connected Open World and Exploration

- **FR-2.1:** The player shall directly control the necromancer and move freely between at least three spatially connected regions in the same world. No region may require selection from a menu or reset run state when entered.
- **FR-2.2:** The connected world shall include at least three of these region identities: village, graveyard, forest, and ruined keep. At least one capturable village or keep shall be present.
- **FR-2.3:** Each region shall be visually distinguishable through its terrain treatment, lighting, and environmental props. Terrain shall be textured or illustrated rather than predominantly uniform color fills.
- **FR-2.4:** Regions shall differ in enemy composition and available corpse quality. Those differences shall affect which undead types the player can obtain, not merely region labels or background colors.
- **FR-2.5:** Player, regular enemies, corpses, undead classes, hero hunters, buildings, and props shall have recognizable silhouettes and dark-fantasy artwork. Identification shall not depend on explanatory name labels.

## 3. Real-Time Combat

- **FR-3.1:** Guards, militia, wildlife, defenders, patrols, and hero hunters, as applicable to their region and state, shall be active agents that detect valid hostile targets, move toward or position around them, attack, take damage, display current health, react visibly to hits, and die.
- **FR-3.2:** The player shall have a dark-magic attack usable in real time through click-to-attack interaction. Ability hotkeys shall provide access to the raise spell and any other implemented combat or command abilities, with their bindings communicated in the game UI.
- **FR-3.3:** The player shall be able to direct the undead army to engage a chosen threat. After a command or hostile detection, minions shall navigate toward valid targets and attack autonomously; they shall not require manual repositioning.
- **FR-3.4:** Attacks shall have readable, multi-frame visual feedback appropriate to their source, including dark-magic effects, attack motion or projectiles, impact feedback, and enemy reactions. Damage and death shall not be conveyed only through text.
- **FR-3.5:** When a raisable living enemy dies, its death shall visibly transition into a corpse object at the death location. The corpse shall remain present and targetable in the same play space until raised or otherwise explicitly consumed by a game rule.
- **FR-3.6:** The game shall communicate player defeat and provide a functional way to begin a new run or return to the title screen. It shall not leave the game in an unresponsive state.

## 4. Corpse Targeting and Raising the Dead

- **FR-4.1:** The player shall be able to select or otherwise target one specific nearby corpse and begin a raise-spell channel on that corpse.
- **FR-4.2:** Raising shall require a visible channel interval during which a multi-frame necromantic summoning effect plays at the corpse. The interaction shall provide visible progress or an equally clear indication that channeling is underway.
- **FR-4.3:** On successful completion, the targeted corpse shall be consumed and visibly transform or emerge as one undead minion at that location. Raising shall never be implemented solely as a counter increment or as a minion spawned without a corpse source.
- **FR-4.4:** A newly raised minion shall join the player's persistent army, follow the necromancer, navigate around the playable world, acquire or obey commands against threats, fight, take damage, show health, and die when its health reaches zero.
- **FR-4.5:** Raising shall fail or remain unavailable when the target is not a valid corpse or when the army is at capacity. The UI shall clearly communicate the reason without consuming the corpse.
- **FR-4.6:** The resulting undead class shall be determined by corpse source or quality. The game shall provide at least three meaningfully distinct normal classes consistent with the source vision: a melee skeleton warrior, a durable close-range zombie brute, and a ranged spectral archer. An elite hero corpse shall produce a visibly stronger elite undead.
- **FR-4.7:** Undead classes shall differ observably in appearance and combat behavior, including role or attack range and combat attributes such as health, damage, or durability. Class differences shall not exist only in UI text.

## 5. Army Management and Necromantic Capacity

- **FR-5.1:** A styled in-game army panel shall update live and show total minion count, maximum capacity, type composition, and the health of current minions. Its counts, types, and health values shall agree with the minions visibly present in the world.
- **FR-5.2:** Army size shall be capped by the player's current necromantic power level. Capacity shall constrain raising decisions and shall be displayed before the player attempts to raise a corpse.
- **FR-5.3:** The player shall be able to select and dismiss an existing minion through the army panel to free one capacity slot. Dismissal shall remove that exact minion from both the world and the live panel and shall not create a raisable corpse.
- **FR-5.4:** The game shall provide a progression use for earned soul energy, accessible without resetting gameplay, that improves necromantic power and increases army capacity. The cost and resulting capacity change shall be shown before purchase, and energy shall be deducted only when the upgrade succeeds.

## 6. Territory Conquest, Garrisons, and Soul Energy

- **FR-6.1:** A village or keep may be claimed only after the player has defeated its active defenders. Entering the location or filling a passive progress bar alone shall not capture it.
- **FR-6.2:** Once eligible, the player shall receive a clear in-world claim interaction. Successful claiming shall persistently change the location from hostile territory into a dark stronghold.
- **FR-6.3:** Conquest shall animate over multiple frames and leave visible persistent changes, including a darker or necromantic building/terrain palette and visible undead guards stationed at the location.
- **FR-6.4:** Garrisoned undead shall remain visibly associated with the captured location and shall defend it from hostile attackers without being counted as ordinary following army members unless the UI explicitly transfers them between roles.
- **FR-6.5:** Each captured territory shall generate soul energy repeatedly over time while the run continues. The HUD shall display the current soul-energy total and provide visible feedback for each income event.
- **FR-6.6:** Soul energy shall be spendable on the necromantic-power/capacity progression defined in FR-5.4, so territory income has a functional effect on later play.
- **FR-6.7:** Ownership, visual conversion, garrison presence, and accumulated soul energy shall persist while the player explores other regions and returns.

## 7. Infamy and Escalation

- **FR-7.1:** The gameplay HUD shall contain a live infamy meter or rank with visible progress toward the next escalation threshold.
- **FR-7.2:** Infamy shall increase as a direct result of enemy kills, successful corpse raising, and territory conquest. Each increase shall produce readable HUD feedback identifying that infamy changed.
- **FR-7.3:** Crossing higher infamy thresholds shall alter subsequent play by producing stronger hero hunters and at least one additional observable pressure increase, such as larger patrols or tougher defenders.
- **FR-7.4:** Escalation shall occur in the connected world during the active run, and the UI shall announce or visibly signal the new threat level. It shall not exist only in a separate scripted scene.

## 8. Hero Hunters and Elite Recruitment

- **FR-8.1:** Hero hunters shall spawn in response to rising infamy and actively pursue the player or attack a player-controlled territory. They shall navigate, attack, take damage, show health, and be defeatable.
- **FR-8.2:** The hunter roster shall use the dark-fantasy archetypes of paladins, witch-hunters, or adventuring parties. A hunter shall be visibly distinct from regular enemies through silhouette, equipment, effects, and stronger combat presentation.
- **FR-8.3:** Every spawned hero type shall execute at least one observable special ability during combat, such as a shield, heal, charge, or area attack. The ability shall have a readable multi-frame tell, active effect, and gameplay consequence rather than being described only by text.
- **FR-8.4:** A defeated hero shall transition into a persistent, visually elite corpse. Raising that specific corpse shall consume it and produce an elite undead with visibly superior appearance and combat capability compared with normal minions.
- **FR-8.5:** Higher infamy shall produce a materially harder hunter encounter through stronger hero statistics, additional heroes or companions, or more dangerous abilities, and this change shall affect future encounters in the same run.

## 9. Interface, Feedback, Continuity, and Presentation

- **FR-9.1:** During gameplay, the HUD shall keep essential state readable without opening a separate scenario: player health, soul energy, infamy, army count/capacity, army composition/health, relevant ability bindings or states, and contextual corpse/claim interactions.
- **FR-9.2:** Gameplay menus and panels shall pause or coexist with gameplay consistently and shall return the player to the same persistent world state when closed.
- **FR-9.3:** Corpse consumption, minion identity and health, army capacity, territory ownership, garrisons, soul energy, necromantic upgrades, and infamy shall remain consistent across exploration, combat, raising, management, conquest, and hunter encounters for the duration of a run.
- **FR-9.4:** Terrain, characters, corpses, effects, buildings, title screen, HUD, and panels shall share a coherent dark-fantasy necromancy visual language. Primary UI shall use themed frames, icons, typography, colors, and effects rather than generic unstyled boxes.
- **FR-9.5:** Important state changes shall use continuous visual feedback: attack casting and impacts, hit reactions, death-to-corpse transition, raise channel and emergence, minion movement and attacks, stronghold conversion, soul-income gain, infamy escalation, and hero abilities. These events shall not be instant unanimated toggles or blinking text substitutes.
- **FR-9.6:** The player shall be able to progress from title to exploration, combat, raising, army management, conquest, soul progression, infamy escalation, a hero encounter, and elite recruitment without restarting or loading unrelated demonstrations.

# Acceptance Criteria

## Build and Startup

- **AC-BUILD:** Running `godot --headless --path /workspace/game --quit-after 5` exits with code 0 and reports no fatal errors.
- **AC-A1:** On launch, the evaluator sees the game name, gothic dark-fantasy title composition, misty graveyard-themed scenery, and a visibly pulsing/eerie Play button; activating it enters gameplay.

## Core Mechanics

- **AC-M1:** In one gameplay space, an active enemy detects and moves toward a hostile target, attacks, takes player or minion damage while showing health and hit feedback, dies through a visible transition, and leaves a persistent targetable corpse at its death location.
- **AC-M2:** The evaluator targets one specific corpse and channels Raise. A summoning effect persists through the channel, the selected corpse is consumed, and a corresponding undead appears, follows the player, navigates toward a threat, and attacks it autonomously.
- **AC-M3:** Raising different available corpse sources produces at least three visually and behaviorally distinct normal undead roles, and a hero corpse produces an elite undead. The live army panel matches visible minion count, class composition, individual health, and capacity; reaching capacity blocks raising, while dismissing a selected minion frees space.

## Content and Progression

- **AC-D1:** Without selecting a level or resetting state, the evaluator physically travels through at least three connected regions. Each has recognizably different terrain art, lighting, props, enemy composition, and corpse/undead opportunity.
- **AC-D2:** The evaluator clears defenders from a village or keep and then claims it. An animated conversion leaves altered dark buildings or palette and visible undead guards; ownership persists after leaving. Soul energy visibly increases over time and can be spent to increase necromantic power/army capacity.
- **AC-D3:** After infamy rises, a visually distinct hero hunter appears in the active world, pursues the player or a captured territory, and performs a visibly telegraphed special ability. Killing it leaves an elite corpse that can be raised into a stronger elite undead.
- **AC-D4:** Kills, successful raises, and conquest each visibly increase the infamy meter or rank. Crossing a threshold visibly announces escalation and makes a later encounter harder through stronger hunters plus larger patrols or tougher defenders.

## End-to-End Functionality

- **AC-V1:** In a single uninterrupted run, the evaluator kills enemies, observes their corpses, raises selected bodies, uses the larger army to win a stronger fight, captures territory, receives soul income, and spends that income. Consumed corpses, army membership and health, ownership, and resource totals remain consistent throughout.
- **AC-V2:** From the functional title screen, the evaluator can explore, fight, raise, manage and dismiss minions, conquer a location, gain and spend soul energy, raise infamy, encounter a hunter, and recruit its elite corpse without restarting. Earlier player actions observably affect later army size, territory state, and encounter difficulty.

## Visual and Animation Quality

- **AC-A2:** The title, connected regions, necromancer, living enemies, corpses, normal and elite undead, heroes, strongholds, effects, and UI use one coherent dark-fantasy art direction; major world objects are recognizable without labels and are not predominantly primitive placeholders.
- **AC-A3:** Regions use textured or illustrated terrain and themed props; characters and corpse classes have distinct readable silhouettes; army, soul, and infamy interfaces use styled frames/icons rather than generic boxes.
- **AC-A4:** The evaluator can observe multi-frame continuity for dark-magic attacks, impacts/reactions, death into a corpse, raise channeling and undead emergence, minion following and combat, conquest conversion, soul-income feedback, and hero special abilities. None of these required actions is represented solely by an instant state flip, label, or hard cut.
