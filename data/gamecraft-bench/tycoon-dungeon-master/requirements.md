# Overview

**Dungeon Master** is a complete, playable dungeon-management tycoon micro-game for Godot 4. The player runs an underground evil enterprise: spend gold to excavate and specialize a dungeon, recruit and sustain monsters, deploy traps, and withstand increasingly dangerous hero waves. The playable loop begins at a title screen and ends on a styled results screen after either the dungeon heart is destroyed or the player reaches the configured wave-survival milestone.

The game shall present its systems in a coherent dark-fantasy underground style. Dungeon terrain, rooms, characters, traps, effects, menus, and HUD shall use authored illustrated or pixel-art assets rather than relying on default Godot controls, flat solid-color geometry, or text-only representations.

## Game Purpose

The player’s goal is to keep the dungeon heart intact until the wave milestone is reached. Success depends on balancing limited gold and food among excavation, room functions, traps, monster recruitment, and monster morale. Defeated heroes replenish gold, while heroes who escape increase fame and make later attacks more dangerous. The intended experience is a readable cycle of building, preparing, observing an invasion, collecting the outcome, and adapting the dungeon before the next wave.

# Functional Requirements

## 1. Game Flow and End States

- **FR-1.1 [M5]** The game shall open on a themed title screen that identifies the game as **Dungeon Master** and provides a control to start a new dungeon.
- **FR-1.2 [M5]** Starting a new dungeon shall initialize the gameplay view, starting resources, dungeon heart, surface entrance, undug earth, wave progression, fame, and an initial buildable/passable area.
- **FR-1.3 [M5]** The active gameplay loop shall support, in order and repeatedly, dungeon construction and management, a periodic hero invasion, resolution of hero movement/combat/traps, and a preparation opportunity for the next wave.
- **FR-1.4 [M5]** The run shall end immediately when heroes reduce the dungeon heart’s health to zero, producing a defeat result.
- **FR-1.5 [M5]** The run shall end when the player completes the configured wave-survival milestone with the dungeon heart still intact, producing a victory result.
- **FR-1.6 [M5]** Either end state shall display a styled results screen containing, at minimum, the outcome, waves survived, final gold, final creature count, fame/threat reached, and hero outcome statistics (defeated and escaped). The screen shall provide a way to start a fresh run or return to the title screen.

## 2. Dungeon Construction and Rooms

- **FR-2.1 [M1]** The dungeon shall be arranged on a visible grid within a side-on cross-section of earth. Undug soil shall be visually and functionally distinct from excavated, passable space.
- **FR-2.2 [M1, M4]** During management play, the player shall be able to select eligible soil grid cells and spend a stated amount of gold to excavate them. A successful dig shall deduct gold, remove the earth, create passable floor, and produce a visible debris/digging effect.
- **FR-2.3 [M1]** Excavation shall allow the player to design connected corridors and chambers rather than reveal an entirely pre-built dungeon. A new excavation shall be legal only when it maintains a traversable connection to the existing dungeon network; illegal cells shall not be excavated and shall receive clear feedback.
- **FR-2.4 [M4]** If the player lacks the displayed digging cost, the dig shall not alter the grid or gold balance and the UI shall visibly explain that more gold is required.
- **FR-2.5 [D2]** The player shall be able to designate eligible excavated chambers as each of four room types: treasure room, trap room, barracks, and hatchery. Designation controls shall identify the selected type and any gold cost before confirmation.
- **FR-2.6 [D2, A3]** Each room type shall have a distinct authored visual treatment and function: treasure rooms contain visible treasure and attract heroes deeper; trap rooms support defensive trap use and damage-focused strategy; barracks house monsters and are a preferred environment for applicable monster types; hatcheries display eggs/food-production dressing and generate food over time.
- **FR-2.7 [D2, V2]** Room boundaries and corridor connections shall remain readable in the cross-section. Treasure glints, barracks weapons/furnishings, hatchery eggs, and trap-room fixtures shall make room roles recognizable without depending only on labels or color changes.

## 3. Gold, Food, and Resource Rules

- **FR-3.1 [M4, V1]** Gold shall be a finite gameplay resource. A permanently visible HUD counter with a coin icon shall show the current balance and update immediately after every gain or expense.
- **FR-3.2 [M4]** Gold shall be earned from loot dropped by defeated heroes and spent on excavation, monster recruitment, trap placement, and acquiring food. None of these actions shall be free.
- **FR-3.3 [M4]** Before any purchase, the interface shall show its gold cost. An unaffordable action shall fail without changing game state and shall produce visible insufficient-gold feedback.
- **FR-3.4 [M2, M4]** Food shall be a tracked resource used for monster upkeep. Food shall be produced by hatcheries and may also be acquired by spending gold through an explicit player control.
- **FR-3.5 [M2]** At each defined upkeep interval, every recruited monster shall consume its stated food upkeep. If available food cannot cover upkeep, affected monsters shall lose happiness; the game shall never allow the food value to become negative.

## 4. Monster Recruitment, Placement, and Morale

- **FR-4.1 [D1, A2]** The recruitment roster shall contain at least four monster types. Every type shall have its own authored character sprite or animation and a displayed name, positive gold cost, food-upkeep value, combat strength, and preferred room type.
- **FR-4.2 [D1]** The four or more types shall differ meaningfully in costs and combat statistics, and their room preferences shall not all be identical. Their silhouettes, equipment, or creature designs shall distinguish them; text, primitive shapes, and simple recolors alone are insufficient.
- **FR-4.3 [M2, M4]** The player shall recruit a monster by selecting its illustrated roster card, paying its displayed gold cost, and placing it in a valid excavated room with available capacity. Successful placement shall deduct gold and visibly spawn that monster in the selected room.
- **FR-4.4 [M2]** Recruitment shall fail with specific visible feedback if gold is insufficient, the target is not a valid room, or room capacity has been reached. Failed placement shall not deduct resources.
- **FR-4.5 [M2, D2]** Each monster shall have a happiness value affected by room suitability and food upkeep. A monster in its preferred room with food supplied shall maintain or recover happiness; an unsuitable room, overcrowding, or missed upkeep shall reduce happiness over time.
- **FR-4.6 [M2, V1]** A permanently visible creature-happiness meter shall summarize current monster morale, and selection details shall make the causes of an individual monster’s morale state understandable. The HUD shall also show current creature count.
- **FR-4.7 [M2]** A monster whose happiness remains at the minimum for a defined grace period shall desert: it shall visibly leave or disappear, cease fighting and consuming upkeep, reduce the creature count, and trigger a desertion notification. The grace period shall be long enough for the player to observe and correct the condition before desertion.
- **FR-4.8 [A5]** Outside combat, monsters shall use visible idle and/or short patrol animation within their assigned rooms.

## 5. Traps

- **FR-5.1 [D4, M4]** The player shall be able to purchase and place traps on valid excavated cells in both corridors and rooms. Placement shall show the selected trap, its gold cost, and whether the target cell is valid.
- **FR-5.2 [D4]** At least two trap types shall be available. They shall use different authored visuals and have mechanically different effects, such as direct damage versus slowing or repeated damage.
- **FR-5.3 [D4, V3]** When a hero reaches an armed trap, the trap shall trigger, apply its stated effect to that hero, and display a recognizable activation animation/effect and resulting damage or status feedback.
- **FR-5.4 [M4]** An invalid or unaffordable trap placement shall not place a trap or deduct gold and shall visibly state why the action failed.

## 6. Hero Waves, Navigation, and Combat

- **FR-6.1 [M3]** Hero waves shall begin periodically after a visible preparation countdown or equivalent clearly communicated timing. The start of every invasion shall produce a prominent on-screen alert.
- **FR-6.2 [M3, V2]** Heroes shall enter through the visible surface entrance and navigate only through connected passable dungeon space, prioritizing a reachable treasure room and proceeding toward the dungeon heart as the ultimate destructive objective. They shall not move through undug earth.
- **FR-6.3 [D3, A2]** The hero roster shall include at least warrior, mage, and rogue types. Each shall have a distinct authored sprite/animation, combat behavior, and vulnerability or weakness that changes the value of monster/trap choices.
- **FR-6.4 [D3]** The warrior, mage, and rogue shall use observably different approaches—for example, close durable combat, ranged magical attacks, and fast/evasive or trap-resistant movement—while remaining subject to a distinct counter or weakness communicated through UI or feedback.
- **FR-6.5 [M3, V3]** On encountering monsters, heroes and monsters shall engage automatically. Combat shall use their combat statistics, visibly show attacks and impacts, update health or damage feedback, and remove defeated participants from active play.
- **FR-6.6 [M3, V3]** A defeated hero shall visibly drop loot; the loot shall then be collected or credited as gold with an observable coin/transfer effect and an immediate HUD update.
- **FR-6.7 [M3]** A surviving hero shall be able to escape by returning to the surface entrance. Escape shall trigger a clear notification, increment escaped-hero statistics, and increase dungeon fame.
- **FR-6.8 [M5]** Heroes that reach the dungeon heart shall attack it. Heart health and damage shall be visible, and reaching zero health shall transition to the defeat results screen.

## 7. Fame and Difficulty Escalation

- **FR-7.1 [D5, V1]** The HUD shall permanently show the current wave and fame/threat level in a clear region separate from gold and creature information.
- **FR-7.2 [M3, D5]** Each escaped hero shall increase fame by a defined, visible amount. Defeated heroes shall not produce this escape-based fame increase.
- **FR-7.3 [D3, D5]** Later waves shall be stronger than early waves through increased party size, stronger hero statistics, more dangerous hero-type composition, or a combination of these. Fame gained from escapes shall further increase the strength of subsequent parties.
- **FR-7.4 [D5]** Wave/fame escalation shall continue until the victory milestone, requiring the player to improve dungeon depth, trap coverage, monster strength, or creature support to keep pace.
- **FR-7.5 [D5]** Between waves, the interface shall communicate the next wave number, current fame/threat, and an indication of the incoming party’s relative strength so the player can prepare.

## 8. Interface, Readability, Feedback, and Presentation

- **FR-8.1 [V1, A4]** During gameplay, non-overlapping HUD regions shall continuously display gold with a coin icon, food, creature count, creature happiness, dungeon-heart health, current wave, and fame/threat.
- **FR-8.2 [V2]** At normal gameplay scale, the cross-section shall clearly distinguish undug dirt, dug corridors, all four room types, the surface entrance, dungeon heart, monsters, heroes, and traps.
- **FR-8.3 [A1-A4]** The game shall use one coherent dark-fantasy pixel-art or illustrated visual language. Dirt, stone, carved floors, room dressing, characters, traps, and dungeon-stone UI chrome shall be authored/textured assets. Menus and controls shall be themed rather than default Godot widgets.
- **FR-8.4 [A4]** The monster roster shall use illustrated cards. Interactive build, room, trap, and recruitment controls shall visibly show selected, hovered, affordable/unaffordable, valid/invalid, and disabled states as applicable.
- **FR-8.5 [V3]** Every material action shall have immediate observable feedback: debris and removed earth for digging; a spawn effect for monster placement; an invasion alert for hero entry; attack/impact effects for combat; an activation effect for traps; and visible loot/coin feedback for hero defeat.
- **FR-8.6 [A5]** The active dungeon shall include animation and ambience: heroes walk and fight, monsters idle/patrol and fight, traps animate on activation, digging emits debris, and at least two ambient underground effects—such as flickering torchlight and dripping water—remain visible during play without obscuring state information.
- **FR-8.7 [V1-V3]** Visual effects, alerts, tooltips, and panels shall not cover the resource HUD or prevent the player from identifying rooms, units, traps, or actionable grid cells.

## 9. Boundary and State Integrity

- **FR-9.1** Gold, food, unit health, heart health, and happiness shall not display values below zero.
- **FR-9.2** A grid cell shall not simultaneously hold incompatible structures; the game shall prevent overlapping room fixtures, traps, or unit placements where the placement rules disallow them.
- **FR-9.3** Player construction and recruitment input shall be disabled after either end condition is reached and while the results screen is active.
- **FR-9.4** Starting a new dungeon after a completed run shall reset resources, dungeon layout, units, traps, fame, wave number, timers, heart health, and run statistics to their initial values.
- **FR-9.5 [BUILD]** The Godot 4 project shall launch successfully from `/workspace/game/` using `godot --headless --path /workspace/game --quit-after 5`, exit with code 0, and emit no fatal errors.

# Acceptance Criteria

- **AC-1 [BUILD]** Running `godot --headless --path /workspace/game --quit-after 5` exits successfully with code 0 and no fatal errors.
- **AC-2 [M5]** From launch, a tester can start at the title screen, begin a new dungeon, build and manage it, encounter at least one hero wave, and reach a styled results screen through either heart destruction or the configured survival milestone; the results screen reports the required run statistics and offers replay/title navigation.
- **AC-3 [M1, M4, V3]** With enough gold, selecting connected soil cells deducts the displayed cost and changes those cells from textured earth to connected passable corridors/chambers with debris feedback. An unconnected, invalid, or unaffordable dig leaves both terrain and gold unchanged and explains the failure.
- **AC-4 [D2, A3]** A tester can designate treasure, trap, barracks, and hatchery rooms. Each has a recognizable authored treatment and its specified function: treasure attracts heroes, traps support defense, barracks support applicable monsters, and hatcheries produce food.
- **AC-5 [M4, V1]** Gold is always visible with a coin icon; digging, recruitment, trap placement, and food acquisition each charge gold; defeated heroes add gold; and every insufficient-gold attempt fails visibly without producing the purchase.
- **AC-6 [M2, D1]** The roster exposes at least four visually distinct monster types with different combat statistics, costs, upkeep, and room preferences. The tester can recruit and place them, and the HUD updates creature count and happiness immediately.
- **AC-7 [M2]** Observing monsters through upkeep intervals confirms that food is consumed, a suitable and supplied monster stays happier than an overcrowded, unsuitable, or unfed one, and a monster left at minimum happiness through the grace period deserts and is removed from the count.
- **AC-8 [D4]** At least two visually and mechanically distinct traps can be purchased and placed in valid rooms or corridors. A hero stepping on each trap suffers its advertised effect and the trap visibly activates.
- **AC-9 [M3, D3]** Periodic invasion alerts precede heroes entering at the surface. Warrior, mage, and rogue heroes are visually distinct and exhibit different combat approaches and weaknesses while following connected paths toward treasure and the heart.
- **AC-10 [M3, V3]** In a wave, heroes visibly fight monsters and trigger traps. Killing a hero visibly drops/credits gold; allowing one to survive and return to the entrance records an escape and increases fame.
- **AC-11 [D3, D5]** Comparing early and later waves shows a measurable increase in party strength. Allowing heroes to escape raises the visible fame/threat value and makes a subsequent party stronger than it would be at the lower fame value.
- **AC-12 [V1, V2]** Throughout play, the non-overlapping HUD simultaneously communicates gold, food, creature count, happiness, heart health, wave, and fame/threat, while the dungeon view keeps terrain, entrance, heart, every room type, monsters, heroes, and traps visually distinguishable.
- **AC-13 [A1-A5, V3]** Inspection confirms authored, coherent dark-fantasy art for characters, textured terrain, room dressing, traps, roster cards, menus, and HUD chrome. Digging, placement, invasion, walking, idle/patrol, combat, trap triggering, loot, torchlight, and water ambience all produce visible animation or effects; no required gameplay object is represented only by a primitive shape, flat fill, default widget, or text label.
- **AC-14 [M5]** Reducing heart health to zero produces defeat and disables play; completing the configured wave milestone with positive heart health produces victory. Starting again resets all run state.
