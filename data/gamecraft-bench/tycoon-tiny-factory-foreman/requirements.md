# Overview

Tiny Factory Foreman is a compact, complete 2D factory-automation and production-planning game built in Godot 4. The game presents a miniature workshop as a tile grid between raw-material sources and delivery bins. During a timed shift, the player lays and reconfigures conveyors, machines, and routing equipment so visible material items travel through valid production chains and satisfy product orders before their deadlines.

The implementation shall be a polished vertical slice rather than a systems prototype. It shall include a styled title screen, playable production, escalating orders, an upgrade/planning layer, and a session results screen. All screens and primary gameplay objects shall share a coherent factory-themed visual style and remain legible at 1280 x 720.

## Game Purpose

The player's goal is to fulfill as many timed orders as possible and earn coins by designing a working factory line. The main challenge is spatial routing: conveyors move items only in their configured direction, machines accept recipe-specific inputs, and sorters direct streams toward different destinations. An incorrect layout can send an item to an incompatible machine or cause items to back up, creating a visible jam and risking missed deadlines. Upgrades improve or expand the production system while preserving the need to plan routes.

# Functional Requirements

## 1. Application Flow

- **FR-1.1 [V1]** On normal startup, the game shall display a styled title screen rather than entering gameplay directly.
- **FR-1.2 [V1]** The title screen shall show the name **Tiny Factory Foreman**, a clearly identifiable Start control, and authored factory-themed imagery containing recognizable workshop elements such as conveyors, machinery, or crates.
- **FR-1.3 [V2]** Activating Start shall enter the playable factory floor without requiring the executable to restart.
- **FR-1.4 [V2, D3]** The player shall be able to enter an upgrade/planning interface between production rounds or when the game's coin rules permit, select an available upgrade, and return to production without restarting.
- **FR-1.5 [D5, V2]** When the shift ends, the game shall transition to a results screen. That screen shall provide working Retry and Title controls. Retry shall begin a fresh playable session, and Title shall return to the title screen.
- **FR-1.6 [V2]** Navigation controls shall remain operable through repeated title, gameplay, upgrade, result, retry, and title-return transitions; no transition shall leave input trapped behind an obsolete screen.

## 2. Factory Floor and Placement

- **FR-2.1 [M1]** The gameplay screen shall show a bounded tile grid with raw-material sources located toward one side, delivery/output bins toward the other side, and initially open buildable floor between them.
- **FR-2.2 [M1, V4]** The player shall be able to select a conveyor from the build interface and place it on a valid open grid tile. The placed conveyor shall immediately appear on that tile.
- **FR-2.3 [M1]** Every conveyor tile shall have a visible forward direction and shall connect visually to compatible adjacent conveyor or factory tiles, forming a spatial route rather than serving as decoration.
- **FR-2.4 [M1]** The player shall have an in-game means to create turns and differently directed paths, whether by rotating before placement or by selecting an orientation.
- **FR-2.5 [M3, M4]** The player shall be able to place the available machines and sorter/route-control equipment on valid grid locations and orient or configure them as required by their inputs and outputs.
- **FR-2.6** The player shall be able to correct a layout during a shift by removing, replacing, rotating, or otherwise reconfiguring player-built equipment. The interaction shall visibly update the affected grid tile and route.
- **FR-2.7** A placement shall be rejected if its footprint is outside the grid, overlaps a source or delivery bin, or overlaps incompatible occupied equipment. Rejection shall leave the existing layout unchanged and provide visible feedback.

## 3. Material Transport and Backpressure

- **FR-3.1 [M2]** Sources shall emit visually identifiable material-item sprites onto a valid connected outgoing route during active production.
- **FR-3.2 [M1, M2]** An item shall move tile by tile in the forward direction defined by connected conveyors; it shall not cross empty floor or teleport between source, machine, and bin.
- **FR-3.3 [M2, A3]** Item travel shall be visible over multiple rendered frames, using smooth or deliberately stepped animation that clearly conveys movement along the route.
- **FR-3.4 [A3]** Active conveyors shall animate or pulse so their direction and operating state are visually apparent.
- **FR-3.5** When an item's next destination cannot accept it because the route is missing, blocked, full, or incompatible, the item shall stop rather than disappear or bypass the obstruction. Waiting items shall impede following items, creating observable backpressure.
- **FR-3.6 [V4, A3]** A sustained blockage or incompatible delivery shall produce a conspicuous jam/warning indication on or near the affected equipment, such as flashing, warning iconography, or a short shake. Clearing the cause shall allow valid flow to resume.

## 4. Machines and Recipes

- **FR-4.1 [D1]** The game shall contain at least three distinct material/product types. Each type shall have its own authored icon or sprite silhouette/details; identity shall not rely only on a label or a color swap.
- **FR-4.2 [D1]** At least two recipe relationships shall transform one item type into another. At least one relationship shall support a production chain in which the output of one recipe is used as an input or required product later in play.
- **FR-4.3 [D2]** At least two functionally different machine types shall be available. They shall accept different inputs, produce different outputs, or both, so routing an item to the correct machine matters.
- **FR-4.4 [M3]** A machine shall accept only inputs permitted by its active recipe. After accepting the required input, it shall process for a visible interval and emit a different output product onto a valid outgoing route.
- **FR-4.5 [M3, V4, A3]** Processing shall have visible feedback on the machine itself, including a progress indicator, animated processing cycle, pulsing state, or equivalent state change. The output shall appear only after processing completes.
- **FR-4.6 [D2, A2]** Different machine types shall use recognizably different authored equipment art consistent with their functions, not identical rectangles distinguished only by text.
- **FR-4.7** An incompatible item arriving at a machine shall not be silently converted or deleted. It shall be refused or held and shall visibly contribute to a route warning or jam.

## 5. Sorting and Route Control

- **FR-5.1 [M4]** At least one placeable sorter, splitter, or equivalent route-control element shall have one incoming path and multiple possible outgoing paths.
- **FR-5.2 [M4]** The routing element shall direct different item types to different destinations, or shall allow the player to configure which item type or output path is selected. Changing its configuration shall change subsequent item movement on the grid.
- **FR-5.3 [M4, V4]** The current routing rule and outgoing directions shall be visible from the floor view or an adjacent configuration display; routing shall not exist only as non-spatial menu text.
- **FR-5.4 [A3]** When routing an item, the sorter shall visibly animate, flick, pulse, or change directional state so the selected branch is apparent.

## 6. Orders, Deadlines, and Economy

- **FR-6.1 [M5, V3]** Production play shall present active orders that specify the required product type, required quantity, completed/produced quantity, and remaining deadline.
- **FR-6.2 [M5]** Delivering a matching finished product to the appropriate output bin before expiry shall increment that order's completed quantity. Unrelated products shall not satisfy the order.
- **FR-6.3 [M5, V4]** Reaching an order's required quantity before its deadline shall mark it fulfilled, show a distinct completion update or flash, increment the fulfilled-order statistic, and award coins.
- **FR-6.4 [M5, V4]** If an incomplete order's deadline reaches zero, the order shall be marked missed, show a visible failure/warning state, and increment the missed-order statistic. Expiry shall have a gameplay consequence such as forfeiting its reward or applying a displayed coin penalty.
- **FR-6.5 [D4]** A session shall contain multiple orders or production rounds and shall not repeat one unchanged order indefinitely.
- **FR-6.6 [D4]** Later challenges shall escalate through at least one structural change—new products or recipe chains, simultaneous orders, or more demanding routing—and at least one pressure change such as larger requirements or tighter deadlines. Variation only in quantity is insufficient.
- **FR-6.7 [V3]** The HUD shall display the active order information, overall shift timer or round/shift status, produced counts, and current coins/score in distinct, readable, non-overlapping regions.
- **FR-6.8** When multiple orders are active, the HUD and delivery logic shall preserve a clear association among each order, its requested product, its progress, and its deadline.

## 7. Upgrades and Planning

- **FR-7.1 [D3]** The upgrade/planning interface shall offer at least three distinct choices drawn from meaningful factory improvements such as conveyor speed, machine efficiency, storage capacity, recipe availability, or sorter automation.
- **FR-7.2 [D3]** Each upgrade shall show its effect and any coin cost or availability condition before selection. An unavailable choice shall be visibly disabled or explained and shall not consume coins.
- **FR-7.3 [D3]** Purchasing/selecting an upgrade shall provide immediate confirmation and shall visibly alter subsequent production. At minimum, the offered set shall include observable effects such as faster conveyor travel, shorter machine processing, greater buffering/storage, a newly usable recipe/machine, or changed sorter behavior.
- **FR-7.4 [D3]** Coins used for upgrades shall be the same session economy awarded or deducted through order outcomes, and the displayed coin total shall update when a purchase occurs.
- **FR-7.5** Upgrades shall improve or expand a system but shall not remove the need to connect sources, machines, sorters, and bins through valid spatial routes.

## 8. Shift Completion and Results

- **FR-8.1** The shift shall have a clear terminal condition, such as expiration of the overall shift timer or completion of the final round, and the current shift state shall be visible during play.
- **FR-8.2 [D5]** At shift end, the results screen shall report four session-derived metrics: fulfilled orders, missed orders, coins earned during the shift, and the resulting score or coin total if separately tracked.
- **FR-8.3 [D5]** The displayed metrics shall reflect events from the completed session rather than fixed placeholder values.
- **FR-8.4 [D5]** Retry shall reset the session's layout, orders, timers, production items, jams, and run statistics to their intended starting state while preserving only progression explicitly designed to persist.

## 9. Visual Presentation and Feedback

- **FR-9.1 [A1]** The title screen, factory floor, equipment, materials, HUD, upgrade interface, and result screen shall use one coherent art direction with a consistent palette, typography, pixel density or illustration style, borders, and iconography.
- **FR-9.2 [M1-M5, D1-D5, A2]** Primary gameplay elements and content variants—including conveyors, machines, sorters, item types, sources, and bins—shall use real authored sprite/illustration assets or carefully composed procedural visuals that read as factory equipment. Plain solid rectangles, raw geometry, text-only stand-ins, and default Godot controls shall not be the dominant representation.
- **FR-9.3 [A4]** HUD and menu controls shall use themed widgets, framed panels, icons, and styled interaction states. Hover/focus, pressed, selected, unavailable, success, and failure states shall remain distinguishable where applicable.
- **FR-9.4 [V3]** At 1280 x 720, no required HUD value, order entry, build control, upgrade choice, or result metric shall overlap another element, be clipped, or require reading console output.
- **FR-9.5 [V4]** Every consequential player action or state transition shall have visible in-game feedback: placement changes the grid, machines show processing, sorter decisions show their branch, fulfilled orders show success, and jams or missed orders show warnings.
- **FR-9.6 [A3]** The active factory shall present simultaneous ambient motion where applicable: conveyor animation, traveling items, machine cycles, sorter routing, and attention-drawing warning effects. State changes shall not all be silent instantaneous swaps.

## 10. Technical and Runtime Requirements

- **FR-10.1** The game shall be implemented as a Godot 4 project located at `/workspace/game/` in the evaluation environment.
- **FR-10.2** The project shall launch successfully with `godot --headless --path /workspace/game --quit-after 5`, exit with status code 0, and produce no fatal errors.
- **FR-10.3** All required game content shall be available locally at runtime; the playable flow shall not depend on network access or external services.

# Acceptance Criteria

1. **AC-1 — Launch and title [BUILD, V1]:** Launching the project normally first shows a styled, factory-themed title screen containing “Tiny Factory Foreman” and a working Start control. The specified headless launch command exits successfully without fatal errors.
2. **AC-2 — Player-built conveyor route [M1, V4]:** From a new session, the evaluator can place and orient conveyor tiles on open grid cells to form a visibly connected route. Each accepted placement immediately changes the floor, and invalid placements are rejected without damaging the existing route.
3. **AC-3 — Visible transport [M2, A3]:** With a source connected to a valid destination, a distinct item sprite can be observed traveling along multiple conveyor tiles over multiple frames; active conveyors also visibly animate or pulse.
4. **AC-4 — Production transformation [M3]:** Routing a compatible input into a machine starts visible processing, and completion emits a visibly different product. An incompatible input is not silently transformed or discarded.
5. **AC-5 — Machine and recipe depth [D1, D2]:** Play exposes at least three visually distinct item types, at least two connected recipe relationships, and at least two visually and functionally different machine types whose accepted inputs or outputs affect routing decisions.
6. **AC-6 — Spatial sorting [M4]:** Sending different item types through the sorter, or changing its player-selected routing rule, causes subsequent items to take visibly different outgoing grid paths; the device animates or changes state when making the decision.
7. **AC-7 — Orders and consequences [M5, V3, V4]:** The HUD simultaneously communicates what product to make, required and completed quantities, the applicable deadline/shift state, and coins/score. A completed order produces visible success feedback and a reward; an expired incomplete order produces visible failure feedback and a recorded consequence.
8. **AC-8 — Backpressure [V4, A3]:** Blocking a downstream tile or routing material to an incompatible destination stops that item and backs up following traffic. A conspicuous warning appears, and valid flow can resume after the player corrects the route.
9. **AC-9 — Escalation [D4]:** A single shift presents multiple orders or rounds, and a later challenge changes routing or recipe demands in addition to changing time or quantity pressure; the session is not an endless repetition of one order.
10. **AC-10 — Upgrades [D3]:** The planning interface presents at least three explained choices. Selecting an affordable choice updates coins and produces an observable corresponding change in later factory operation or available production content.
11. **AC-11 — Complete flow [V2, D5]:** Without restarting the executable, the evaluator can navigate from title to production, access the planning/upgrade layer, reach the results screen, retry a reset session, and return to the title screen.
12. **AC-12 — Accurate results [D5]:** After at least one fulfilled or missed order, the results screen reports session-derived fulfilled orders, missed orders, and coins earned, and offers functioning Retry and Title controls.
13. **AC-13 — Readability and styling [V3, A1, A2, A4]:** At 1280 x 720, all required gameplay information is readable and non-overlapping. Screens, UI widgets, equipment, and items have coherent authored factory styling and are not dominated by default controls, text labels, solid fills, or primitive rectangles.
14. **AC-14 — Factory feedback [A3, V4]:** During an operating line, item travel, conveyor motion, machine processing, sorter operation, order success, and jam/failure warning states each have a visible, context-specific cue rather than relying on console messages or one generic indicator.
