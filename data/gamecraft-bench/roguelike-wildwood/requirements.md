# Overview

Roguelike: Wildwood shall be a polished, self-contained Godot 4 micro-game built around reading incomplete clues on a branching forest map, managing persistent health through a run, and resolving beast encounters through deliberate turn-based skill use. The complete loop shall be playable through in-game controls without restarting the executable: title screen, persistent trailhead camp, forest entry, node-map exploration, encounters, victory or defeat result, return to camp, and a subsequent expedition.

The presentation shall use a coherent, hushed woodland style: layered or textured forest and camp art, an earthy green-and-brown palette with dappled gold accents, recognizable illustrated or pixel-art characters and objects, and consistently themed UI. Primary game elements shall not be represented solely by default Godot widgets, untextured geometry, solid rectangles, or text labels.

## Game Purpose

The player shall lead a hero from a persistent trailhead camp into a dangerous forest, using partial environmental evidence to choose among routes and balancing immediate rewards against dwindling health. The player wins a run by reaching the heart of the wood and defeating its guardian. If the hero's health reaches zero, that run ends permanently. Tickets, banked gold, and earned lasting advantages shall give expeditions persistent stakes while ensuring that failure returns the player to a usable camp rather than a dead end.

# Functional Requirements

## 1. Application Flow and Persistent Camp

- **FR-1.1 — Title and navigation:** Launching the game shall show a styled title screen with an in-game control that opens the trailhead camp.
- **FR-1.2 — Camp state:** The camp shall visibly show the player's available entry tickets, banked gold, and all lasting advantages already earned. It shall change to reflect relevant persistent progression rather than appearing identical regardless of prior runs.
- **FR-1.3 — Entry cost:** Starting an expedition shall consume exactly one ticket before the run begins. If no ticket is available, forest entry shall be disabled and visually distinct from an enabled action; the camp shall explain that a ticket is required.
- **FR-1.4 — Save persistence:** Available tickets, banked gold, and lasting advantages shall be saved locally when they change and restored after the application is closed and reopened.
- **FR-1.5 — Connected loop:** All transitions in the loop `title -> camp -> forest map -> encounter(s) -> result -> camp` shall be reachable through visible in-game controls. Returning from a result and starting another eligible run shall not require restarting the executable.

## 2. Run State and Attrition

- **FR-2.1 — Run state:** An active run shall track hero current and maximum health, combat resource, carried run gold, inventory/relics, active upgrades, and current depth.
- **FR-2.2 — Persistent health:** Current health shall carry unchanged between nodes except when a node, item, skill, or status explicitly changes it. Combat completion and map transitions shall not automatically restore health.
- **FR-2.3 — Healing:** Healing may occur only as the explicit effect of a skill, item, campfire, relic, or other clearly disclosed interaction; it shall never be granted merely for finishing an encounter or entering a new node.
- **FR-2.4 — Death:** Whenever current health reaches zero, input to the underlying encounter shall stop and the run shall immediately transition to the defeat result. The defeated run cannot be resumed.
- **FR-2.5 — Gold banking:** Gold obtained during a run shall produce visible feedback and be banked persistently no later than the result transition. On defeat, the consumed ticket remains spent and banked gold remains available at camp.

## 3. Branching Forest Map

- **FR-3.1 — Route structure:** Each run shall present a branching, connected node map with multiple genuine route choices leading forward through displayed depth levels to the heart of the wood. It shall not reduce to a single forced path.
- **FR-3.2 — Map readability:** The map shall spatially show trail connections, completed/revealed nodes, unknown unvisited nodes, the hero's current position, the current depth, and the subset of nodes currently reachable. Unreachable nodes shall not accept selection.
- **FR-3.3 — Partial information:** Before selection, an unknown node shall show an illustrated environmental clue rather than its exact outcome. Clue vocabulary shall include such evidence as tracks or claw marks for beasts, smoke or firelight for rest, glitter or metal glints for treasure/trade, and disturbed brush, bones, or warning marks for hazards. Clues shall correlate with possible outcomes strongly enough to inform risk but need not uniquely identify them.
- **FR-3.4 — Commitment:** Selecting a reachable node shall visibly highlight it, commit the route choice, reveal its actual kind, animate or otherwise visibly communicate entry, and resolve its corresponding interaction. Previously bypassed branches shall become unavailable where the map topology requires it.
- **FR-3.5 — Node diversity:** In addition to normal beast encounters, a run's map/content pool shall contain at least four distinct node kinds chosen from treasure chest, campfire, trader, trap/hazard, elite, and boss. Each included kind shall have distinct clue art/language and a distinct themed resolution; different icons shall not all resolve to one generic event.
- **FR-3.6 — Hazards:** Trap or hazard nodes shall cause an actual non-combat consequence such as health damage, a negative status, or lost carried gold. Their pre-commitment clue shall visibly signal danger without fully revealing the outcome, and triggering the trap shall use a visible effect or animation.
- **FR-3.7 — Heart node:** The final forward depth shall contain a clearly presented heart-of-the-wood guardian node. Entering it shall begin the guardian encounter; defeating the guardian shall end the run in victory.

## 4. Turn-Based Combat

- **FR-4.1 — Combat layout:** Combat shall display illustrated, visually distinct hero and beast sprites in separate readable zones, both current/maximum health pools, the hero's combat resource or relevant cooldowns, active status icons/counters, available skills, and a visible turn indicator.
- **FR-4.2 — Turn sequence:** On the hero turn, the player shall select one enabled skill. After its effects resolve, the beast shall take a separate, visibly announced turn, then control shall return to the hero unless either combatant has been defeated or a status causes a skipped action.
- **FR-4.3 — Skill constraints:** A skill with an unmet resource, cooldown, or other requirement shall be disabled, visually differentiated, and non-activatable. Spending and recovering combat resources and changing cooldowns shall update their visible readouts.
- **FR-4.4 — Base kit:** The hero shall have at least three mechanically distinct usable skills at the start or during normal play. The kit shall include roles such as a basic attack, a resource-costed high-damage attack, and a defensive, healing, cleansing, or status-inflicting action. Skills shall differ in effect or tactical role, not only name or damage number.
- **FR-4.5 — Combat feedback:** Skill use, damage, healing, guarding, status application/ticks, resource changes, hits, and deaths shall each show an observable state change plus visual feedback such as animation, moving numbers, bar interpolation, flashes, particles, or screen shake. A combat log may supplement but shall not replace this feedback.
- **FR-4.6 — Resolution:** Defeating a non-guardian beast shall grant any disclosed reward and return the player to the same run's map with health and inventory preserved. Hero death shall invoke defeat. Guardian death shall invoke victory. Input shall be locked during resolution so duplicate actions cannot occur.

## 5. Beasts and Tactical Differences

- **FR-5.1 — Beast roster:** The forest shall contain at least four beast types with different authored sprites or silhouettes—not mere recolors—and different combat behavior, statistics, or move patterns.
- **FR-5.2 — Tactical identities:** The roster shall cover clearly distinguishable tactical pressures, for example: a fast wolf that attacks frequently, an armored bear that mitigates direct damage or uses heavy attacks, a venomous serpent that applies poison, and a swarm or pack that uses repeated hits or escalating pressure. The implemented behaviors shall make different player responses advantageous.
- **FR-5.3 — Telegraphing:** The current beast and its important defensive trait, status threat, or next action shall be readable through animation, iconography, concise text, or an intent indicator before the player commits the next action.
- **FR-5.4 — Difficulty progression:** Elite and guardian encounters shall be recognizably more dangerous than ordinary encounters through behavior, statistics, or additional moves, while remaining governed by the same visible turn and status rules.

## 6. Status Effects

- **FR-6.1 — Status variety:** Combat shall implement at least two mechanically different statuses, selected from poison, bleed, guard, stun, or equivalent effects.
- **FR-6.2 — State display:** Applying a status shall produce immediate visible feedback and add a themed icon with a remaining duration, stack count, or strength counter to the affected combatant.
- **FR-6.3 — Consequences:** Each status shall have an observable subsequent-turn consequence, such as periodic health loss, reduced incoming damage, reduced outgoing damage, or a skipped action. Duration/counters shall update visibly and the icon shall disappear when the status expires or is cleansed.
- **FR-6.4 — Timing:** Status timing shall be deterministic and consistent: the UI or tooltip shall identify what the effect does and when it triggers, and the effect shall not silently tick multiple times during one turn transition.

## 7. Loot, Inventory, and Run Growth

- **FR-7.1 — Sources:** Treasure chests and traders shall offer functional gear, weapons, relics, charms, or skills. A chest shall visibly reveal and award its contents; a trader shall present a themed purchase interface with item effect, price, affordability state, and a confirmed transaction using run or banked gold as explicitly labeled.
- **FR-7.2 — Mechanical variety:** At least two obtainable non-healing items shall have different combat effects, such as bonus damage, regeneration under a stated condition, status resistance, a new skill, altered resource cost, or changed status application.
- **FR-7.3 — Observable growth:** Acquiring an upgrade shall visibly acknowledge the item and immediately update inventory and any affected statistics, skill buttons, costs, or combat results. At least one obtainable item/relic shall add a new combat option or observably modify an existing option.
- **FR-7.4 — Inventory:** The player shall be able to open a styled inventory from relevant camp, map, or combat UI without losing state. It shall show acquired item art, names, and concise mechanical effects; equipped/active and selected states shall be highlighted.
- **FR-7.5 — Run scope:** Run-specific items shall persist between nodes for the current run. Any lasting advantage intended to survive runs shall be explicitly identified, saved, and displayed at camp; no item shall silently change persistence scope.

## 8. Campfires and Other Node Resolution

- **FR-8.1 — Campfire:** A campfire node shall present an explicit rest interaction and disclose its effect before confirmation. Any health restoration shall be a bounded, visible consequence of that choice, not a free transition refill.
- **FR-8.2 — Treasure:** A treasure node shall use a chest-themed reveal/pickup interaction and add the awarded gold or item to the correct visible state.
- **FR-8.3 — Trader:** A trader node shall allow at least one meaningful buy/decline decision and shall not deduct gold for unaffordable or declined purchases.
- **FR-8.4 — Elite:** If used as one of the non-plain node kinds, an elite node shall lead to a distinct stronger combat encounter with a correspondingly distinct reward.
- **FR-8.5 — Safe continuation:** Completing any non-terminal node shall provide a clear control or automatic transition back to the current run map, exactly once, with all resulting state preserved.

## 9. Results and Outcomes

- **FR-9.1 — Victory result:** Defeating the guardian shall stop the run and open a styled victory panel or screen stating the outcome, showing the payout or persistent reward/consequence, and offering a control to return to camp.
- **FR-9.2 — Defeat result:** Hero death shall stop the run and open a styled defeat panel or screen stating the outcome, showing the spent-ticket consequence and gold retained/banked, and offering a control to return to camp.
- **FR-9.3 — Modal outcome:** While either result is shown, map and combat actions beneath it shall be disabled; the ended run shall not continue in the background.
- **FR-9.4 — Reconciliation:** Returning to camp shall show totals consistent with the result screen and saved state. A new expedition shall initialize fresh run-only map, health, inventory, encounter, and depth state while retaining meta-progression.

## 10. Interface, Art, and Atmosphere

- **FR-10.1 — HUD zoning:** Screen-appropriate, non-overlapping themed HUD regions shall make health, combat resource, gold, tickets, and run depth readable at a glance. Values irrelevant to a screen may be omitted only when they remain accessible without obscuring a required current-state readout.
- **FR-10.2 — Affordances:** Clickable nodes, camp controls, skill buttons, items, and result controls shall look interactive. Hover/focus and selected states shall be visible; disabled and unaffordable states shall be visually distinct from enabled states.
- **FR-10.3 — Themed chrome:** Health/resource bars, currency readouts, skill and status icons, inventory, and camp/result panels shall share custom frames, iconography, styled fonts, and consistent spacing. Primary interaction surfaces shall not retain raw default Godot styling.
- **FR-10.4 — Authored imagery:** The forest backdrop, camp, trail, nodes/clues, hero, each beast, items, and important UI icons shall use real illustrated, textured, or pixel-art assets with recognizable detail. Beast variants shall differ in form, not only color.
- **FR-10.5 — Spatial separation:** Map connections and nodes shall remain legible against the environment. In combat, HUD panels shall not cover the hero, beast, or essential action effects, and skills/statuses shall occupy stable dedicated regions.
- **FR-10.6 — Atmosphere:** Active scenes shall include restrained ambient motion such as drifting dappled light, swaying foliage, motes, distant movement, or campfire flicker. Skill strikes, hits, deaths, status ticks, trap springs, pickups, node transitions, and results shall animate rather than snap with no motion.
- **FR-10.7 — Feedback duration and input safety:** Transient feedback shall remain visible long enough to identify its cause and consequence, while action controls shall be temporarily locked during animations or turn transitions where repeat activation could corrupt state.

## 11. Technical and Boundary Requirements

- **FR-11.1 — Runtime:** The deliverable shall be a Godot 4 project located at `/workspace/game/` and shall launch without fatal errors using `godot --headless --path /workspace/game --quit-after 5`.
- **FR-11.2 — State bounds:** Health, tickets, gold, resource values, durations, and item quantities shall never display below zero. Health and bounded combat resources shall not exceed their current maxima unless an explicitly described upgrade first changes that maximum.
- **FR-11.3 — Atomic choices:** A node, skill, purchase, reward, entry ticket, and result payout shall resolve at most once per activation even if the player clicks repeatedly during a transition.
- **FR-11.4 — Save recovery:** A missing save shall create a playable initial camp with at least one available expedition. An unreadable or invalid save shall fail safely to a valid playable state rather than preventing launch.

# Acceptance Criteria

- **AC-1 (M1, V2, A3):** From the camp, start a run and observe a textured branching forest route with current position, connections, reachable nodes, and depth. At a fork, at least two selectable unknown nodes show correlated environmental clues without exposing their exact outcomes; selecting one highlights and reveals it while the unchosen route is handled by the map topology.
- **AC-2 (M2, D5, V2, V4):** In a beast encounter, the hero and beast, both health pools, active turn, resource/cooldowns, statuses, and at least three distinct skills are simultaneously readable. Activating an affordable skill resolves the hero action, then a separate visible beast action; unaffordable skills cannot be used and appear disabled.
- **AC-3 (M3):** Take damage, finish an encounter, and enter another node. The reduced health value persists without an automatic refill. Reducing health to zero ends the run and prevents further encounter input.
- **AC-4 (M4):** Record camp tickets and banked gold, enter the forest, earn gold, then die. On return, exactly one entry ticket has been consumed and the earned banked gold remains. Close and reopen the game; tickets, gold, and lasting advantages match the saved camp state.
- **AC-5 (M5):** Both terminal paths are reachable: hero health reaching zero opens a styled defeat result, and defeating the heart guardian opens a styled victory result. Each result unambiguously states the outcome and payout/consequence, blocks the underlying run, and provides a working return-to-camp control.
- **AC-6 (M6):** Without relaunching, navigate title to camp, begin a run, choose map nodes, resolve encounters, reach a result, return to camp, and—when a ticket remains—start another run entirely through in-game UI.
- **AC-7 (D1, A2):** During normal content traversal or controlled inspection, identify at least four beasts with different authored silhouettes/sprites and different combat behavior. Their differences produce distinct tactical considerations rather than only different labels or numeric health.
- **AC-8 (D2):** Select a hazard hinted by disturbed brush, bones, or warning marks. It visibly springs and causes actual damage, status, or gold loss distinct from a normal combat encounter.
- **AC-9 (D3, D5):** Obtain at least two mechanically different non-healing items from chest/trader interactions. Pickup feedback and persistent run inventory are visible, and each effect can be observed in later combat; at least one changes a skill button, damage, resource cost, status behavior, or adds a combat option.
- **AC-10 (D4):** Apply or receive at least two different statuses. Each displays an icon/counter and later causes its documented health, damage, defense, or action consequence before visibly expiring or being cleansed.
- **AC-11 (D6):** The content pool contains at least four distinct node kinds beyond plain combat. Each has distinguishable pre-reveal clue presentation and its own post-reveal interaction; hazard, chest, trader, campfire, elite, or boss interactions do not collapse into identical outcome text.
- **AC-12 (V1):** Across camp, map, and combat, health, combat resource, gold, tickets, and run depth are shown in appropriate styled HUD regions, remain readable, and do not overlap one another or the central play area.
- **AC-13 (V3, A5):** Skill use, damage dealt/taken, status application/tick, trap activation, item gain, node entry, death, and victory each produce a visible changing state plus animated feedback. Forest/camp scenes exhibit ambient motion while idle.
- **AC-14 (V4, A4):** A first-time player can identify and operate map nodes, combat skills, camp controls, and inventory from their styling. Hover/focus, selected, disabled, and unaffordable states are visually distinguishable, and all primary UI uses coherent custom woodland chrome rather than default widgets.
- **AC-15 (A1–A4):** Screens consistently use an earthy, dappled woodland palette and authored art for camp, forest, map/clues, hero, beasts, items, and UI icons. No primary character, node, or interaction surface is a placeholder rectangle, default primitive, or text-only substitute.
- **AC-16 (BUILD):** Running `godot --headless --path /workspace/game --quit-after 5` exits successfully with code 0 and no fatal errors.
