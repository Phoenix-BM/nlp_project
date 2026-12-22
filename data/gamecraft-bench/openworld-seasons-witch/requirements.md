# Overview

Open-World Seasons Witch is a polished, shippable Godot 4 micro-game set in a small, interconnected valley. The player controls a witch who can transform the entire world between spring, summer, autumn, and winter. Seasonal changes are both visual and mechanical: they alter terrain, water, vegetation, sky color, available resources, and traversal routes.

The playable experience must connect exploration, seasonal puzzle solving, ingredient gathering, potion brewing, villager quests, reputation, and area unlocking in one uninterrupted game session. The visual presentation must use a coherent whimsical or storybook style rather than prototype art or default Godot presentation.

## Game Purpose

The game must deliver the fantasy of mastering four elemental seasons to help a community and open the valley. The player learns where and when resources appear, changes seasons in deliberate sequences to solve requests, brews useful potions, and earns enough reputation to enter previously blocked areas. The experience culminates beyond the mountain pass in a final challenge that requires use of all four seasons.

# Functional Requirements

## Application Flow and Title Screen

- The project must be implemented for Godot 4 at `/workspace/game/` and define a runnable main scene.
- Launching the game must first display a title screen rather than placing the player directly in the valley.
- The title screen must show the game name, **Open-World Seasons Witch**, in a flowing or magical type treatment.
- Its background must depict the game's setting using either four views/panels of the same valley in the four seasons or an equivalently detailed magical cottage scene. It must not be plain gray or a single solid-color fill.
- A clearly identifiable Play button must be surrounded or accompanied by seasonal iconography. Activating it must play a brief fade and then enter the playable valley.
- After Play, the title screen, exploration, season switching, quests, brewing, reputation progression, area unlocking, and final challenge must all be reachable without restarting the application.

## Player and Valley Exploration

- The player character must be visibly recognizable as a witch and support free movement through the connected playable valley.
- The valley must include five spatially distinguishable areas: village, forest, lake, mountain path, and farmland.
- Each area must have its own recognizable layout, illustrated or textured terrain, seasonal appearance, and at least one season-dependent interaction or traversal condition.
- The village must contain the quest-giving villagers and the witch's cottage. The cottage must contain the potion-brewing station and recipe book.
- The player must be able to travel between all currently unlocked areas without restarting. Paths that are progression-gated must visibly communicate that they are blocked and why or how they can be opened.
- The mountain pass and a deeper portion of the forest must begin inaccessible and become accessible through reputation progression. This does not prevent the initially accessible forest and mountain-path approach from being explored.

## Season Switching and World Transformation

- The player must be able to invoke a season-selection interface during valley gameplay. It must present exactly four identifiable choices: spring, summer, autumn, and winter.
- The interface should be radial; if another selection layout is used, all four choices must remain simultaneously visible and equally direct to select.
- Selecting a season must set it as the active season and trigger a smooth, multi-frame transition. The change must not occur as a single-frame swap.
- Every season change must visibly transform the entire currently visible world, including terrain treatment, water state or level, vegetation, and sky color. Each season must use a distinct but harmonious palette.
- Seasonal state must consistently affect all relevant regions and objects, not only the area where the spell was cast.
- Seasonal mechanics must be as follows:
  - **Spring:** plants grow or bloom and rivers fill. Spring growth and water must enable relevant gathering, crop, or traversal interactions while potentially covering or blocking routes affected by high water.
  - **Summer:** swamps or muddy wetlands dry into traversable ground and fruit ripens for gathering. Summer sun must advance the farmer's crops after spring rain.
  - **Autumn:** foliage drops, revealing at least one otherwise hidden route; autumn mushrooms appear; and wooden structures become weakened so an associated obstacle or puzzle can be changed or passed.
  - **Winter:** water freezes into walkable ice, enabling lake traversal and stone transport; ice crystals form; and at least one ice-cave entrance or route becomes available.
- Seasonal effects must enable or block traversal and puzzle solutions. They must not be cosmetic-only, and the player must be required to use multiple seasons to finish the game.

## Villagers, Quests, and Reputation

- Distinct villager characters in the village must visibly offer quests and communicate their current objective, required seasonal condition, and completion state through dialogue and/or a themed quest interface.
- At minimum, the following three independent quest lines must be playable:
  - **Farmer:** expose the farmland to spring rain first, then change to summer sun to finish the crops. Performing the seasons out of sequence must not complete the quest.
  - **Builder:** freeze the lake in winter so stone can be transported across the walkable ice.
  - **Healer:** gather an autumn mushroom while it is available and deliver it to the healer.
- Quest progress must respond to actual world state and player actions rather than season selection alone where gathering, transport, or delivery is required.
- Completing a quest must play a smooth visible celebration or completion animation, grant a communicated reward, and increase the player's displayed reputation.
- Completed quests must remain completed when the player changes seasons or moves between areas.
- Reputation must have functional thresholds that unlock both the deep forest and the mountain pass. Unlocking each area must remove or transform its blocker with a smooth animation and provide visible feedback that the area is now open.
- Newly unlocked areas must add meaningful content, collectively including new ingredients, further challenges or objectives, and seasonal interactions that require more than one season.
- Beyond the opened mountain pass, the player must encounter a final challenge whose completion requires demonstrated use of spring, summer, autumn, and winter. Its completion must provide an observable resolved/end state.

## Ingredients and Gathering

- The world must contain at least four distinct collectible potion ingredients, with at least one exclusive to each season:
  - a spring plant or flower that grows only in spring;
  - a fruit or berry that ripens only in summer;
  - a mushroom that appears only in autumn;
  - an ice crystal that forms only in winter.
- An ingredient must be gatherable only while its required season and any required area-access condition are active. No single season may expose all required ingredients.
- Gathering must add the item to a visible inventory or ingredient count and play a smooth multi-frame pickup animation and visible feedback; the ingredient must not disappear instantaneously without feedback.
- Gathered inventory must persist through season changes, area travel, quest interactions, and cottage entry so ingredients from different seasons can be combined.

## Potion Brewing and Recipe Book

- The witch's cottage must contain an interactable brewing station that opens a themed brewing interface.
- Brewing must require the player to select gathered ingredients. The interface must show the selected ingredients and whether the player owns sufficient quantities before the brew is confirmed.
- A valid combination must consume the specified ingredients, play a smooth multi-frame brewing animation, display the resulting potion, add it to the player's usable inventory or activate it, and record its recipe as discovered.
- Invalid or unavailable combinations must not consume ingredients and must provide visible feedback explaining that no potion can be brewed or that ingredients are missing.
- The game must support at least these three potions with distinct gameplay effects:
  - **Speed potion:** temporarily increases player movement speed by a clearly perceptible amount.
  - **Barrier potion:** grants a visible protective shield that prevents or absorbs at least one relevant hazard or obstacle effect.
  - **Creature charm potion:** visibly charms a creature and changes its behavior so it assists, becomes non-hostile, or permits progress.
- Potion effects must affect gameplay and have visible active-state feedback. Temporary effects must clearly indicate when they end; consumable effects must clearly show that they were applied.
- The cottage must provide an accessible, themed recipe book. It must list discovered ingredient combinations and their resulting potions, distinguish undiscovered entries without revealing their combinations, and update immediately after the first successful brew of a recipe.
- At least one quest or progression challenge must meaningfully use a brewed potion so brewing participates in the connected game loop rather than existing as an isolated activity.

## Presentation, Feedback, and Animation

- Terrain, seasonal variants, the witch, villagers, creatures, ingredients, potions, and interface panels must share one coherent storybook or whimsical art direction.
- Terrain must use textured or illustrated art rather than uniform color fields. The witch and villagers must be illustrated characters rather than solid-color geometric primitives, and villagers must be visually distinguishable from one another.
- Primary interfaces—including the title, season selector, quest display, inventory/brewing interface, recipe book, reputation display, and interaction prompts—must use deliberately styled panels, typography, buttons, icons, and states rather than raw default Godot controls.
- The game must provide persistent, readable indicators for the active season and current reputation. Contextual feedback must expose current quest objectives, inventory changes, potion effects, and locked-area requirements when relevant.
- Season transformation, ingredient gathering, potion brewing, quest completion, and area unlocking must each use a smooth multi-frame tween or sprite animation. Title-to-game and other scene transitions must use brief fades rather than hard cuts.
- Visual effects and interface overlays must preserve readability of the player, interactable objects, objectives, and controls in every season.

## State and Boundary Rules

- Selecting the already active season may replay harmless feedback, but must not duplicate resources, quest credit, rewards, reputation, or unlock events.
- Repeated interaction with a completed quest must not award its reward or reputation again.
- A collected finite ingredient spawn must not be collectible repeatedly without an explicitly communicated regeneration rule; changing seasons alone must not duplicate an already collected instance.
- A locked path must remain impassable until its reputation requirement is met. Once unlocked, it must remain unlocked through later season changes.
- Players must not be stranded by a seasonal transformation. They must retain access to season switching wherever a seasonal traversal state could otherwise trap them, or be moved safely to nearby traversable ground during the transformation.
- Interfaces must support canceling or closing without consuming ingredients, potions, quest items, or changing season unless the corresponding action was confirmed.

# Acceptance Criteria

- **BUILD — Project launch:** Running `godot --headless --path /workspace/game --quit-after 5` exits with code 0 and reports no fatal errors.
- **M1 — Four-season spell:** From valley gameplay, the evaluator can open the season selector, see spring, summer, autumn, and winter, select each one, and observe an animated whole-screen/world change to terrain, water, vegetation, and sky color.
- **M2 — Mechanical seasons:** The evaluator can walk on winter ice, observe spring plant growth and filled water, cross a summer-dried wetland and gather ripe fruit, and use autumn leaf fall to reveal a hidden path. These states demonstrably enable or block traversal or puzzle progress.
- **M3 — Complete brewing:** At the cottage, the evaluator can select owned ingredients, brew a potion with an animated visible result, use speed, barrier, and creature-charm effects in gameplay, and see successfully discovered combinations retained in the recipe book.
- **D1 — Valley breadth:** The evaluator can freely visit the village, initially accessible forest, lake, mountain-path approach, and farmland; each is visually distinct and contains unique seasonal visuals and interactions. Progression-gated subsections become freely traversable after unlocking.
- **D2 — Seasonal quests:** The farmer quest requires spring then summer, the builder quest requires winter lake ice, and the healer quest requires an autumn mushroom. Each can be completed, visibly rewards the player, and increases reputation exactly once.
- **D3 — Seasonal resources:** At least one distinct spring plant, summer berry/fruit, autumn mushroom, and winter ice crystal can be gathered only in its associated season, requiring season changes to obtain the full set.
- **D4 — Progression gates:** Reputation gained from quests visibly opens both a blocked deep-forest route and the mountain pass. The opened content contains new resources and multi-season challenges, and the mountain content leads to a final challenge requiring all four seasons.
- **V1 — Connected seasonal loop:** In one session, the evaluator can switch a season, observe the world transform, gather an ingredient available in that season, brew a gameplay-affecting potion, and use the resulting progression to complete a villager objective; every step has visible state feedback.
- **V2 — Connected complete loop:** Without restarting, the evaluator can move from the functional title screen into the valley, explore, switch seasons, help villagers, gather ingredients, brew and use potions, gain reputation, enter unlocked areas, and reach the final challenge.
- **A1 — Styled title:** Startup shows the game title in magical or flowing typography over a non-default illustrated seasonal valley or magical cottage background. The interactive Play button is clearly styled and fades into gameplay.
- **A2 — Coherent art direction:** All visible terrain variants, characters, UI, ingredients, and potions use a consistent whimsical/storybook language, with a distinct harmonious palette for each season and no unrelated photorealistic, neon, default, or placeholder-looking assets.
- **A3 — Finished visual assets:** Seasonal terrain is textured or illustrated, the witch is recognizable, villagers are visually distinct, and primary UI widgets are custom styled rather than default Godot controls or geometric placeholders.
- **A4 — Continuous animation:** Season changes, world transformations, brewing, quest completion, gathering, and area unlocks visibly animate over multiple frames; transitions between title/game or scenes fade, with none of these events presented as an instantaneous snap or hard cut.
