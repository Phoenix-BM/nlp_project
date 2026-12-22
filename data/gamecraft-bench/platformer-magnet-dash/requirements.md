# Overview

Magnet Dash is a complete, shippable 2D platformer micro-game for Godot 4. The player controls a magnetized robot through industrial chambers by attracting toward and repelling away from designated metal surfaces. Traversal centers on building, preserving, and redirecting momentum through chained magnetic moves rather than relying on conventional jumping.

The game contains three visually distinct zones. Each zone contains ten traversal levels followed by a boss encounter, for 30 traversal levels and three bosses in total. Levels introduce increasingly complex arrangements of anchors, gaps, shafts, moving elements, collectibles, and magnetic hazards. Bosses require the same magnetic abilities to be used offensively. The complete player flow is title screen, zone selection, level play, level results, zone boss, boss results, and unlocking the next zone.

## Game Purpose

The game shall deliver a short but polished platforming experience built around controlled magnetic chaos. Players must learn when to hold attract, when to release into free flight, and when to repel to launch or redirect the robot. Success comes from reading the environment, chaining moves fluently, avoiding hazards, collecting optional rewards on skill routes, and applying the mechanics offensively during boss fights.

# Functional Requirements

## 1. Runtime and Presentation

- The game shall be implemented as a Godot 4 project that launches successfully from its project directory without fatal errors.
- The game shall present a coherent industrial science-fiction art direction across the robot, environments, bosses, title screen, menus, HUD, magnetic effects, and results screens.
- Gameplay and interface composition shall be readable at 1280x720. The player, metal surfaces, non-metal terrain, hazards, collectibles, bosses, projectiles, and active magnetic effects shall remain visually distinguishable during movement.
- Major visual content shall use authored sprite, tile, illustrated, or equivalent textured assets. Plain solid-color geometry and default Godot widgets shall not be the primary representation of environments, characters, hazards, effects, or interface chrome.
- All interactive menus shall support a consistent selection and confirmation scheme, display the current selection, and provide a route back to the preceding screen where applicable.

## 2. Title Screen and Navigation

- On launch, the game shall show a styled title screen rather than entering gameplay directly.
- The title screen shall display the name **Magnet Dash** and an authored scene of the robot suspended between two magnets.
- Starting the game shall open the zone-select screen.
- The zone-select screen shall show all three zones, the ten traversal levels belonging to each zone, and the boss encounter at the end of each zone.
- The zone-select screen shall show completion progress for each zone, including which levels and boss have been completed. Locked zones and encounters shall be visibly distinct from selectable ones.
- Zone 1 shall be available on a new save. Zones 2 and 3 shall initially be locked. Defeating Zone 1's boss shall unlock Zone 2, and defeating Zone 2's boss shall unlock Zone 3.
- The game shall preserve progression while running so the player can move from title screen through zone selection, levels, bosses, and later zones without restarting the application.

## 3. Player Movement and Magnetic Targeting

- The player shall control a magnetized robot capable of ordinary grounded movement and free flight under momentum. Ordinary movement or jumping alone shall not be sufficient to complete magnetic traversal levels.
- Metal surfaces shall act as magnetic anchors for both attract and repel. Non-metal surfaces shall provide ordinary collision but shall never be selected as magnetic anchors or respond to magnetic abilities.
- Metal anchors shall use a distinct authored material treatment and shall glow or pulse to communicate magnetic interactability. An anchor in usable range or currently targeted shall receive stronger visual emphasis than inactive metal.
- When more than one usable metal anchor is present, magnetic targeting shall select the nearest eligible anchor to the robot. The selected anchor shall update as distances and eligibility change.
- Magnetic abilities shall have a defined usable range. Activating an ability with no eligible anchor in range shall apply no magnetic force and shall provide clear unavailable feedback without corrupting the robot's existing velocity.

## 4. Attract

- Holding the attract input while an eligible anchor is in range shall continuously accelerate the robot toward the nearest anchor.
- Attraction shall become stronger as the robot approaches the anchor, producing a noticeable build-up of speed rather than moving the robot at a fixed speed or teleporting it.
- While attract is active, a visible energy stream, particle trail, or trajectory connection shall extend between the robot and the selected anchor.
- Releasing attract shall stop adding attraction force but shall preserve the robot's current velocity, converting the accumulated pull into ballistic free flight.
- Attract shall support swinging or slingshot movement: the player must be able to release with a velocity that carries the robot across gaps or toward another anchor.

## 5. Repel

- Pressing the repel input while an eligible anchor is in range shall apply an immediate, high-force impulse directly away from the selected anchor.
- Repel strength shall be sufficient to cross designed gaps and ascend designed vertical shafts.
- A repel activation shall produce an authored shockwave or burst effect centered on the interaction and shall clearly show the direction of launch.
- Repel shall not activate from non-metal terrain or from an anchor outside usable range.

## 6. Momentum Chains and Level Traversal

- Level layouts shall require players to chain magnetic actions, including attracting toward an anchor, releasing into free flight, catching another anchor, and repelling from a surface.
- Critical routes shall include gaps, shafts, or obstacles that cannot be cleared through ordinary movement alone; completing them shall require momentum generated by attract, repel, or both.
- The game shall track a momentum chain while the player links magnetic moves without losing traversal flow. Sustained chains shall produce visible speed trails or equivalent authored motion feedback.
- A chain shall end under explicit conditions such as coming to rest, remaining grounded without a magnetic action beyond the chain window, taking damage, or dying.
- Falling outside the playable area or receiving lethal damage shall restart the current encounter from its defined start or latest checkpoint and reset the active momentum chain.
- Reaching the level exit shall stop the timer, record the completion data, and open the level-completion screen.

## 7. Zones and Level Content

- The game shall provide exactly three zones with ten traversal levels in each zone. Levels within a zone shall share a recognizable theme while using meaningfully different layouts, anchor arrangements, hazards, and traversal sequences.
- Each zone shall use distinct authored environment art rather than differing only through labels or color swaps. Backgrounds, terrain tiles, metal surfaces, and thematic set dressing shall visibly identify the current zone.
- Complexity shall escalate across the three zones. Each later zone shall introduce a new level element or new combinations of established hazards and magnetic traversal demands.
- Anchor placement shall vary across levels and include traversal patterns such as horizontal gap crossing, vertical shaft ascent, swings around obstacles, mid-flight anchor changes, and repel redirects.
- Each zone shall culminate in a dedicated boss arena after its tenth traversal level.

## 8. Hazards and Special Level Elements

- The game shall include all four magnetic-theme hazard or level-element types below across its levels:
  - **Electric fields:** visually energized regions that damage the robot on contact.
  - **Crushers:** mechanical obstacles that close or strike when the robot approaches their metal trigger area and damage the robot on contact.
  - **Moving metal platforms:** platforms whose movement changes the location of a usable magnetic anchor over time.
  - **Demagnetized zones:** clearly bounded regions in which attract and repel cannot activate until the robot leaves the region.
- Each hazard type shall have distinct authored visuals and readable active-state feedback. Hazards shall not rely solely on text or a color change to communicate their identity.
- Hazard placement shall interact with magnetic movement, requiring timing, route choice, or velocity control rather than functioning only as decoration.
- Contact with a damaging hazard shall produce visible and audible impact feedback, then apply the game's damage or restart rule. The robot shall not repeatedly take uncontrolled damage every frame while a temporary recovery state is active.
- In a demagnetized zone, attempted magnetic input shall provide unavailable feedback and apply no magnetic force. Existing physical momentum shall continue normally.

## 9. Collectibles and Style

- Traversal levels shall contain optional collectibles represented with authored game art.
- At least one collectible route per level shall require a more skillful attract/repel sequence than the direct completion route, such as preserving high momentum, releasing at a precise point, changing anchors in flight, or using a repel redirect.
- Collectibles shall not all be placed directly on the mandatory or ordinary walking path.
- The game shall track collectibles obtained in the current level and the total available in that level.
- The game shall calculate a style rating for each completed level from observable momentum performance, including the quality or continuity of magnetic chains and the collectibles gathered.
- The style system shall use a defined ordered rating scale displayed consistently in gameplay results. Better sustained chains and more collected items shall never reduce the awarded rating.

## 10. Boss Encounters

- The game shall contain one boss at the end of each zone, for three boss encounters total. Every boss fight shall take place in a dedicated arena containing usable metal anchors.
- All three bosses shall require magnetic mechanics to deal damage or expose a vulnerable state. A boss shall not be defeatable solely through ordinary contact attacks or passive survival.
- Boss mechanics shall include one or both of the following offensive magnetic interactions:
  - Projectiles that can be redirected into the boss or another required target by using repel.
  - Metal armor or shield plates that can be pulled away by holding attract, exposing the boss to damage.
- Each offensive interaction shall clearly signal when a projectile, plate, or shield is magnetically responsive and shall provide authored impact feedback when the interaction succeeds.
- The gameplay HUD shall display the boss's remaining health throughout a boss fight.
- Boss attacks, vulnerable states, damage events, and defeat shall have distinct animation, energy, hit, or impact feedback.
- Defeating a boss shall stop the encounter, record completion, show results, and unlock the next zone when one exists. Defeating the Zone 3 boss shall mark the game's final progression as complete.

## 11. HUD, Feedback, and Results

- During traversal levels, the HUD shall show the current level identifier, elapsed time, and collectible count. It shall not obscure the robot or critical traversal space at 1280x720.
- During boss fights, the HUD shall additionally show a styled boss name and health bar.
- Magnetic feedback shall be state-specific: attract shall show a continuous connection or energy stream, repel shall show an explosive shockwave, sustained momentum chains shall show speed trails, and in-range metal shall pulse or glow.
- Level and boss completion shall open a styled results screen that shows completion time, collectibles gathered versus available, and the awarded style rating.
- The results screen shall provide a clear way to continue to the next available encounter and a way to return to zone selection.
- UI panels, buttons, progress indicators, rating displays, and health bars shall use themed visual chrome consistent with the industrial science-fiction art direction rather than raw default controls.

# Acceptance Criteria

- **AC-01 — Launch:** Running `godot --headless --path /workspace/game --quit-after 5` exits with code 0 and reports no fatal project errors.
- **AC-02 — Opening flow:** A fresh launch displays the Magnet Dash title screen with the robot suspended between two magnets; selecting Start opens the styled zone-select screen.
- **AC-03 — Content inventory:** Zone select exposes three zones, each containing ten distinct traversal levels followed by one boss encounter. Zone progress and locked states are visible.
- **AC-04 — Attraction:** In a level, holding attract near multiple metal anchors selects the nearest eligible anchor, visibly connects robot and anchor, and accelerates the robot toward it with increasing strength as distance closes. Releasing preserves velocity and produces free flight.
- **AC-05 — Repulsion:** Pressing repel near a metal anchor produces a visible shockwave and an immediate launch directly away from that anchor with enough force to clear a designed gap or shaft.
- **AC-06 — Material rules:** Metal anchors are visually distinct, glow or pulse, and respond to both abilities. Non-metal terrain never becomes a target or applies magnetic force.
- **AC-07 — Required chaining:** Representative levels in every zone contain routes that cannot be completed by basic movement alone and require linked attract, release, anchor catch, or repel actions. A successful chain produces visible motion feedback.
- **AC-08 — Hazards:** Playable content demonstrates electric fields, proximity-activated crushers, moving magnetic platforms, and demagnetized zones. Each has distinct art, readable behavior, and a functional gameplay consequence.
- **AC-09 — Zone differentiation:** The three zones can be identified from their authored environment art without reading their names, and later zones introduce new elements or more complex combinations rather than repeating the same layouts.
- **AC-10 — Collectibles and style:** Each traversal level contains optional collectibles on skill-dependent routes. Completion reports collected versus available items and a style rating that responds positively to stronger momentum chains and more collectibles.
- **AC-11 — Boss count and mechanics:** Three boss encounters are accessible through progression, use arenas with metal anchors, and each requires projectile deflection with repel or armor removal with attract to win. Boss health is visible during combat.
- **AC-12 — Progression:** Completing a traversal level records its result. Defeating the Zone 1 boss unlocks Zone 2; defeating the Zone 2 boss unlocks Zone 3; all transitions work without restarting the game.
- **AC-13 — Completion information:** Every completed level and boss produces a styled screen showing time, collectibles, and style rating, with working controls to continue or return to zone select.
- **AC-14 — Feedback:** Attract energy streams, repel shockwaves, momentum speed trails, in-range metal pulses, hazard impacts, and boss-hit effects are visibly distinct during play.
- **AC-15 — Visual quality:** At 1280x720, player, terrain types, hazards, collectibles, magnetic effects, and boss attacks remain clearly readable. Title, environments, characters, effects, HUD, and results primarily use coherent authored or textured art rather than default widgets and untextured programmatic shapes.
