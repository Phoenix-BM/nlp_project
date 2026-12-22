# Overview

Idle Factory Planet is a complete, polished Godot 4 micro-game built at `/workspace/game/`. It combines grid-based factory construction, continuous idle production, research-driven expansion, finite planetary resources, and repeatable prestige progression. The player builds a visible industrial network on a planet, identifies and improves production bottlenecks, exhausts the planet's ore, and moves to richer planets while retaining technological progress and gaining permanent production bonuses.

The game must present a coherent industrial science-fiction style across its title screen, planet surface, machines, conveyors, resources, panels, counters, buttons, and tech tree. It must be playable as one uninterrupted experience from title screen through at least one prestige and the start of the next planet.

## Game Purpose

The player's goal is to turn finite planetary ore into credits as efficiently as possible. To do so, the player places and connects machines in the hierarchy **Miner → Smelter → Fabricator → Seller**, spends earned credits on research and factory expansion, and optimizes the layout to increase end-to-end throughput. Depleting a planet enables the player to prestige: the factory grid resets on a fresh, more resource-rich planet, research remains unlocked, and a displayed permanent multiplier makes subsequent production faster and capable of reaching larger values.

# Functional Requirements

## 1. Application and Game States

- The deliverable shall be a Godot 4 project located at `/workspace/game/` and shall launch without fatal errors.
- The game shall contain, at minimum, these reachable states: **Title Screen**, **Active Planet**, **Research View**, **Planet Depleted / Prestige Prompt**, and **Prestige Transition**.
- The player shall be able to travel through the complete loop—title screen, active planet, machine placement, connected production, research, depletion, prestige, and a new active planet—without closing or restarting the application.
- Opening and closing the Research View shall preserve the current planet, grid, inventories, credits, ore remaining, and production state.
- Scene or major-state changes, including Title Screen to Active Planet and prestige to the new planet, shall use a brief visible fade or comparable multi-frame transition rather than a hard cut.

## 2. Title Screen

- On launch, the game shall show the Title Screen rather than entering gameplay directly.
- The Title Screen shall display the name **Idle Factory Planet** in an industrial or stencil-styled type treatment.
- It shall show an illustrated or textured planet with small factories and conveyor imagery; a plain solid-color or default Godot background is not acceptable.
- It shall provide a clearly identifiable, interactive Play button shaped or decorated as a gear.
- Activating Play shall transition to the Active Planet state.

## 3. Planet Surface and Player Interface

- The Active Planet shall show a top-down, tile-based build grid on an illustrated or textured planetary surface. Buildable tile boundaries shall be visually identifiable.
- The interface shall continuously show at least: current credits, remaining planetary ore via a depletion meter, current permanent production multiplier, and throughput rates for ore, metal, parts, and credits.
- Large resource and cost values shall use readable suffixes, including **K**, **M**, and **B**, once their corresponding magnitude is reached. Animated counters shall visibly tick or tween toward updated values rather than snapping in a single frame.
- The interface shall provide access to a themed machine panel and the Research View. Panels, counters, buttons, meters, tooltips or labels, and tech nodes shall use styled industrial/sci-fi visuals rather than raw Godot default styling.
- Machine and research entries shall display enough information to make a purchase decision: name, function or effect, current cost, and whether the entry is available, unaffordable, locked, purchased, or otherwise unavailable.

## 4. Machine Placement and Factory Layout

- The machine panel shall contain four base machine types: **Miner**, **Smelter**, **Fabricator**, and **Seller**.
- The player shall be able to drag a machine from the panel and drop it onto an unoccupied buildable grid tile. A successful placement shall deduct the displayed credit cost and leave the machine visibly occupying that tile.
- A placement shall be rejected without changing credits or grid state when the destination is outside the buildable grid, occupied, locked, or the player cannot afford the displayed cost. The interface shall visibly indicate invalid placement.
- Each machine type shall have a distinct, recognizable industrial sprite or illustration and a distinct function; machines may not be represented solely by unthemed solid-color primitives.
- Placed machines shall remain visible and shall show continuous operating feedback while active, such as rotation, pulsing components, moving parts, or particles. A starved or blocked machine shall be visually distinguishable from an actively producing machine.
- Factory layout shall affect efficiency. Resource transfer shall depend on valid machine sequence and conveyor connectivity, so disconnected, reversed, starved, or bottlenecked layouts shall yield less end-product throughput than a valid, balanced chain.

## 5. Conveyors and Production Chains

- The player shall be able to establish visible conveyor connections between machines on the grid.
- A valid base production chain shall follow **Miner → Smelter → Fabricator → Seller**. A machine shall consume only the resource required by its function and shall not independently generate a downstream resource when its required input is unavailable.
- Conveyors shall visibly communicate their direction and shall animate resource items or comparable flow markers traveling from the output machine toward the input machine.
- Resources shall be transformed as follows:
  - A Miner extracts ore from the planet while planetary ore remains.
  - A supplied Smelter consumes ore and produces metal.
  - A supplied Fabricator consumes metal and produces parts.
  - A supplied Seller consumes parts and adds credits.
- Production and transfer shall continue automatically over time without repeated player input whenever the required machine, input, output capacity, connection, and planetary ore conditions are satisfied.
- Longer valid chains shall create progressively more valuable downstream goods, culminating in credits at the Seller; machines working without the required upstream supply shall not bypass the hierarchy.
- Each production or transfer step shall create a visible state change through machine animation, moving conveyor contents, inventory/rate feedback, counter motion, or a combination of these.

## 6. Throughput, Costs, and Scaling

- The game shall calculate and display current measurable resources-per-second rates at each stage: ore extraction, metal production, parts production, and credit sales.
- Rate displays shall update as machines are placed, connected, disconnected, starved, upgraded, or bottlenecked, enabling the player to identify the slowest stage by comparing displayed rates.
- Machine purchase costs shall increase exponentially as additional instances or higher tiers are acquired; they shall not remain constant or increase by a fixed additive amount only.
- Production capability shall scale multiplicatively through research, factory expansion, and prestige. Later progression shall reach values large enough for K, M, and B abbreviations.
- The effective production rate after prestige shall incorporate the permanent production multiplier, causing credits to accumulate faster under an otherwise equivalent valid setup than in the preceding cycle.

## 7. Research and Technology

- Credits shall fund a visible Research View or tech tree containing connected or clearly ordered research nodes.
- Each research node shall show its name, credit cost, effect, and state. Purchasing an available node shall deduct its cost, play a smooth completion animation, and visibly change the node to its completed state.
- Purchased research effects shall take effect in gameplay and shall persist across prestige resets.
- The tech tree shall contain at least three researchable upgrades and shall include all of the following technology outcomes:
  - **Faster Miners:** increases Miner extraction speed or output rate.
  - **Multi-Input Fabricators:** unlocks an improved Fabricator capability that accepts multiple input feeds and increases fabrication capacity or throughput.
  - **Storage Buffers:** unlocks placeable or machine-integrated buffering that stores intermediate resources and reduces production stoppage when adjacent stages run at different rates.
- Research with unmet prerequisites or insufficient credits shall not be purchased; its unavailable state and the reason, through cost or prerequisite display, shall remain visible.
- Newly unlocked machine capabilities or storage buffers shall become visibly available for use in the factory after their corresponding research is completed.

## 8. Planet Depletion

- Every planet shall begin with a finite, explicitly represented quantity of ore. Miners shall reduce that quantity as they extract ore.
- The depletion meter shall update continuously and smoothly to show the remaining ore quantity or proportion.
- Miner output shall slow as the remaining ore becomes low. The reduced extraction rate shall be reflected both in Miner feedback and in the displayed ore throughput.
- When remaining ore reaches zero, Miners shall cease extracting new ore and the game shall enter the Planet Depleted / Prestige Prompt state after any intended presentation feedback.
- Depletion shall be visibly communicated using animated meter changes and environmental, UI, or machine feedback rather than only an instantaneous numeric change.

## 9. Prestige and New Planets

- At depletion, the game shall present a prestige action and show the permanent production multiplier or multiplier increase the player will gain before confirmation.
- Confirming prestige shall play a visible multi-frame prestige effect and transition to a fresh planet.
- Prestige shall reset the placed factory grid, conveyors, transient machine inventories, and per-planet ore state. The new planet shall start with no placed production network unless a retained item is explicitly represented as research rather than grid state.
- Prestige shall preserve all completed research and the permanent multiplier earned in previous cycles.
- The new planet shall contain more total ore than the preceding planet and shall apply a strictly greater permanent production multiplier than the preceding cycle.
- The retained research and increased multiplier shall make the new cycle start faster and allow credit and production values to scale higher than before.
- After the transition, the player shall regain normal control in the Active Planet state and be able to place machines, rebuild chains, continue research, and deplete the new planet.

## 10. Visual and Animation Requirements

- The planet, grid, four machine types, conveyors, moving resources, storage/buffer elements, and interface shall share one metallic, mechanical industrial/sci-fi visual language and a coherent palette. Unrelated photorealistic assets, clashing neon treatments, and visibly temporary placeholder art shall not be used.
- Machine types shall be identifiable by silhouette and functional details, not color alone. Conveyor direction and moving payloads shall remain legible against the planet surface.
- The following events shall use smooth multi-frame animation, tweening, or sprite animation: machine operation, conveyor movement, resource travel, research completion, depletion-meter change, prestige, scene transitions, and number-counter updates.
- Animations shall not prevent controls required to continue the game, and persistent looping animations shall accurately reflect current state; for example, a Miner shall not appear to extract ore after depletion.

# Acceptance Criteria

The implementation is accepted when all of the following observable checks pass:

- **BUILD — Project execution:** Running `godot --headless --path /workspace/game --quit-after 5` exits with code 0 and reports no fatal errors.
- **M1 — Placement and idle production:** From the Active Planet, the player can place machines on grid tiles; at least two types can be observed automatically producing over time, and active placed machines visibly animate.
- **M2 — Connected hierarchy:** A visible Miner-to-Smelter-to-Fabricator-to-Seller conveyor chain transfers animated resources in sequence. Removing or invalidating an upstream connection prevents the downstream machine from producing its output.
- **M3 — Depletion and prestige:** The depletion meter reaches zero through extraction, the prestige prompt displays the pending bonus, and confirming it clears the grid, retains research, increases the permanent production multiplier, and opens a fresh planet.
- **D1 — Four distinct machines:** Miner, Smelter, Fabricator, and Seller are all placeable or unlockably usable, have recognizably different art and functions, and require the lower-tier outputs specified by the production hierarchy.
- **D2 — Effective research:** The tech tree visibly offers at least three purchasable upgrades covering faster Miners, multi-input Fabricators, and storage buffers. Each shows cost and effect, changes gameplay after purchase, and remains completed after prestige.
- **D3 — Rates and layout optimization:** The interface reports ore/s, metal/s, parts/s, and credits/s. Changing connections or balancing machine capacity changes those values, and a bottleneck is identifiable as a lower-rate stage.
- **D4 — Exponential progression:** Repeated machine acquisition or tier advancement demonstrates multiplicatively increasing costs and production capability; K, M, and B formatting is reachable during progression; an equivalent post-prestige chain earns credits faster because of the retained multiplier.
- **V1 — Complete production loop:** In one running session, the player can place machines, connect conveyors, observe production and transformations, sell parts for credits, buy research, and expand the factory. Every step gives visible state feedback.
- **V2 — Complete game loop:** In one running session, the player can proceed from the Title Screen through play, construction, chained production, research, depletion, prestige, and resumed play on a bonus-bearing new planet.
- **A1 — Styled title:** The game initially displays its industrially styled name, a non-default factory-planet background, and a functional gear-shaped Play button that transitions into gameplay.
- **A2 — Coherent art direction:** A visual inspection finds a consistent metallic industrial/sci-fi treatment across the environment, production objects, moving resources, and interface, with no conspicuous placeholder or incompatible assets.
- **A3 — Finished environment and UI:** The planet surface is illustrated or textured, each machine reads as a machine-specific sprite, conveyor payload motion is visible, and primary panels, counters, tech nodes, and buttons are custom styled.
- **A4 — Continuous polish:** Machine motion, conveyor and payload motion, research completion, ore depletion, prestige, counter changes, and scene transitions each unfold across multiple frames; no required presentation event is a one-frame snap or hard cut.
