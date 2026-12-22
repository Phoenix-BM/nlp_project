# Overview

Garden Ecosystem Keeper is a compact, complete garden-restoration management game for Godot 4. The player tends a small tile- or bed-based garden over a sequence of turns. Each turn presents competing demands for limited actions and water while plants grow, weather and seasons change, and plants, insects, pests, and habitats affect one another.

The game must be a polished, replayable vertical slice rather than a static garden scene or a click-to-grow prototype. Its central decision is how to compose and maintain a resilient ecosystem: the player must balance immediate plant survival and harvest against biodiversity, pollinator access, pest control, moisture management, seasonal rotation, and a restoration objective.

The visual tone must be gentle, colorful, and coherent while keeping the simulation easy to read. Beds, paths, soil, water, plants, insects, seasonal atmosphere, warnings, menus, and results must feel like parts of one authored garden.

## Game Purpose

The player's goal is to restore the chosen garden plot by building a diverse, healthy web of plants and habitats before garden collapse or the end of the run. Success is earned by meeting the run's stated restoration goal, such as reaching a target biodiversity score, completing a bloom festival objective, or establishing a full habitat chain. The player achieves this by selecting species for their ecological roles, spending scarce care resources, responding to weather, and arranging mutually beneficial beds rather than filling every tile indiscriminately.

A run must teach a readable early rhythm of planting, watering, waiting, and harvesting, then introduce ecosystem pressures and strategic escalation. By the late game, the garden should require simultaneous management of pollinator corridors, pests, moisture zones, biodiversity, and seasonal conditions. Both success and failure must explain how the player's garden composition and decisions produced the outcome and must invite replay with a different strategy.

# Functional Requirements

## 1. Application Flow and Run Setup

- **FR-1.1:** The game shall open on a themed title screen that identifies the game as **Garden Ecosystem Keeper** and provides a clear way to start a run.
- **FR-1.2:** Starting a run shall present at least one selectable restoration plot; if multiple plots are offered, each shall visibly communicate any differing layout or conditions before selection.
- **FR-1.3:** The game shall transition cleanly among title/setup, active garden, and result states. Navigation controls shall use consistent styling and shall not expose default, unthemed Godot controls.
- **FR-1.4:** A new run shall begin in a playable early-game state with moist soil, calm weather, a small initial seed selection, visible turn resources, and a stated restoration goal.
- **FR-1.5:** The player shall be able to restart or return to the title/setup flow after either a success or failure result.

## 2. Garden Board and Tile State

- **FR-2.1:** The active garden shall contain a readable set of selectable tiles or beds. Each usable tile shall track at minimum: occupancy, planted species when occupied, growth stage, moisture condition, and plant health.
- **FR-2.2:** A tile shall visibly distinguish empty soil from an occupied tile and shall visually communicate soil moisture, species identity, growth stage, health/stress, and any pest condition without requiring the event log.
- **FR-2.3:** Selecting a tile shall immediately display a visible selection highlight and enough contextual information to understand the tile's current state and valid actions.
- **FR-2.4:** The board shall include authored environmental composition beyond the usable cells, including paths or borders, garden props, soil texture, and at least one visible habitat or water feature. These elements shall not obscure playable tiles.
- **FR-2.5:** Plant and habitat identity shall be conveyed by designed sprites or icons with distinct silhouettes. Plants shall have visibly different art for meaningful growth stages; plain text, solid-color rectangles, and otherwise untextured primitive geometry shall not be the primary visual representation.

## 3. Planting, Growth, Care, and Harvest

- **FR-3.1:** The player shall be able to select a seed type and plant it in a valid empty tile. Planting shall consume the applicable action and seed/resource cost, immediately place a visible seedling or seed marker, and mark the tile occupied.
- **FR-3.2:** Invalid actions, including planting an occupied or unusable tile or spending unavailable resources, shall leave game state unchanged and provide immediate visible feedback explaining why the action is unavailable.
- **FR-3.3:** The garden shall include at least five mechanically distinct plant, seed, or habitat types. Their differences shall affect decisions through distinct combinations of needs, growth timing, yield, seasonal tolerance, pest response, companion effect, pollinator value, habitat role, or moisture preference.
- **FR-3.4:** Turns shall advance plant growth according to species needs and current conditions. A plant that receives suitable care and conditions shall progress through visibly distinct stages; unsuitable moisture, weather, pests, or seasonal conditions shall slow growth, reduce health or yield, or kill the plant.
- **FR-3.5:** The player shall have at least one consequential care action, including watering. Watering shall spend finite water and an action, visibly increase the target tile's moisture, and subsequently affect plant health or growth. Any additional care action such as mulching, pruning, or protection shall likewise have a visible state and mechanical consequence.
- **FR-3.6:** A mature harvestable plant shall be visually identifiable. Harvesting shall produce a visible and recorded yield or restoration benefit and update, clear, or rotate the tile according to the species' stated behavior.
- **FR-3.7:** A wait or end-turn action shall allow the simulation to advance after the player has finished spending actions. The game shall clearly distinguish player action resolution from end-of-turn ecosystem resolution.

## 4. Turn Economy and Scarcity

- **FR-4.1:** Each turn shall provide a finite action allowance. Planting and care actions shall consume actions, and the player shall be unable to perform action-costing commands when none remain.
- **FR-4.2:** Water shall be finite and displayed numerically or as a clearly segmented meter. Watering costs shall prevent the player from watering every threatened bed during at least some runs or events.
- **FR-4.3:** The HUD shall always show the current turn or time period, remaining actions, remaining water, current weather and season, biodiversity/restoration progress, selected tool or seed, and the active objective.
- **FR-4.4:** Resource depletion and other blocked states shall be indicated before or at the attempted action through disabled controls, cost indicators, warnings, or equivalent visible feedback.
- **FR-4.5:** End-of-turn resolution shall visibly update moisture, growth, health, pests, pollination, weather effects, resources, and objective progress in a consistent order so the cause of each material change is understandable.

## 5. Ecosystem Interactions

- **FR-5.1:** Garden composition shall affect outcomes. Diverse planting shall improve biodiversity/restoration progress, while repeated adjacent planting of the same species shall create a meaningful monoculture risk such as increased pest likelihood or faster pest spread.
- **FR-5.2:** The game shall implement at least one mechanically effective companion relationship. For example, positioning a deterrent herb near a vulnerable crop shall reduce aphid pressure. The relationship and its affected tiles shall be visually discoverable through hints, icons, highlights, or concise contextual text.
- **FR-5.3:** The game shall implement pollination. A visible pollinator actor shall move or visibly change location/state between relevant blooming plants or habitats, and a successful visit shall improve an observable plant outcome such as yield, fruiting, health, or objective progress.
- **FR-5.4:** Pollinator access shall depend on garden composition or spatial arrangement. Bloom corridors, pollinator-attracting plants, or habitats shall increase access, while isolated eligible plants may be ignored.
- **FR-5.5:** The game shall implement pests as visible non-plant actors or infestation markers. Pests shall emerge or spread under defined garden conditions, including monoculture risk, and shall visibly damage plant health, growth, or yield if not mitigated.
- **FR-5.6:** At least one beneficial insect, companion plant, habitat, or care action shall mitigate pests, providing the player with a prevention or recovery strategy rather than making infestation purely random.
- **FR-5.7:** At least one habitat or water feature shall participate mechanically in the ecosystem by supporting wildlife, pollinators, moisture control, biodiversity, or rainy-season performance. It shall not be decorative only.
- **FR-5.8:** Pollination, pest damage, companion benefits, and habitat effects shall be shown on the garden through movement, animation, trails, icons, sprite changes, or affected-tile indicators. Text notifications may supplement but shall not replace visual feedback.

## 6. Weather, Seasons, and Progression

- **FR-6.1:** Weather shall change during a run and shall have visible mechanical effects on the garden. The event set shall include conditions representing dry weather, frost, and rain or flooding, whether as individual events or seasonal patterns.
- **FR-6.2:** Dry weather shall reduce available moisture or increase water demand; frost shall threaten susceptible seedlings unless protected or seasonally suitable; heavy rain shall increase moisture and may flood low tiles while benefiting the pond or another water-dependent habitat.
- **FR-6.3:** Current weather and its gameplay effect shall be shown before the player commits the turn's scarce resources. When weather resolves, affected tiles shall display a visible change or effect.
- **FR-6.4:** Seasons shall progress during the run and shall change the garden's visual atmosphere as well as at least one strategic rule, such as species suitability, bloom timing, water behavior, frost risk, pest pressure, or harvest potential.
- **FR-6.5:** Progression shall introduce at least one new strategic option—such as a seed, habitat, or upgrade—and at least one harder condition, objective threshold, or event after the opening phase. These changes shall alter available decisions rather than appearing only as narrative text.
- **FR-6.6:** Newly introduced mechanics shall be explained at the moment they become relevant through concise hints or contextual guidance. Hints shall identify actionable relationships, such as companion planting or pollinator corridors, without requiring an external manual.
- **FR-6.7:** Event selection may be unpredictable, but event effects and resolution rules shall be consistent and readable. Randomness shall not conceal why a plant was helped or harmed.

## 7. Objectives, Success, Failure, and Results

- **FR-7.1:** Every run shall display a measurable restoration objective and its current progress. The objective shall depend on simulated garden state, such as biodiversity, bloom coverage, harvest, health, pollination, or habitat-chain completion.
- **FR-7.2:** Biodiversity shall be calculated from actual garden composition or ecological roles rather than from total plant count alone. Repeating one species shall not be as effective as maintaining multiple viable species or roles.
- **FR-7.3:** The run shall end in success when the stated restoration objective is met under its defined conditions.
- **FR-7.4:** The run shall end in failure when a clearly communicated terminal condition occurs, such as reaching the run limit without meeting the goal or suffering defined ecosystem collapse. Failure shall not occur without the player being able to see the threatening condition beforehand.
- **FR-7.5:** Success and failure shall use meaningfully different, themed result presentations.
- **FR-7.6:** The result screen shall report values derived from the completed garden, including at minimum biodiversity/restoration progress and overall garden health, plus at least one of harvest/yield, species composition, pollination, pest impact, or habitat completion.
- **FR-7.7:** A success result shall identify the achieved restoration outcome. A failure result shall identify the major state or interaction that collapsed or remained incomplete. Result metrics and explanations shall vary with player performance and shall not be fixed flavor text.

## 8. Feedback, Readability, and Presentation

- **FR-8.1:** The complete active-play interface shall be legible at 1280×720 with no overlap among the garden, plant state indicators, actors, resource HUD, objective, weather/season display, and controls.
- **FR-8.2:** Selecting a tool or seed shall visibly mark it as active. Hovered/selectable targets and the selected tile shall use distinct states, and an action shall provide immediate feedback on both its target and resource cost.
- **FR-8.3:** Healthy, dry, flooded, frost-threatened, wilted, pest-infested, and dead or failed states used by the simulation shall be distinguishable at a glance using clear combinations of plant/soil art, color shifts, animation, and icons. Small text or numbers alone are insufficient.
- **FR-8.4:** Growth, pollination, pest damage, weather impact, harvest, and objective gain shall each have visible feedback on or near the affected board area. Important changes shall remain visible long enough to understand before the next decision.
- **FR-8.5:** The game shall use a consistent authored palette, typography, icon style, spacing system, control treatment, and visual hierarchy across title, setup, active play, overlays, and results.
- **FR-8.6:** Seasonal palette shifts, weather effects, pollinator trails, pest warnings, and subtle garden motion shall make the scene feel alive without reducing state readability.
- **FR-8.7:** Illustrated or pixel-art assets shall be used for plants, habitats, insects, tools, soil, props, weather, and major interface frames. Programmatic solid fills or primitive shapes may support layout or effects but shall not constitute the primary art.
- **FR-8.8:** All essential commands shall be discoverable through visible controls or concise instructions, and the interface shall show clear labels or icons for their costs and purpose.

## 9. Technical and Runtime Requirements

- **FR-9.1:** The implementation shall be a Godot 4 project located at `/workspace/game/` in the evaluation environment.
- **FR-9.2:** The project shall launch its intended start scene and remain free of fatal startup or runtime errors when executed headlessly with `godot --headless --path /workspace/game --quit-after 5`.
- **FR-9.3:** A complete run from title screen through either result state shall be possible using the in-game interface without editor interaction.

# Acceptance Criteria

- **AC-1 (M1, V2, V3):** During a replay, the evaluator can select an empty bed, choose a seed, plant it, and observe the tile become occupied; after turns and care, soil moisture, growth stage, and plant condition visibly change.
- **AC-2 (M2, M4):** Watering immediately changes the target soil's visible moisture and later affects growth or health, consumes both water and an action, and is prevented when either resource is exhausted.
- **AC-3 (D1, A2):** At least five available plant/seed/habitat types have both visually distinct authored designs and documented mechanical differences that produce different planting or care decisions.
- **AC-4 (M3, D2, V3):** At least one pollinator visibly travels or changes state and improves an eligible plant outcome, while at least one visible pest damages a plant outcome; both effects can be attributed from board feedback without relying exclusively on a text log.
- **AC-5 (M3, D2):** A companion placement, bloom corridor, beneficial actor, or habitat visibly changes pollination, pest, moisture, yield, health, biodiversity, or objective progress compared with an otherwise unsupported plant.
- **AC-6 (M4, V4):** At least one weather or scarcity situation forces prioritization because the player cannot care for every threatened bed; neglected beds then show an observable stress, growth, health, yield, or survival consequence.
- **AC-7 (D3):** The run advances beyond its opening state by changing season or weather and unlocking or introducing a seed, habitat, upgrade, objective escalation, or harder event that requires a changed strategy.
- **AC-8 (V1, V2):** At 1280×720, the evaluator can simultaneously identify playable beds, selected tile, active seed/tool, remaining actions and water, weather, season, goal progress, plant states, visible pests, and visible pollinators without interface overlap.
- **AC-9 (V3, V4):** Growth, pollination, pest damage, and weather effects use visible board-level cues, and every simulated urgency state is visually distinct from a healthy state at a glance.
- **AC-10 (D4):** It is possible to reach both success and failure. Each produces a different result screen whose health, biodiversity/restoration, and other reported metrics are computed from that run; failure identifies what collapsed or remained incomplete.
- **AC-11 (A1, A2, A3):** The garden uses coherent authored imagery for plants, growth stages, insects, habitats, tools, soil, water, borders, paths, and props; it reads as a composed living garden rather than an abstract grid or a collection of labels and primitive shapes.
- **AC-12 (A4):** The title/setup, gameplay, transitions, and success/failure result screens share the same visual theme and support smooth, complete navigation into a run and back to replay.
- **AC-13 (BUILD):** Running `godot --headless --path /workspace/game --quit-after 5` exits with status 0 and produces no fatal errors.
