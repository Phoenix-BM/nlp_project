# Overview

Hex Conquest is a complete, playable turn-based conquest strategy micro-game built in Godot 4. A human-controlled faction and an AI-controlled faction compete on a generated hex-tiled continent. The player earns gold from controlled cities, recruits armies, moves and fights according to terrain, explores through fog of war, and captures territory until one faction satisfies an end condition.

The game must present a cohesive medieval-war visual identity across the map, units, cities, fog, menus, HUD, and result screens. Gameplay assets must use authored illustrated or pixel-art imagery rather than placeholder geometry, solid-color shapes, or unstyled default Godot controls.

## Game Purpose

The game must create strategic tension through incomplete information and competing economic and military priorities. The player must decide when to scout, expand for city income, consolidate defensive positions, exploit terrain and chokepoints, and attack before the AI faction gains a stronger economy. A complete session must be playable from title screen through a victory or defeat result without restarting the application.

# Functional Requirements

## 1. Application Flow and Game States

- **FR-1.1 [M5]** The application must open on a styled title screen that identifies the game as **Hex Conquest** and provides a control that begins play.
- **FR-1.2 [M5, D1]** Beginning play must open a faction-selection screen before map play starts.
- **FR-1.3 [M5]** Confirming a faction selection must generate and initialize a playable map, assign the unselected opposing faction to the AI, and enter the first player turn.
- **FR-1.4 [M5]** Map play must continue through alternating player and AI turns until a victory or defeat condition is met.
- **FR-1.5 [M5]** A completed game must open a styled result screen that clearly states **Victory** or **Defeat**, presents final territory statistics, and offers separate controls to start a rematch or return to the title screen.
- **FR-1.6 [M5]** Rematch must initialize a fresh playable session without relaunching the application. Returning to title must restore the title-screen flow without relaunching.

## 2. Factions and Session Setup

- **FR-2.1 [D1]** At least two factions must be selectable. Each selection must show the faction's name, color scheme, and its gameplay-defining benefit before confirmation.
- **FR-2.2 [D1]** The factions must differ mechanically through at least one of these properties: available unit roster, city-income bonus, or starting-position advantage.
- **FR-2.3 [D1, V2, A2]** Each faction must have distinct authored visual treatment. Ownership must remain identifiable through faction-specific unit art, colors, and city flags, including when several objects occupy nearby hexes.
- **FR-2.4 [D1]** Faction benefits must affect the initialized session and must not be descriptive or cosmetic only.

## 3. Generated Hex Map and Terrain

- **FR-3.1 [M1, D3, V2]** Each session must generate a contiguous map made of clearly bordered hexagonal tiles. Movement, adjacency, attack range, vision, and city occupation must use hex-grid relationships rather than square-grid or free-form coordinates.
- **FR-3.2 [D3, A3]** The map must contain plains, forests, mountains, and rivers or river crossings. Plains, forests, and mountains count as the required three primary terrain types; rivers may be represented on hexes or on borders between adjacent hexes.
- **FR-3.3 [M1, D3]** Plains must have the lowest normal land movement cost, forests must cost more movement than plains, mountains must be impassable, and crossing a river must add a movement cost beyond the destination tile's normal cost.
- **FR-3.4 [M4, D3]** Terrain must influence combat defense. At least one passable terrain type, such as forest, must grant a greater defensive benefit than plains, and this benefit must be included in damage resolution.
- **FR-3.5 [V2, A3]** Terrain types must be distinguishable without relying on labels alone. Tiles must use authored textured or illustrated hex art with recognizable surface details such as grass, trees, mountain peaks, and river water.
- **FR-3.6 [D5, A3]** The generated map must contain at least four capturable cities. Cities must be illustrated structures visually distinct from ordinary terrain, and the initial placement of factions, cities, impassable terrain, and traversable routes must leave the win conditions reachable by both sides.

## 4. Turn Structure and Resources

- **FR-4.1 [M2, V1]** Turns must alternate between the human player and the AI. The HUD and turn-transition feedback must always identify the active faction and the current turn number.
- **FR-4.2 [M2]** At the start of a faction's turn, every city controlled by that faction must generate gold for it. Any faction-specific income modifier must be applied at this point.
- **FR-4.3 [M2, V3]** Start-of-turn income must visibly change the active faction's gold total and provide a clear income cue before normal actions proceed.
- **FR-4.4 [M2, V1]** The player turn must make the income, recruitment, movement, and attack portions of play clear. Income occurs automatically at turn start; the player may then recruit at owned cities and issue legal move or attack actions to eligible units before selecting **End Turn**.
- **FR-4.5 [M1, V1]** Each unit must have a per-turn movement allowance. Movement spent during the turn must reduce the unit's displayed movement remaining, and the allowance must reset when that faction's next turn begins.
- **FR-4.6 [V3]** Ending the player turn must disable further player actions, show a visible turn-change transition, execute the AI turn, and then clearly signal the next player turn.

## 5. Units and Recruitment

- **FR-5.1 [D2]** At least infantry, cavalry, and siege units must be recruitable. Every unit type must have its own authored sprite, movement range, attack value, and tactical role.
- **FR-5.2 [D2]** Infantry must be the comparatively inexpensive ground-holding unit, cavalry must have greater mobility for rapid strikes, and siege must be specialized for attacking fortified or city positions.
- **FR-5.3 [M2]** Each unit type must have a displayed gold cost. A player may recruit only at a city currently controlled by the player's faction and only when the faction has enough gold and the resulting placement is legal.
- **FR-5.4 [M2]** Successful recruitment must deduct the listed cost exactly once and create the selected unit at the recruiting city or a clearly indicated legal adjacent placement hex.
- **FR-5.5 [M2]** A recruitment attempt with insufficient gold must create no unit, deduct no gold, and show an explicit visible cue that funds are insufficient. Other illegal placement attempts must likewise explain why recruitment did not occur.
- **FR-5.6 [A2]** Unit type and faction must both be visually readable from the unit artwork; units must not be represented by colored rectangles, generic blobs, or one shared sprite with no type distinction.

## 6. Selection and Movement

- **FR-6.1 [M1, V3]** Clicking an eligible player unit during the player turn must select it, visibly emphasize it, populate the selected-unit HUD, and highlight all hexes it can legally reach with its current movement allowance.
- **FR-6.2 [M1]** Reachability must account for cumulative terrain costs, river-crossing surcharges, impassable mountains, occupied hexes, map boundaries, and the unit's movement remaining. Hexes that cannot legally be entered must not be presented as reachable.
- **FR-6.3 [M1, V3, A5]** Clicking a highlighted destination must move the unit tile-by-tile along a legal path, deduct the path's total movement cost, and animate traversal rather than snapping directly to the destination.
- **FR-6.4 [V1]** The selected-unit panel must show, at minimum, the unit type, current and maximum HP, and movement remaining. It must update immediately after movement or combat and clear or change when the selection is no longer valid.
- **FR-6.5 [M1]** Input outside the map, selection of a hidden enemy, selection of an ineligible unit, or selection of an illegal destination must not corrupt game state or spend movement.

## 7. Fog of War and Vision

- **FR-7.1 [M3, V2]** At session start, fog must cover every tile outside the player's starting territory and current unit vision.
- **FR-7.2 [M3]** Each player unit must reveal tiles within its defined hex-based vision range. Moving a unit must recalculate visibility and reveal newly observed adjacent or in-range hexes.
- **FR-7.3 [M3]** Enemy units and enemy or neutral cities outside current player vision must not be visible or selectable and must not expose their current position through the HUD or other map indicators.
- **FR-7.4 [M3, V2]** Fog-covered areas must be visually distinct from currently revealed terrain. Fog must be functional concealment rather than a transparent cosmetic overlay that leaves enemy positions readable.
- **FR-7.5 [V3, A5]** Newly revealed tiles must use a visible fog-lift animation or tween. Visibility changes must not disclose tiles beyond the units' configured vision ranges.

## 8. Combat

- **FR-8.1 [M4]** A unit may attack an enemy unit only when the target occupies an adjacent hex and the attacker is eligible to act during its faction's turn.
- **FR-8.2 [M4]** A legal attack must cause attacker and defender to exchange damage in the same combat resolution. Damage must be derived from unit combat stats and unit-type relationships, and damage received by the defender must incorporate the defense bonus of the defender's terrain.
- **FR-8.3 [M4, D2]** Unit-type differences must create meaningful combat outcomes rather than using identical values for all units; siege must receive an explicit advantage when attacking a fortified city defender or city position.
- **FR-8.4 [M4, V3, A5]** Combat must show an animated hit effect and visible damage values or equivalent unambiguous HP-loss feedback for both participants.
- **FR-8.5 [M4]** Any unit reduced to zero HP must be removed after defeat feedback. If only one unit is defeated, the surviving unit must remain on its hex with its reduced HP. If both reach zero HP, both must be removed.
- **FR-8.6 [M4]** Attacks against non-adjacent, allied, concealed, or already removed targets must not execute or alter HP.

## 9. Cities, Ownership, and Capture

- **FR-9.1 [D5]** Cities may begin under player control, AI control, or neutral control, and every city must visibly indicate its current ownership state.
- **FR-9.2 [D5]** Moving a unit onto a neutral or enemy city through a legal move must capture that city for the moving unit's faction. If an enemy unit prevents legal occupation, combat and normal movement legality must be resolved before capture can occur.
- **FR-9.3 [M2, D5]** Capture must stop the city from contributing future income to its former owner and make it contribute future start-of-turn income to its new owner.
- **FR-9.4 [D5, V3, A5]** Capture must immediately replace the city's ownership flag or emblem, update any ownership or territory display, and play a visible capture effect or animation.

## 10. AI Opponent

- **FR-10.1 [D4]** On its turns, the AI must receive city income and spend available gold to recruit legal units rather than remaining permanently at its starting strength.
- **FR-10.2 [D4]** The AI must move units toward actionable objectives, including capturable cities, unexplored expansion routes, defensible terrain, and player forces.
- **FR-10.3 [D4]** The AI must attack adjacent player units when its decision logic selects a legal engagement and must be capable of capturing undefended neutral or player cities.
- **FR-10.4 [D4]** The AI must grow stronger over time when it retains or captures income-producing cities and must continue taking recruitment, movement, capture, or attack actions while legal useful actions exist.
- **FR-10.5 [M1, M4, D4]** AI actions must obey the same terrain movement costs, impassability, river costs, combat rules, recruitment costs, and city-capture rules as player actions.

## 11. End Conditions and Results

- **FR-11.1 [M5]** After any recruitment, movement, combat, capture, removal, or completed turn that can change an end condition, the game must evaluate whether either faction has won.
- **FR-11.2 [M5]** The player must win immediately when the player controls all cities or the AI has no remaining units.
- **FR-11.3 [M5]** The player must lose immediately when the AI controls all cities or the player has no remaining units.
- **FR-11.4 [M5]** Initial setup must give both factions at least one unit and must not begin in a terminal state. Recruitment and reachable map layout must ensure the specified victory and defeat conditions can occur through play.
- **FR-11.5 [M5]** Once an outcome is declared, map input and turn advancement must stop. The result screen must report territory statistics including, at minimum, cities controlled by each faction and each faction's share or count of controlled territory.

## 12. HUD, Feedback, and Presentation

- **FR-12.1 [V1]** During map play, non-overlapping HUD regions must continuously show the player's current gold, the turn number, the active faction, and selected-unit information.
- **FR-12.2 [V1, A4]** The HUD, faction-selection screen, recruitment menu, title screen, and result screen must use styled panels, themed fonts, icons or icon buttons, and authored medieval-war chrome instead of raw default controls.
- **FR-12.3 [V2, A1]** The visual palette and rendering style of hex tiles, units, cities, fog, highlights, HUD, menus, and result screen must form one coherent medieval-war presentation.
- **FR-12.4 [V3]** Selection, legal movement range, movement expenditure, damage, unit defeat, city capture, insufficient funds, fog reveal, and turn change must each have an immediate and unambiguous visual response.
- **FR-12.5 [A5]** Unit movement, combat hits, city capture, fog reveal, and turn transitions must use animations or tweens. The active map must also contain at least one ambient animated element, such as swaying trees, drifting clouds, or pulsing city lights.
- **FR-12.6 [A1-A4]** Primary gameplay objects and interface surfaces must not rely solely on programmatic shapes, solid fills, untextured geometry, or default Godot styling; authored raster, vector, or pixel-art assets must supply visible detail.

## 13. Runtime and Robustness

- **FR-13.1 [BUILD]** The project must be compatible with Godot 4 and launch from `/workspace/game/` with `godot --headless --path /workspace/game --quit-after 5`, exiting with status 0 and no fatal errors.
- **FR-13.2** All controls required to complete the title-to-result loop must be operable through visible in-game input without editor intervention, console commands, or application relaunch.
- **FR-13.3** Repeated selection, invalid clicks, rapid attempts during animations, and transition between turns or screens must not duplicate units, income, attacks, captures, or result screens.

# Acceptance Criteria

- **AC-1 — Complete loop [M5]:** Launching the game shows the title screen. The tester can choose either faction, enter a generated match, take turns against the AI, reach victory or defeat through both city-control and unit-elimination conditions, view a styled result with territory statistics, then rematch or return to title without relaunching.
- **AC-2 — Faction choice [D1]:** The pre-game screen offers at least two named, visually distinct factions and states a mechanical difference that is demonstrably applied during play.
- **AC-3 — Map and terrain [M1, D3, V2, A3]:** A generated map has bordered hexes, at least four cities, and visually authored plains, forests, mountains, and rivers. A movement check demonstrates cheap plains, slower forests, impassable mountains, and an added river-crossing cost; at least one passable terrain grants a combat defense bonus.
- **AC-4 — Unit selection and movement [M1, V1, V3]:** Selecting a unit highlights it, fills the type/HP/movement panel, and highlights only reachable hexes. Choosing one animates tile-by-tile travel and deducts the correct terrain-weighted cost.
- **AC-5 — Economy and recruitment [M2]:** At turn start, controlled cities visibly increase gold. Recruiting infantry, cavalry, or siege at an owned city deducts its listed cost and places the unit legally. An insufficient-funds attempt creates nothing, changes no gold, and shows a clear failure cue.
- **AC-6 — Fog and scouting [M3]:** At match start, tiles beyond player territory and unit vision are concealed. Moving a unit animates the reveal of newly visible hexes. Enemy units and cities outside current vision cannot be seen, selected, or inferred from map markers.
- **AC-7 — Combat [M4]:** An adjacent attack causes both units to exchange stat-based damage, applies the defender tile's terrain bonus, displays hit and damage feedback, removes every zero-HP loser, and leaves any survivor in place with visibly reduced HP.
- **AC-8 — Unit depth [D2, A2]:** Infantry, cavalry, and siege can all be recruited and have visibly different authored military sprites, movement ranges, attack values, costs, and tactical behavior; siege has a city or fortification attack advantage.
- **AC-9 — City capture [D5, V3]:** Moving legally onto a neutral or enemy city changes its flag and territory ownership with an animated cue. On subsequent turns its income goes only to the new owner. At least four cities are capturable.
- **AC-10 — Active AI [D4]:** Across multiple AI turns, the opponent receives and spends income, recruits units, moves toward objectives, attacks legal player targets, and captures an undefended city when it can. Continued city ownership or expansion enables its force to grow.
- **AC-11 — HUD and turn clarity [V1, V3]:** Throughout play, gold, turn number, active faction, and selected unit type/HP/movement remain readable in non-overlapping regions. End Turn produces a clear transition and prevents player input during AI actions.
- **AC-12 — Presentation [A1-A5]:** The game consistently uses authored medieval-war unit, terrain, city, fog, and UI art; default grey controls and placeholder shapes are not the primary presentation. Movement, hits, capture, fog, and turn changes animate, and at least one map element has ambient motion.
- **AC-13 — Stability [BUILD]:** Running `godot --headless --path /workspace/game --quit-after 5` completes with exit status 0 and no fatal error, and invalid or repeated input does not cause duplicated state changes or prevent completing a match.
