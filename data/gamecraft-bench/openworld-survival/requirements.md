# Overview

Open-World Survival is a polished 2D wilderness survival micro-game built in Godot 4. The player begins alone, explores a large map, gathers wood, stone, and food, crafts tools and structures, and prepares for increasingly dangerous nighttime conditions. The complete playable loop is: **Title Screen → Explore → Gather → Craft → Place Structures → Survive Night → Reach a New Day**.

The game shall present an earthy, raw, illustrated or pixel-art visual identity across the environment, characters, resources, structures, and interface. It shall look and behave like a shippable vertical slice rather than a prototype: no default Godot-grey interface, placeholder primitives, naked widgets, flat-color terrain, or abrupt major transitions.

## Game Purpose

The game shall create a short, understandable survival challenge centered on self-reliance under time pressure. Finite daylight and continuously draining survival needs shall force the player to choose between immediate food, longer-term crafting, exploration, and fortification. The minimum success condition is to remain alive through one complete day-night cycle and reach the following day without restarting the application.

# Functional Requirements

## 1. Application and Game Flow

- **FR-1.1** The deliverable shall be a Godot 4 project that launches successfully from `/workspace/game/` using `godot --headless --path /workspace/game --quit-after 5`, exits with code 0, and produces no fatal errors.
- **FR-1.2** On launch, the game shall display a styled title screen containing the game name, a clearly identifiable Play control, and an authored wilderness backdrop such as a forest, campsite, or mountain vista.
- **FR-1.3** Activating Play shall transition into the playable wilderness using a fade, slide, wipe, or equivalent authored transition rather than an instantaneous cut.
- **FR-1.4** A single uninterrupted session shall support the entire loop from the title screen through exploration, gathering, crafting, structure placement, nighttime survival, and arrival of the next day.
- **FR-1.5** The game shall communicate successful completion when the player survives a full day-night cycle and the new day begins. This feedback may appear in the play scene and shall not require an application restart.

## 2. Player Movement and Camera

- **FR-2.1** The player shall spawn at a traversable position in the wilderness after Play is activated.
- **FR-2.2** The player shall move freely in eight directions: up, down, left, right, and the four diagonals.
- **FR-2.3** Movement shall be constrained by intentional world boundaries and impassable terrain or props; the player shall not leave the playable map or become trapped by the initial spawn arrangement.
- **FR-2.4** The map and camera shall provide a space larger than one 1280×720 viewport so that exploration between biome areas is required.
- **FR-2.5** The player avatar shall be recognizable as a character and use authored idle and walking animation. Movement direction or animation state shall visibly respond to player input.
- **FR-2.6** Any critical survival movement penalty shall reduce movement speed visibly while preserving player control and the ability to seek recovery.

## 3. Wilderness and Biomes

- **FR-3.1** The traversable world shall contain at least three visually distinct, connected biomes: grassy plains, dense forest, and either rocky terrain or water-associated terrain.
- **FR-3.2** Each biome shall have authored terrain texture or surface detail, biome-specific props, and a distinguishable palette. Differences shall be visible during normal play at 1280×720 and shall not rely only on labels or simple color swaps.
- **FR-3.3** Transitions between biome terrain shall be visually integrated with edge tiles, blended textures, natural props, or equivalent artwork rather than hard rectangular color boundaries.
- **FR-3.4** Resources shall be distributed across different biomes or map areas so that exploration is meaningful and all required crafting materials are obtainable.
- **FR-3.5** All required resource nodes and important routes shall remain reachable through valid traversable paths.

## 4. Resource Gathering and Inventory

- **FR-4.1** The world shall contain at least three mechanically distinct resource node types: trees yielding wood, stone outcrops yielding stone, and berry bushes yielding food.
- **FR-4.2** Trees, stone outcrops, and berry bushes shall use different authored sprites or illustrated assets and shall be identifiable without reading a text label.
- **FR-4.3** When the player is within interaction range of a resource, the game shall expose a clear interaction cue identifying the available action and its input.
- **FR-4.4** Pressing the interact input, or clicking the node if mouse interaction is supported, while in valid range shall gather that resource. Input outside the valid range shall not gather it.
- **FR-4.5** A successful gather shall immediately increase the corresponding inventory count and visibly alter, deplete, or remove the gathered node.
- **FR-4.6** Every successful gather shall show authored feedback such as a short animation, particles, floating item/count feedback, and/or a pickup notification. Inventory changes shall be visible immediately.
- **FR-4.7** Wood, stone, and food shall have separate inventory counts. Inventory values shall never become negative.
- **FR-4.8** The three gathered material types shall contribute to different gameplay uses or recipe requirements; they shall not be interchangeable cosmetic variants.
- **FR-4.9** The world shall initially contain enough accessible resources to craft the items needed for the minimum survival loop.

## 5. Survival Systems

- **FR-5.1** The HUD shall continuously display health and at least one draining survival metric selected from hunger, thirst, or temperature. If multiple survival metrics are implemented, each shall have its own labeled status bar.
- **FR-5.2** Each implemented survival metric shall drain automatically over time during active gameplay. Values shall be clamped to their displayed minimum and maximum.
- **FR-5.3** A clearly visible critical threshold shall exist for every draining metric. Crossing it shall cause at least one observable penalty, such as periodic health loss, slower movement, a warning vignette, or another visible damage effect.
- **FR-5.4** The player shall have an active way to restore or counter every required draining metric. Food gathered from bushes shall be consumable to restore hunger if hunger is used; campfire warmth shall restore or slow temperature loss if temperature is used; equivalent crafted-item recovery is acceptable for another selected metric.
- **FR-5.5** A recovery action shall update its status bar immediately and show clear visual or textual confirmation.
- **FR-5.6** Night shall create greater survival pressure than day by accelerating at least one survival drain, reducing environmental protection, or applying another clearly communicated nighttime danger.
- **FR-5.7** The survival model shall remain recoverable when a metric first becomes critical: the player shall retain a finite opportunity to consume food, reach a campfire, or enter shelter before health is exhausted.
- **FR-5.8** If health reaches zero, the game shall enter an unambiguous failure state and offer a working way to retry or return to the title screen.

## 6. Crafting

- **FR-6.1** The player shall be able to open and close a themed crafting panel during play using a discoverable control.
- **FR-6.2** The crafting panel shall list at least three recipes: Campfire, Shelter, and Axe or another gathering/combat tool.
- **FR-6.3** Each recipe shall display its item name, authored icon, required material types and quantities, and whether the current inventory can afford it.
- **FR-6.4** Affordable and unaffordable recipes shall have visually distinct states. Attempting an unaffordable recipe shall not deduct materials and shall provide clear feedback identifying insufficient resources.
- **FR-6.5** Selecting and confirming an affordable recipe shall deduct exactly its displayed material costs and produce the selected item.
- **FR-6.6** Crafting success shall be communicated with a styled textual or visual confirmation and an immediate update to inventory or placeable-item state.
- **FR-6.7** The three recipes shall have different material requirements and functionally different results:
  - Campfire shall provide visible light and warmth or nighttime safety.
  - Shelter shall provide healing or protection from environmental damage.
  - Axe/tool shall measurably improve gathering efficiency or combat capability.
- **FR-6.8** The tool benefit shall be observable, for example by reducing interactions required to deplete applicable nodes, shortening gathering time, or increasing material yield.

## 7. Structure Placement and Persistence

- **FR-7.1** A crafted Campfire and a crafted Shelter shall each become available for placement in the world; crafting a structure shall not silently place it at an arbitrary location.
- **FR-7.2** Entering placement mode shall show an authored preview at the intended location. The preview shall clearly distinguish valid from invalid placement.
- **FR-7.3** Placement shall be rejected where the structure would overlap blocked terrain, an existing structure, a resource node, or an inaccessible world boundary. Invalid confirmation shall not consume the crafted structure.
- **FR-7.4** Confirming a valid placement shall create the selected structure at the previewed location and consume one corresponding crafted structure from the player's possession.
- **FR-7.5** The player shall be able to cancel placement without losing the crafted structure.
- **FR-7.6** Placed structures shall persist at their placed locations for the remainder of the current run, including across day-night transitions.
- **FR-7.7** A placed Campfire shall use a detailed authored sprite with animated flame or equivalent motion, emit visibly localized light, and create a clearly perceivable warmth/safe radius. While the player is within that radius, temperature drain shall slow or reverse, or nighttime environmental damage shall be prevented.
- **FR-7.8** A placed Shelter shall use a distinct detailed authored sprite and define a perceivable protected area. While the player is inside that area, health shall restore over time or environmental damage shall be blocked.
- **FR-7.9** Campfire and Shelter benefits shall only apply while the player is within their respective effective areas and shall cease when the player leaves.

## 8. Day-Night Cycle

- **FR-8.1** World time shall advance automatically without player input and shall expose a continuously understandable time-of-day indicator and day number.
- **FR-8.2** Daytime shall be bright enough for normal exploration and represent the safer preparation period.
- **FR-8.3** The transition into and out of night shall animate gradually through lighting, tint, overlay opacity, or equivalent visual interpolation; it shall not change in a single frame.
- **FR-8.4** At night, ambient illumination shall be visibly darker and the player's unaided visibility radius shall be smaller than during day.
- **FR-8.5** A nearby Campfire shall visibly illuminate an area beyond the player's unaided nighttime visibility and provide its survival benefit within that area.
- **FR-8.6** Night shall have at least one mechanical effect beyond appearance, as specified in FR-5.6.
- **FR-8.7** After night ends, daylight shall return, the day counter shall advance, and the game shall recognize that the player survived the complete cycle.

## 9. HUD, Controls, and Feedback

- **FR-9.1** At 1280×720, the gameplay HUD shall show, in stable non-overlapping regions: health; all implemented survival bars; wood, stone, and food counts; crafted/placeable item counts or selection; and day/time information.
- **FR-9.2** Status bars shall use labels or recognizable authored icons and visually distinguish normal, low, and critical states.
- **FR-9.3** Essential controls for movement, interaction, crafting, consumption, and placement shall be taught through a compact instruction panel, contextual prompts, or both.
- **FR-9.4** Contextual prompts shall not obscure the player, status bars, inventory, crafting choices, or placement preview.
- **FR-9.5** Gathering, consuming, crafting, placement, critical survival status, damage, healing, and cycle completion shall each provide immediate visible feedback.
- **FR-9.6** Panels and notifications shall use themed frames, typography, icons, and controls consistent with the wilderness art direction; default Godot widget styling shall not remain visible.
- **FR-9.7** Opening and closing panels, status changes, gathering reactions, crafting confirmation, damage/healing feedback, and placement confirmation shall use multi-frame animation or tweening rather than single-frame snapping.

## 10. Presentation and Art Direction

- **FR-10.1** The title screen, world, player, resources, crafting panel, HUD, and structures shall share a coherent earthy survival palette and compatible illustrated or pixel-art rendering style.
- **FR-10.2** Terrain shall contain authored texture and variation such as grass tufts, soil detail, canopy variation, stones, shoreline detail, or comparable environmental dressing. Large playable areas shall not appear as uniform solid fills.
- **FR-10.3** The player, trees, stone outcrops, berry bushes, Campfire, and Shelter shall be represented by real authored game sprites or illustrated assets, not boxes, circles, untextured geometry, or other placeholder primitives.
- **FR-10.4** Visual effects, placement indicators, and status presentation shall be styled as part of the same art direction rather than relying solely on raw geometric shapes or plain text.
- **FR-10.5** The final composition shall remain readable at 1280×720: biome boundaries, resource silhouettes, the player, placement validity, nighttime visibility, and structure light/protection areas shall be visually distinguishable.

# Acceptance Criteria

- **AC-BUILD (BUILD):** Running `godot --headless --path /workspace/game --quit-after 5` completes with exit code 0 and no fatal error.
- **AC-M1 (Resource gathering):** From gameplay, approach each of a tree, stone outcrop, and berry bush and interact. Each node visibly reacts or disappears, the correct wood/stone/food count increases immediately, and authored action feedback is shown.
- **AC-M2 (Crafting):** Open the crafting panel, observe affordability and material requirements, then craft at least two recipes with different costs. Exact materials are deducted and each produced item appears in inventory/placeable state. An unaffordable attempt consumes nothing and reports the shortage.
- **AC-M3 (Survival pressure):** Observe at least one labeled status bar drain without input. At critical level, a visible gameplay penalty occurs. Use food, Campfire proximity, or another specified crafted item to restore or counter the metric and observe the bar/penalty respond.
- **AC-D1 (Biomes and traversal):** During one run, freely move in all eight directions from grassy plains into dense forest and rocky or water-associated terrain. At 1280×720, each area has distinct authored ground, props, palette, and integrated boundaries.
- **AC-D2 (Resource depth):** Verify three differently illustrated resource types in different areas; gather three different materials and use those material types in differing recipe requirements or gameplay functions.
- **AC-D3 (Recipe depth):** Craft Campfire, Shelter, and Axe/tool. Verify Campfire warmth/light, Shelter healing/protection, and a measurable tool efficiency/combat benefit.
- **AC-D4 (Day-night cycle):** Without advancing time manually, observe a gradual transition from bright day to visibly darker night with reduced visibility and increased survival danger, followed by a gradual return to day.
- **AC-D5 (Placed structures):** Place both Campfire and Shelter using valid/invalid previews. Confirm both remain in place through the cycle; Campfire emits light and provides its local survival benefit, while Shelter provides healing or protection only within its area.
- **AC-V1 (HUD):** At 1280×720, health, all survival metrics, wood/stone/food inventory, crafted/placeable state, and day/time remain simultaneously readable in non-overlapping themed UI regions.
- **AC-V2 (Action feedback):** Gathering visibly affects its node and inventory, crafting visibly confirms success and updates materials/item state, and placement, consumption, damage, and healing each produce immediate readable feedback.
- **AC-V3 (Connected loop):** In one application session, activate Play, explore, gather required resources, craft the needed items, place Campfire and Shelter, survive the night, and reach the next day with no missing or broken transition.
- **AC-A1 (Coherent direction):** Screenshots of the title, gameplay, crafting, and placed structures share an earthy wilderness palette and authored art style; no default-grey controls, mismatched packs, bright placeholder colors, or raw ColorRect-based presentation are visible.
- **AC-A2 (Environment finish):** Terrain contains surface detail and variation, all three biomes read as real places, and biome boundaries use blended or authored transition art rather than flat rectangles or hard color edges.
- **AC-A3 (Sprite finish):** The avatar is recognizable and visibly animates between idle/walk states; trees, rocks, bushes, Campfire, and Shelter are distinct detailed sprites rather than programmatic primitives.
- **AC-A4 (UI and motion polish):** The title screen, crafting panel, HUD, gathering feedback, day-night transitions, and placement flow use custom styling and multi-frame animation/tweening. Major scene changes are faded, slid, or wiped, with no naked default widgets or hard cuts.
