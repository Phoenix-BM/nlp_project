# Overview

Open-World Sky Islands is a complete, polished Godot 4 micro-game set in an endless bright sky. The player travels among floating islands by jumping and gliding, explores hazardous mini-dungeons, gathers wind crystals, buys traversal abilities, and defeats guardian bosses to reveal progressively harder island clusters. The playable content must form one continuous progression from the title screen through the forest, crystal, and volcanic regions without requiring an application restart.

The game shall run as a Godot 4 project at `/workspace/game/` and launch successfully with `godot --headless --path /workspace/game --quit-after 5`, exiting with code 0 and no fatal errors.

## Game Purpose

The game shall deliver a fantasy of weightless freedom balanced by traversal risk. Players should be able to see enticing destinations, leap from island edges, manage finite glide stamina, use visible wind currents to stay aloft, and recover from missed flights at their last safe island. Exploration and dungeon completion shall provide wind crystals, while crystal-funded abilities and boss victories shall open new routes and regions.

# Functional Requirements

## Game Flow and World Progression

- **FR-01 — Title flow:** On launch, the game shall show a title screen before gameplay. It shall display the game name over a non-default illustrated or rendered scene containing a bright sky, clouds, and distant floating islands. An interactive Play control shaped or styled as a wind crystal shall begin the game and transition to the central hub island.
- **FR-02 — Continuous session:** From the title screen onward, the player shall be able to visit the hub, travel to clusters, complete dungeons, fight bosses, unlock subsequent clusters, and use acquired abilities without restarting the application.
- **FR-03 — Hub:** Gameplay shall begin on a central island with readable paths to launch points. Distant islands shall be visible from the hub; locked clusters shall be visibly obscured by mist or an equivalent themed barrier.
- **FR-04 — Clusters:** The world shall contain at least three island clusters: forest, crystal, and volcanic. Each cluster shall contain multiple explorable islands and have a visually distinct environment, palette, surface treatment, dungeon identity, and hazards consistent with its theme.
- **FR-05 — Difficulty progression:** Later clusters shall be harder than earlier clusters through longer required glide distances, tougher enemies, and more complex dungeon layouts or hazard combinations. The intended order shall be made readable through locks, mist, routes, or guidance.
- **FR-06 — Cluster unlocking:** A larger island in each gated stage of progression shall host a boss guardian. Defeating the relevant boss shall remove the lock on the next cluster and play a visible, animated unlock effect such as clearing mist, revealing islands, or opening a route.
- **FR-07 — State retention:** During a play session, collected/spent crystal totals, unlocked abilities, completed dungeons, defeated bosses, revealed clusters, collected lore, and the latest safe respawn island shall remain consistent across travel and scene transitions.

## Player Movement, Gliding, and Recovery

- **FR-08 — Ground movement:** The player shall be controllable on islands and dungeon surfaces and shall be able to jump from the ground or an island edge.
- **FR-09 — Glide:** While airborne, the player shall be able to deploy wings and glide. Gliding shall visibly change the recognizable player character into a glide pose or multi-frame animation and shall provide controlled aerial travel rather than normal falling.
- **FR-10 — Stamina:** A visible stamina bar shall decrease continuously while the player glides. When stamina is exhausted, sustained gliding shall cease or lose its lift benefit. Landing on any valid surface shall restore glide stamina to full.
- **FR-11 — Wind currents:** The world shall include wind currents represented by visible animated particle streams. Entering a current while airborne shall boost the player's altitude and provide animated audiovisual or visual feedback; currents shall materially extend reachable glide routes.
- **FR-12 — Void recovery:** If the player falls below all playable islands, the fall shall resolve as failure and respawn the player at the most recently landed-on safe island or checkpoint. The recovery shall use a brief transition and place the player on stable ground, not in an immediate repeat fall.
- **FR-13 — Traversal readability:** Reachable landing areas, launch points, currents, and ability-gated routes shall be visually distinguishable so the player can plan a flight before committing to it.

## Wind Crystals and Abilities

- **FR-14 — Crystal rewards:** Wind crystals shall be collectible objects and shall function as both a progression power source and spendable currency. At minimum, each mini-dungeon shall end with a wind crystal reward that can be reached only after navigating that dungeon's challenges.
- **FR-15 — Crystal feedback:** Collecting a crystal shall play a smooth multi-frame animation or tween and immediately update the player's crystal total. The total shall not increase more than once for the same non-respawning reward.
- **FR-16 — Persistent counter:** A styled, themed crystal counter shall remain visible throughout normal exploration, dungeons, and boss encounters.
- **FR-17 — Ability purchase:** The game shall provide a clearly interactive ability-unlock interface or world object where the player can spend the displayed crystal currency. A purchase shall be prevented when the balance is insufficient; a successful purchase shall deduct its stated cost, mark the ability unlocked, and play visible activation feedback.
- **FR-18 — Three abilities:** At least the following three abilities shall be separately unlockable and usable after purchase:
  - **Dash:** produces a brief directed burst of player movement.
  - **Double-jump:** permits one additional jump before the next landing.
  - **Updraft creation:** creates a temporary local updraft that visibly lifts the player or provides altitude for gliding.
- **FR-19 — Ability gating:** Hidden platforms or routes to otherwise unreachable islands shall require one or more unlocked abilities. Each unlocked ability shall have at least one meaningful traversal use, and ability activation shall be smoothly animated rather than represented by a single-frame state change.

## Mini-Dungeons, Hazards, and Enemies

- **FR-20 — Dungeon content:** At least three distinct mini-dungeons shall be present, with at least one dungeon identity associated with each of the forest, crystal, and volcanic clusters. Each shall include a platforming route, enemies, hazards, and a wind crystal reward at its end.
- **FR-21 — Distinct layouts:** The three dungeon types shall use different layouts and visual treatments rather than recoloring one identical route. Complexity shall increase across cluster progression through longer sequences, tighter timing, combined hazards, stronger enemies, or additional ability use.
- **FR-22 — Required hazard set:** Across the dungeons, the playable hazard set shall include fire jets, moving platforms, and spike traps. Hazards shall obstruct progress and impose a clear consequence on contact or failure, such as damage, knockback, or checkpoint respawn.
- **FR-23 — Hazard behavior:** Fire jets shall visibly telegraph and cycle between safe and dangerous states; moving platforms shall transport the player along a repeatable path; spike traps shall have a visually identifiable danger area. Active hazards and moving platforms shall animate continuously and smoothly.
- **FR-24 — Enemies:** Dungeon enemies shall have recognizable, themed visuals and active behavior that threatens or obstructs the player. Enemy toughness or encounter complexity shall increase in later clusters.
- **FR-25 — Completion feedback:** Reaching and collecting a dungeon's final crystal shall visibly communicate completion and update progression state, while leaving the player able to return to exploration.

## Boss Guardians

- **FR-26 — Boss encounters:** Boss guardians shall be visually larger and distinct from normal enemies and shall occur on larger islands associated with progression gates.
- **FR-27 — Health and attacks:** During an active boss encounter, a styled boss health bar shall be visible. Each boss shall use a repeatable pattern containing distinct attacks that the player can learn and dodge.
- **FR-28 — Telegraphs:** Every damaging boss attack shall provide a visible telegraph before its damaging phase. Telegraph, attack, hit, and recovery phases shall use smooth multi-frame animation or tweening rather than instant state changes.
- **FR-29 — Defeat outcome:** Player actions shall be able to reduce boss health to zero. Defeat shall stop the boss threat, provide clear feedback, record the victory, and trigger the corresponding animated cluster unlock.

## Exploration Content

- **FR-30 — NPC hints:** At least some non-dungeon island areas shall contain recognizable NPCs. Interacting with an NPC shall present a readable hint about traversal, secrets, abilities, dungeons, bosses, or progression.
- **FR-31 — Secrets:** At least some islands shall contain hidden platforms or secret routes, including content that becomes reachable through purchased abilities. Discovery shall yield a concrete exploration reward such as crystals, lore, or access to a shortcut.
- **FR-32 — Lore:** Collectible lore items shall exist outside the critical dungeon path. Collecting one shall provide visible feedback and display or make available readable world lore.
- **FR-33 — Populated world:** Each cluster shall include meaningful content beyond its mandatory dungeon and boss route, using NPCs, secrets, lore, optional crystals, or platforming discoveries so its islands are not empty traversal spaces.

## Interface, Feedback, and Presentation

- **FR-34 — HUD:** The gameplay HUD shall show glide stamina and crystal count at all times during ordinary player control. Contextual boss health, interaction prompts, purchase costs, ability status, and progression messages shall appear when relevant without obscuring critical play space.
- **FR-35 — Visual coherence:** Islands, sky, player, enemies, bosses, crystals, particle effects, and UI shall share one stylized, bright, airy visual language. The game shall not use clashing photorealistic assets, raw unthemed primitives for visible characters, plain single-color island fills, or unstyled default Godot controls as primary presentation.
- **FR-36 — Asset readability:** Islands shall use textured or illustrated surfaces; the player shall be a recognizable character; enemies and bosses shall be visually distinguishable; crystals shall read as collectibles; and UI controls and meters shall use themed frames, icons, typography, and states.
- **FR-37 — Required animation:** Gliding, wind-current boosts, dungeon hazards, crystal collection, boss attacks, ability activation, and cluster unlocking shall each use smooth multi-frame sprite animation, particles, or tweening. These events shall not snap between their initial and final visual state in one frame.
- **FR-38 — Transitions:** Title-to-gameplay, respawn, dungeon entry/exit where scene changes occur, and region transitions shall use a brief fade or equivalent smooth transition rather than a hard cut.
- **FR-39 — Visible state changes:** Every step of the core loop—glide to an island, enter a dungeon, pass hazards, collect a crystal, unlock an ability, use it to reach new content, defeat a boss, and reveal a cluster—shall produce an observable visual or HUD state change.

# Acceptance Criteria

- **AC-01 [BUILD]:** Running `godot --headless --path /workspace/game --quit-after 5` launches the project, exits with status 0, and reports no fatal errors.
- **AC-02 [A1, V2]:** A fresh launch shows the styled sky-island title screen. Activating its wind-crystal-styled Play control fades into the central hub rather than launching directly into gameplay.
- **AC-03 [M1]:** From an island edge, the player can jump and deploy animated wings. The visible stamina meter drains while gliding, exhaustion removes sustained glide capability, and landing on a valid surface refills the meter.
- **AC-04 [M1]:** Flying into a visible particle-stream wind current raises the player's altitude with animated feedback. Falling into the void produces a transitioned respawn on the last safe island.
- **AC-05 [M2, D3]:** At least three visually and structurally distinct dungeons can be completed. Collectively they contain fire jets, moving platforms, spike traps, enemies, platforming, and an end crystal; their complexity increases from forest to crystal to volcanic content.
- **AC-06 [D2]:** A crystal counter remains visible during exploration, dungeons, and boss fights. Collected crystals can be spent through a readable unlock interaction on dash, double-jump, and updraft creation, with correct cost deduction and insufficient-funds handling.
- **AC-07 [D2, V1]:** Each of the three purchased abilities works as specified and provides access to at least one route, hidden platform, or island that could not otherwise be reached. Ability use and the resulting progression are visibly communicated.
- **AC-08 [M3]:** A guardian encounter presents a visible boss health bar, at least one learnable repeating attack pattern, and advance telegraphs for damaging attacks. Reducing health to zero defeats the boss and visibly unlocks the next cluster.
- **AC-09 [D1]:** The playable world contains forest, crystal, and volcanic clusters, each with multiple islands and unmistakably distinct visuals. Later clusters require longer glides and present tougher enemies and more complex challenges.
- **AC-10 [D4]:** Exploration outside mandatory dungeon rooms reveals interactive hint-giving NPCs, collectible lore, and secret or ability-gated platforms with concrete rewards; islands are not empty aside from critical-path encounters.
- **AC-11 [V1]:** In one connected play sequence, the player can glide to an island, enter a dungeon, navigate its hazards, collect its crystal, spend crystals on an ability, and use that ability to reach new content. Each step changes the scene, animation, HUD, inventory, or world state visibly.
- **AC-12 [V2]:** In one application session, the player can progress from title screen to hub, reach a cluster, complete exploration and dungeon content, defeat its boss, unlock the next cluster, and repeat progression using newly acquired abilities.
- **AC-13 [A2, A3]:** Visual inspection shows a coherent bright, airy art direction across all clusters, characters, enemies, collectibles, effects, and UI. Islands have textured or illustrated surfaces, characters are recognizable and distinct, and primary controls/meters are custom styled rather than default placeholders.
- **AC-14 [A4]:** Gliding, current boosts, hazards, crystal pickup, boss attacks, ability activation, and cluster reveal visibly animate over multiple frames; relevant scene changes and respawns fade smoothly with no hard cuts.
- **AC-15 [FR-07]:** After ordinary scene travel, the game retains currency balance, purchased abilities, completed rewards, boss victories, revealed clusters, lore collection, and the latest safe respawn location without duplicating one-time rewards.
