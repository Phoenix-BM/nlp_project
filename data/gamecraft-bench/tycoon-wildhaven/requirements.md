# Overview

Tycoon: Wildhaven is a complete, polished Godot 4 micro-game about building and managing a lakeside frontier outpost. The playable map combines forest, cleared land and farm fields, a lake and shoreline, paths, and an evolving camp. The player directly operates logging, farming, and fishing; sells goods; reinvests the proceeds; and plans around seasons, natural disruptions, wildlife, limited capacity, and ecological links between industries.

The game must communicate cause and effect through both state readouts and authored visual changes. It must use a coherent illustrated, pixel-art, or hand-drawn visual language rather than default Godot controls, placeholder geometry, or untextured color blocks. A complete play session must proceed from the title screen into a new or saved camp, through production and at least one season transition, and onward without restarting the application.

## Game Purpose

The player fantasy is to turn a lonely wilderness shack into a busy, capable outpost while keeping its shared natural systems productive. Immediate gathering and selling provide accessible early progress, but sustainable success requires the player to diversify, process goods, expand capacity, stockpile for poor seasons, and respond to weather and wildlife. Concentrating indefinitely on one industry must be less effective than balancing all three because seasons change their viability and overexploitation creates visible harm elsewhere.

# Functional Requirements

## 1. Application Flow and Persistence

- **FR-1.1 [M5]** The game shall open on a visually authored title screen that offers starting a fresh camp and continuing an existing saved camp. Continue shall be unavailable or clearly rejected when no valid save exists.
- **FR-1.2 [M5]** Starting or continuing shall enter the playable outpost without requiring an application relaunch. From there, the economy shall remain playable before, during, and after season transitions.
- **FR-1.3 [M5]** The game shall persist progress to local storage. At minimum, the save shall preserve cash, current season and progress within that season, inventories, industry and ecological state, purchased buildings/upgrades/capacity, and the corresponding outpost/map progression.
- **FR-1.4 [M5]** Loading shall reconstruct the same functional and visible outpost state rather than resetting the player to a generic starting camp.
- **FR-1.5 [BUILD]** The delivered Godot 4 project shall launch successfully from `/workspace/game/` using `godot --headless --path /workspace/game --quit-after 5`, exit with code 0, and produce no fatal errors.

## 2. Outpost Map and Presentation

- **FR-2.1 [D1, V3, A2]** The main scene shall present recognizable, spatially distinct forest/logging, field/farming, and lake/fishing zones, plus shore, paths, and the camp/building area. Textured or illustrated terrain shall visually distinguish these zones.
- **FR-2.2 [V3]** Interactive resources, production facilities, workers/tools, wildlife, and terrain shall be visually distinguishable at normal play scale. HUD frames shall remain separate from the play area and shall not obscure essential map interactions.
- **FR-2.3 [A1, A3]** Terrain, buildings, workers/tools, animals, goods icons, and UI shall use real authored sprite or illustrated assets in one coherent style and palette. Primary game objects shall not be represented by solid rectangles, default primitives, or debug placeholders.
- **FR-2.4 [A3, M3]** Construction and upgrades shall visibly add to or improve facilities on the map, making the camp look larger, more substantial, or busier as the operation advances.
- **FR-2.5 [A5]** The active outpost shall include ambient motion such as swaying vegetation, rippling water, or moving workers. Production, construction, season transitions, weather, and animal activity shall animate over time rather than only snap between static states.

## 3. HUD, Ledger, and Feedback

- **FR-3.1 [V1]** A permanently visible, non-overlapping HUD shall show current cash, current season, progress toward the next season, stock counts for tradeable and processable goods, and the health or productivity status of logging, farming, and fishing.
- **FR-3.2 [V1, A4]** The HUD, industry controls, build/upgrade menus, sale controls, and event notices shall use themed panels, frames, icons, buttons, and styled typography consistent with the frontier setting; they shall not appear as unstyled default Godot widgets.
- **FR-3.3 [V2]** Every gather/harvest action shall provide visible feedback in its map zone and update the relevant stock display. Every sale or purchase shall visibly update both cash and affected stock or facility state.
- **FR-3.4 [V2]** Construction/upgrades, season changes, weather events, and animal raids shall each produce an obvious visual cue such as an animation, sprite/state change, overlay, particles, or an illustrated notice in addition to any explanatory text.
- **FR-3.5 [M2]** An unaffordable purchase shall not change cash, inventory, capacity, or the map. The game shall visibly communicate the rejection through a disabled control, message, and/or rejection animation.

## 4. Industry Production and Selling

- **FR-4.1 [D1]** Logging, farming, and fishing shall each have its own player action, raw resource, map zone, visual assets, availability conditions, and economic role. Their interactions shall not be identical controls with labels merely changed.
- **FR-4.2 [M1]** At least one complete gather-to-sale loop shall work end to end: the player initiates work; visible work unfolds for a perceptible duration; the map resource or result visibly changes (for example, a tree falls, a crop is harvested, or a fish is caught); the corresponding stock rises; and selling that stock deducts the goods and adds cash.
- **FR-4.3 [M1, D1]** Logging shall allow the player to fell visible trees and receive timber/log stock. Felled trees shall change or disappear on the forest map rather than only changing a counter.
- **FR-4.4 [M1, D1]** Farming shall allow the player to plant and harvest a visible field or row. The field shall show its production state, and harvesting shall yield crop stock.
- **FR-4.5 [M1, D1]** Fishing shall allow the player to cast/work the visible lake and receive fish stock, with a visible catch or fishing animation.
- **FR-4.6 [M2]** Goods shall be sold through an explicit, understandable sale interaction. Goods shall have defined sale values, and a completed sale shall permanently increase cash while reducing the sold stock.
- **FR-4.7 [D2]** The economy shall contain several visually and economically distinct goods with different values. At least one industry shall implement a multi-stage chain—for example logs to planks to furniture, or crops to a processed product—rather than making every good directly gathered and sold.
- **FR-4.8 [D2]** Each processing stage shall require a visible facility on the map, consume its stated input stock, produce a distinct output stock over time, and show the facility or product working visually.
- **FR-4.9 [D2, M2]** A processing attempt lacking required inputs or capacity shall not create output and shall visibly explain the constraint.

## 5. Cash, Capacity, and Reinvestment

- **FR-5.1 [M2]** Cash shall constrain progression: buildings, tools, defenses, processing facilities, capacity increases, and/or upgrades shall have meaningful costs deducted at purchase.
- **FR-5.2 [M3]** The player shall be able to buy at least one building or upgrade that produces a visible map change and has a functional consequence: increasing storage or production capacity, improving output, improving resilience, enabling processing, or unlocking a new capability.
- **FR-5.3 [M3]** Upgrade effects shall be observable in subsequent play and shall not be limited to changing a descriptive stat label. Capacity increases shall permit additional stock or throughput; output improvements shall change actual yields or timing; unlocks shall expose a usable action.
- **FR-5.4 [M2]** Successful purchases shall deduct their displayed cost exactly once. A purchase shall never succeed without the deduction, and repeatable purchases shall respect any stated level or capacity limit.

## 6. Seasonal Clock and Economy

- **FR-6.1 [M4]** A visible clock shall advance automatically through a repeating seasonal cycle. A transition shall identify the new season and allow play to continue immediately afterward.
- **FR-6.2 [M4, A2, A5]** Every season transition shall visibly restyle the environment with authored seasonal treatment, such as autumn foliage, snow, frozen water, dried/dormant fields, or corresponding terrain variants. A season label change alone is insufficient.
- **FR-6.3 [M4, D6]** Seasons shall modify actual economic conditions, including some combination of production availability, output, timing, and sale prices. The currently applicable effects shall be readable to the player.
- **FR-6.4 [D6]** Different seasons shall favor and stall different industries. Warm periods shall favor crops; cold conditions shall make fields dormant and/or freeze or halt lake fishing; timber demand or value shall shift. No single industry shall retain equally strong earnings throughout the entire seasonal cycle.
- **FR-6.5 [D6]** Inventory shall carry across seasons so the player can stockpile goods, process them later, or sell into a more favorable market. Seasonal differences shall be large enough that diversification and advance planning have an observable advantage over relying exclusively on one industry.

## 7. Natural Events and Wildlife

- **FR-7.1 [D3]** During normal play, disruptive natural events such as storms, droughts, or cold snaps shall occur without requiring a scripted menu selection. Each event shall affect the economy by reducing output, damaging/destroying stock, or temporarily halting an industry.
- **FR-7.2 [D3, V2, A5]** Natural events shall be staged on the scene with a recognizable animated weather effect, overlay, particles, or illustrated environmental state. The affected industry and consequence shall also be communicated; a HUD text label by itself is insufficient.
- **FR-7.3 [D4]** Wild animals shall enter or appear within an affected map zone as recognizable animated sprites and disrupt an industry by raiding timber/stores, trampling crops, stealing fish, or an equivalent visible loss.
- **FR-7.4 [D4]** The player shall have an actionable response to wildlife, such as defending, building a fence, or scaring the animals away. A successful response shall visibly remove/repel the animals or prevent/reduce the loss, and the relevant state shall update.
- **FR-7.5 [D4]** If the player does not respond successfully, the raid consequence shall be applied and visibly reflected in stock, industry condition, and/or the affected map zone.

## 8. Industry Interdependence and Ecology

- **FR-8.1 [D5]** The three industries shall share at least one explicit cause-and-effect system. Clearing forest shall be able to open usable farmland, while excessive logging shall degrade soil and/or muddy the watershed, reducing farming productivity and/or fishing catch.
- **FR-8.2 [D5]** Cross-industry effects shall be exposed numerically in the HUD or industry panels as a health/productivity value or modifier, and the affected map shall change visually—for example, reduced tree cover, eroded/dry soil, or murkier water.
- **FR-8.3 [D5]** Ecological changes shall result from player actions and affect subsequent production; they shall not be purely cosmetic, random, or hidden multipliers.
- **FR-8.4 [D5, D6]** Balanced use of logging, farming, and fishing shall maintain better combined multi-season output than repeatedly exploiting only one industry. The game shall give the player enough visible information to connect the harmful action to the later production penalty.

# Acceptance Criteria

- **AC-1 [BUILD]** Given the delivered project, when the evaluator runs `godot --headless --path /workspace/game --quit-after 5`, then the project exits successfully with no fatal error.
- **AC-2 [M5]** Given no save, the title screen permits a new camp and does not falsely continue one. Given a progressed saved camp, restarting and choosing Continue restores its cash, season progress, stocks, upgrades, industry/ecology state, and visible map progression.
- **AC-3 [M1, V2]** When the player completes a logging, farming, or fishing action, work is visibly paced and animated, the relevant map sprite/state changes, the corresponding stock increases, and selling that stock reduces it while increasing the permanent cash readout.
- **AC-4 [D1]** The evaluator can independently perform logging in an illustrated forest, farming in illustrated fields, and fishing on an illustrated lake; each produces a distinct resource through a distinct interaction and visual result.
- **AC-5 [M2]** Cash remains visible during play. A funded purchase deducts its displayed cost and applies its result; the same purchase attempted without enough cash is rejected with visible feedback and causes no state change.
- **AC-6 [M3]** After a building or upgrade purchase, a new or improved authored facility appears on the map and at least one real capability, capacity, resilience, throughput, or output changes in subsequent play.
- **AC-7 [D2]** The evaluator can gather a raw input, process it over time at a visible facility into a visually distinct higher-tier good, and sell that good at a value distinct from other goods. Processing cannot create goods without inputs.
- **AC-8 [M4]** Without restarting, the visible seasonal clock reaches a new season; the map receives an unmistakable seasonal art change and at least one industry’s availability, yield, timing, or price changes.
- **AC-9 [D6]** Across the seasonal cycle, at least two different industries experience different favorable or stalled periods, inventories persist for stockpiling, and no one industry maintains unchanged year-round earning conditions.
- **AC-10 [D3]** During a natural event, a non-text visual effect appears and a stated economic consequence is applied to stock, output, or availability; normal play remains functional after the event.
- **AC-11 [D4]** During an animal raid, an animal sprite visibly enters/occupies the affected zone. Using the available defense visibly repels or mitigates it; failing to do so produces the communicated loss.
- **AC-12 [D5]** Repeated logging visibly reduces forest cover and changes a displayed cross-industry condition; the linked field or lake also changes visually and its later production is measurably affected. Clearing within sustainable limits can visibly provide additional farmland.
- **AC-13 [V1, V3]** At normal play resolution, cash, season/clock, all relevant stocks, and three industry health states are readable without overlap; forest, field, lake, buildings, and animals are distinguishable; framed HUD regions do not bleed into essential play space.
- **AC-14 [A1, A2, A3, A4]** The primary game view uses coherent authored terrain, seasonal variants, buildings, workers/tools, animals, goods/icons, and themed UI. Default Godot styling, solid-color placeholders, and raw primitives are not used as the main representation of these elements.
- **AC-15 [A5]** During observation, the outpost contains ambient motion, and gathering, processing, construction/upgrading, season transitions, weather, and animal events show animation, tweening, particles, or staged sprite changes rather than only instantaneous counter updates.
- **AC-16 [M5]** A continuous session can progress from title screen to new or loaded outpost, run the economy, cross a season boundary, and continue accepting production, sale, and investment actions without an application restart.
