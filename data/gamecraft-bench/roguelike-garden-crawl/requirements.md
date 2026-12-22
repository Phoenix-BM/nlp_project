# Overview

Garden Crawl is a complete, shippable Godot 4 micro-game combining grid-based dungeon encounters, turn-based plant growth, seed-deck management, seasonal modifiers, and persistent greenhouse progression. The player is a gardener who plants allied flora on soil tiles while enemies advance across a garden-dungeon grid. A run proceeds through connected encounter and deck-management screens until the gardener is defeated or the final boss floor is resolved.

The game shall be playable and readable at 1280×720. Its presentation shall use a coherent garden-over-dungeon-stone aesthetic, authored illustrated or pixel-art assets, themed interface chrome, animation, and effects rather than default Godot controls or untextured geometric placeholders as the primary presentation.

## Game Purpose

The player shall build and refine a seed deck, spend limited energy to establish plants, and exploit plant roles and seasonal conditions to stop enemies before they reach the gardener. Individual decisions shall include where and when to plant, which seed to play or retain, which reward to draft, which card to compost, and which greenhouse seed bonus to carry into later runs.

# Functional Requirements

## 1. Application and Run Flow

- The project shall run in Godot 4 and launch without fatal errors.
- On launch, the game shall display a styled title screen containing the name **Garden Crawl** and artwork of a garden growing over dungeon stones. It shall provide an explicit control to start a run and access the persistent greenhouse.
- Starting a run shall create a starter deck containing exactly 8 basic seed cards and apply any earned greenhouse starting bonuses.
- A run shall flow without an application restart through title screen → floor encounter → post-floor draft/compost screen → any applicable season-change presentation → next floor.
- The final floor shall be a boss encounter that presents a visibly and mechanically distinct final challenge. Defeating it shall end the run successfully; the gardener's health reaching zero at any point shall end the run in defeat.
- Both victory and defeat shall lead to a results screen. The results screen shall show the run's floors cleared, plants grown, enemies defeated, seeds collected, and seasons experienced, and shall provide a route back to the title/greenhouse flow.

## 2. Turn-Based Grid Encounter

- Each floor shall display a grid containing identifiable soil tiles. The gardener shall begin on one side and enemies shall enter or begin on the opposite side, with enemy movement directed toward the gardener.
- The encounter shall operate in discrete turns. On player turns, the player shall be able to inspect the seed hand, select an affordable seed, select a valid unoccupied soil tile, and plant it. The interface shall prevent or reject placement on invalid, occupied, or otherwise non-plantable tiles without spending the card or its energy.
- Planting shall consume the selected seed's displayed energy cost. A seed whose cost exceeds current energy shall not be playable. Current and available energy shall be continuously visible.
- The seed system shall use a deck, draw/hand state, and discard or equivalent recycle state. The player shall draw seeds each turn so that deck composition directly controls which planting options become available.
- Advancing a turn shall resolve growth, mature plant effects, enemy actions, damage, healing, energy generation, deaths, and win/loss checks in a deterministic, legible order. The game shall not accept encounter actions while resolution feedback is playing.
- Enemies shall move toward the gardener according to their movement behavior. A non-flying enemy shall not pass through a blocking plant. When an enemy reaches the gardener, it shall deal damage to the gardener.
- The floor shall be cleared when its required enemy wave has been defeated. The player shall be able to defeat, delay, or reroute threats using plants before those threats reach the gardener.

## 3. Plant Growth and Effects

- Every planted seed shall progress over turns through three visibly distinguishable states: **sprout → mature → active**. “Active” shall visibly communicate the plant's effect resolution; after resolving, a persistent plant shall remain available for later activations according to its defined cadence.
- Each seed card shall display at least its plant identity, energy cost, growth time, effect, and relevant seasonal bonus or penalty. The planted version shall expose enough status feedback to determine its current stage and progress toward maturity.
- The game shall contain at least 8 distinct seed/plant types. They shall differ meaningfully in growth time, effect, and/or seasonal interaction, and shall use genuinely distinct authored art rather than only labels or palette swaps.
- The plant roster shall include, at minimum, these four functional roles:
  - an energy plant represented by a sunflower, which generates energy each turn after maturing;
  - an attack plant represented by a thorn bush, which damages adjacent enemies after maturing;
  - a wall plant represented by a vine wall, which occupies a tile and blocks applicable enemy paths after maturing;
  - a healing plant represented by a healing bloom, which restores gardener health after maturing, without exceeding maximum health.
- The remaining plant types shall add mechanically distinct choices through differing growth times, targeting, effects, or seasonal bonuses; they shall not merely duplicate another plant with a cosmetic rename.
- Effects shall provide immediate authored feedback: plants pulse or animate on activation, attacks show impact particles and damage feedback, healing and energy gains are visibly attributed to their source, and blocked movement is apparent.

## 4. Enemy Content and Combat Rules

- The game shall include at least 4 visually and mechanically distinct enemy types with different combinations of speed, health, and ability. The roster shall include:
  - a fast runner that advances more quickly than standard threats;
  - an armored tank with comparatively high durability;
  - a flyer that can cross or ignore vine-wall blocking;
  - a spawner that creates additional enemy threats while alive.
- Enemy art and animation shall make each archetype recognizable without depending only on color or a text label. Enemies shall have visible walk/movement animation and clear hit, attack, and defeat feedback.
- Plant attacks shall reduce enemy health and remove defeated enemies from play. Enemy and plant interactions shall preserve each archetype's stated rules, including wall blocking for applicable enemies and wall bypass for flyers.
- Floor compositions shall use enemy differences to require more than one plant strategy; later or boss encounters shall not consist solely of cosmetically varied copies of the same behavior.

## 5. Health, Energy, and Encounter HUD

- The encounter HUD shall continuously show gardener current and maximum health, current energy, the current floor, the current season, and the playable seed hand.
- The grid shall clearly communicate soil boundaries, valid placement targets when a seed is selected, occupied tiles, plant growth stages, mature activations, enemy positions and movement, and the gardener's location.
- Damage to the gardener shall update health with visible impact feedback. Health reaching zero shall immediately prevent further gameplay input and transition to the results flow after defeat feedback completes.
- The energy display shall update when energy is spent or generated, and shall visibly distinguish playable from unaffordable cards.

## 6. Seasons

- The four seasons shall occur in the repeating order **spring → summer → autumn → winter**. The season shall change after every 3 completed floors.
- The current season shall always be visible during an encounter. A season change shall receive a dedicated visual transition before the next floor and shall transform the environment, terrain treatment, palette, and seasonal indicator.
- Seasons shall apply observable gameplay modifiers:
  - spring increases plant growth speed;
  - summer strengthens attack-plant damage;
  - autumn grants bonus harvest/resource yields;
  - winter slows plant growth.
- Seasonal growth changes shall be reflected in the displayed growth progression; attack and resource changes shall be reflected in their displayed or resolved values. Seasonal effects shall apply consistently to all affected plants and shall not be purely cosmetic.

## 7. Drafting, Composting, and Deck State

- After each cleared non-final floor, the draft screen shall offer exactly 3 distinct new seed choices. Each choice shall show its art, role/effect, growth time, energy cost, rarity, and seasonal interaction.
- Selecting one offered seed shall add it to the run deck and increment the run's seeds-collected statistic. The selection shall remain reflected in subsequent draws.
- The post-floor screen shall provide a compost action that lets the player inspect the current run deck, select an unwanted seed, confirm removal, and permanently remove that seed for the remainder of the run. Cancellation shall leave the deck unchanged.
- Draft rarity shall scale with depth so deeper floors can offer higher-rarity seeds more often or unlock higher-rarity offers. Rarity shall correspond to a meaningful mechanical difference and shall be visibly indicated.
- The player shall be able to continue only after resolving or explicitly skipping the available post-floor choices supported by the interface; the resulting deck state shall carry into the next encounter.

## 8. Persistent Greenhouse

- The game shall provide a themed greenhouse screen where the player can place eligible collected/unlocked seeds into greenhouse planting slots and inspect the starting bonus supplied by each planted seed.
- Greenhouse plants shall provide small, explicit bonuses at the start of future runs, such as a modest health, energy, growth, or starting-deck benefit. Each bonus shall state its exact effect in the UI and shall be applied when a new run is initialized.
- Greenhouse slot contents and associated progression shall persist between runs and after closing and relaunching the game. Saving shall occur when greenhouse state changes; missing or invalid save data shall fall back to a valid empty/default greenhouse rather than preventing play.
- Greenhouse state shall not be erased by an individual run's victory or defeat.

## 9. Visual, Audio, and Interaction Presentation

- Title, encounters, seed cards, draft/compost, greenhouse, season transition, and results shall share coherent typography, frames, buttons, icons, and a natural garden-dungeon palette that shifts by season.
- Soil, stone, plants, enemies, gardener, effects, and controls shall remain distinguishable at 1280×720 without overlap or clipped essential information. Text and icons shall have sufficient contrast against seasonal backgrounds.
- Every plant type shall have distinct authored visuals for sprout, mature, and active presentation. Enemies shall have authored character art. Seasonal terrain shall use authored visual variants, not only a flat background-color change.
- Primary interface components—including health, energy, seed hand, season indicator, draft choices, compost controls, greenhouse slots, and results—shall use themed widgets rather than raw default Godot styling.
- Seeds shall animate when sprouting, mature plants shall pulse or animate when activating, enemies shall animate while moving, season changes shall include a visual effect, and combat shall produce impact particles or an equivalent authored effect. State changes shall also remain understandable if audio is unavailable.

# Acceptance Criteria

- **AC-BUILD (BUILD):** Running `godot --headless --path /workspace/game --quit-after 5` exits with code 0 and no fatal errors.
- **AC-M1 (M1):** In a floor encounter, an affordable seed can be planted only on a valid soil tile, its energy cost is deducted, and its authored visual progresses through sprout, mature, and active states over turns.
- **AC-M2 (M2):** Mature sunflower, thorn bush, vine wall, and healing bloom demonstrably generate energy, damage adjacent enemies, block applicable enemy paths, and restore gardener health, respectively.
- **AC-M3 (M3):** Enemies advance from the side opposite the gardener, damage the gardener on arrival, and can be killed or obstructed by the relevant plants.
- **AC-M4 (M4):** A new run begins with 8 seeds; seeds are drawn during turns; a drafted seed appears in later deck draws; and a composted seed no longer appears in that run.
- **AC-M5 (M5):** Completing each group of 3 floors advances the visible season in the defined cycle, and spring growth, summer attack, autumn resource, and winter growth modifiers each produce observable numeric or timing changes.
- **AC-D1 (D1):** At least 8 plant types are available, with meaningful mechanical differences and distinct authored sprout, mature, and active visuals.
- **AC-D2 (D2):** At least 4 authored enemy archetypes are present: a fast runner, armored tank, wall-ignoring flyer, and spawner; their speed, durability, or special behavior is observably different.
- **AC-D3 (D3):** A cleared non-final floor leads to 3 distinct seed offers and a working compost flow, and deeper-floor offers demonstrate increased access to higher rarities.
- **AC-D4 (D4):** A greenhouse seed can be assigned to a slot, its stated bonus affects a subsequent run, and the slot remains assigned after an application relaunch.
- **AC-D5 (D5):** The run includes a distinct final boss floor, and both run outcomes lead to a results screen listing floors cleared, plants grown, enemies defeated, seeds collected, and seasons experienced.
- **AC-V1 (V1):** Launch displays the game name over authored garden-and-dungeon-stone title artwork with themed controls rather than entering gameplay directly.
- **AC-V2 (V2):** A tester can progress from title to encounter, then draft/compost, observe a season transition when due, and enter the next floor without restarting the application.
- **AC-V3 (V3):** During play, a tester can identify soil tiles, legal placement feedback, every planted growth stage, plant activation effects, enemy positions, gardener health, energy, hand contents, and current season.
- **AC-V4 (V4):** At 1280×720, essential play elements remain unclipped, readable, and visually separable across all four seasonal treatments.
- **AC-A1 (A1):** All screens use a consistent authored garden-dungeon art direction and a natural palette with recognizable seasonal shifts; placeholder/default presentation does not dominate any primary screen.
- **AC-A2 (A2):** Plants use distinct stage art, enemies use distinct character art, and terrain has authored seasonal variants rather than colored squares or flat programmatic substitutes.
- **AC-A3 (A3):** Health, energy, seed hand, draft, season, compost, greenhouse, and results UI use consistent themed chrome and do not appear as raw default Godot controls.
- **AC-A4 (A4):** A playthrough visibly demonstrates seed growth animation, mature-plant activation animation, enemy movement animation, season-transition effects, and combat impact feedback.
