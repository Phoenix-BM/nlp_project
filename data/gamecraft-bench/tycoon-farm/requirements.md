# Overview

*Tycoon: Village Farm* shall be a complete, playable 2D village-farm tycoon built in Godot 4 and located at `/workspace/game/` in the implementation environment. It shall present a polished cozy-pastoral vertical slice in which the player develops an inherited farm over multiple finite-stamina days. The core loop is to prepare soil, plant and water crops, sleep to advance crop growth, harvest produce, sell it, and reinvest the proceeds in seeds and persistent farm progress.

The game shall emphasize gentle resource pressure rather than catastrophic failure. A player may lose the benefit of an underused day or leave crops stalled by failing to water them, but shall not permanently lose the farm. Player actions, farm state, inventory, economy, day transitions, and bedtime saves shall form one connected system rather than isolated demonstrations.

## Game Purpose

The game shall deliver the satisfaction of transforming a small, initially sparse homestead into a colorful and productive farm one tile and one morning at a time. Each day shall require choices about how to allocate limited stamina among farming, commerce, fishing, and progression. Sleeping shall be the sole means of advancing the day and crop growth, and the next-morning reveal of newly advanced or mature crops shall be a central reward.

# Functional Requirements

## 1. Application Flow and World Navigation

- **FR-1.1 — Launch:** The Godot project shall launch successfully with `godot --headless --path /workspace/game --quit-after 5`, exit without fatal errors, and also support normal interactive play.
- **FR-1.2 — Title screen:** On interactive launch, the game shall show a themed title screen with **New Farm** and **Continue** controls. Continue shall be disabled or shall clearly report that no save exists when no saved morning is available.
- **FR-1.3 — New Farm:** New Farm shall initialize a playable starting state containing a player character, a modest amount of gold, starter seeds, full stamina, day 1, and a sparse farm with enough usable soil to complete the farming loop. Starting values shall be internally consistent and visible through the HUD or inventory.
- **FR-1.4 — Connected flow:** Without restarting the executable, the player shall be able to move from the title screen into gameplay, visit the farm/field, farmhouse, shop or shipping area, and waterside, sleep, and begin the next day.
- **FR-1.5 — Regions:** The world shall contain at least three visually and spatially distinct playable regions. The required set is: (a) farm/field, (b) farmhouse interior, (c) shop or dedicated shipping area, and (d) waterside. Each region shall have its own layout, illustrated props, and reachable entrance, exit, movement boundary, or clearly presented transition; a text label or popup alone does not constitute a region.
- **FR-1.6 — Traversal:** The player shall move through playable regions using documented keyboard and/or controller input. Solid scenery, buildings, fences, water outside the fishing interaction, and other blocked objects shall prevent traversal. Entry and interaction prompts shall appear when relevant.
- **FR-1.7 — Menus:** The player shall be able to pause or open a menu and return to the title or quit. Returning to the title or quitting during a day shall not silently save that day's uncommitted changes.

## 2. Player State, HUD, and Controls

- **FR-2.1 — Persistent HUD:** During gameplay, stable, non-overlapping HUD areas shall show the current day, current and maximum stamina, gold, selected tool/action, selected seed where applicable, and relevant seed/crop/fish inventory counts.
- **FR-2.2 — Inventory:** The game shall provide an inventory view that distinguishes each seed, harvested crop, fish or secondary-activity reward, and applicable supplies with names, finite quantities, and authored icons.
- **FR-2.3 — Action selection:** The player shall be able to select the tools/actions required for tilling, planting, watering, harvesting/interacting, and fishing. The current selection and the targeted tile or object shall be visibly identifiable before activation.
- **FR-2.4 — Context feedback:** Valid nearby interactions shall display concise prompts. Successful actions shall produce a visible cue in addition to changing state; invalid actions shall produce a visible refusal message or effect explaining the immediate cause, such as insufficient stamina, missing seeds, invalid soil, immature crop, or insufficient gold.
- **FR-2.5 — Readability:** HUD, inventory, shop, prompts, menus, and summaries shall use themed panels, custom-styled controls, clear hierarchy, adequate contrast, and spacing that does not obscure critical playfield information. Debug text and naked default Godot controls shall not be used as the final interface.

## 3. Farm Tiles and the Crop Loop

- **FR-3.1 — Tile states:** Farm tiles shall maintain persistent state sufficient to distinguish non-tillable/blocked ground, untilled tillable soil, tilled dry soil, tilled watered soil, planted crop type, crop growth stage, and mature crop. Harvesting shall return the tile to an empty tilled state unless a crop is explicitly implemented as regrowing.
- **FR-3.2 — Tilling:** Using the till action on an eligible untilled tile shall change it to tilled dry soil and consume stamina. Tilling an ineligible, blocked, or already tilled tile shall not consume items or alter the tile and shall show refusal feedback.
- **FR-3.3 — Planting:** Using a selected seed on an empty tilled tile shall consume exactly one matching seed, place that crop at its first visible stage, and consume stamina. Planting shall fail with feedback on untilled, occupied, or blocked ground or when the matching seed count is zero.
- **FR-3.4 — Watering:** Watering a planted, non-mature crop shall mark that tile watered for the current day and consume stamina. Wet soil shall remain visibly different from dry soil for the rest of that day. Invalid or redundant watering shall not create crop progress and shall provide feedback.
- **FR-3.5 — Overnight growth:** Crops shall never advance growth stages immediately or with real elapsed time during a day. On sleeping, each eligible crop watered during the ending day shall advance by one growth unit or stage according to its crop definition. Unwatered crops shall remain at their current stage. Watered flags shall reset for the new day.
- **FR-3.6 — Maturity and harvest:** A crop reaching its configured growth duration shall display a visually distinct mature stage. Harvesting a mature crop shall remove or reset the plant as defined, add its configured finite yield to inventory, consume stamina, and display item-gain feedback. An immature crop shall not be harvestable.
- **FR-3.7 — Crop diversity:** At least three named crop types shall exist. Each shall have distinct seed and growth-stage artwork and shall differ functionally from the others in at least one of seed price, days to mature, sell value, or harvest yield. All three shall be distinct shop and inventory entries, and at least two shall be readily obtainable and usable within normal play.

## 4. Stamina and Day Cycle

- **FR-4.1 — Finite resource:** The player shall begin each morning with a defined maximum stamina. Meaningful actions—including tilling, planting, watering, harvesting, and fishing, plus any other action designated by the game as strenuous—shall deduct a visible, positive stamina cost.
- **FR-4.2 — No passive refill:** Stamina shall not regenerate while the player remains in the current day. Moving and navigating menus need not consume stamina.
- **FR-4.3 — Exhaustion:** An action whose cost exceeds remaining stamina shall be blocked before modifying tiles, inventory, gold, or rewards, and shall produce clear exhaustion feedback. Zero stamina shall therefore constrain the player's choices without causing game-over or permanent loss.
- **FR-4.4 — Sleep:** Interacting with the farmhouse bed shall request confirmation before ending the day. Confirmation shall advance the day number once, process crop growth, restore stamina to its morning maximum, reset daily tile flags, calculate the ending day's results, and establish the next morning.
- **FR-4.5 — Day summary:** The sleep transition shall display a styled day-end or morning summary containing the completed/new day and meaningful results such as earnings, items sold, crops advanced or matured, or unlocked progress. The transition shall use an authored fade, tween, or equivalent motion rather than an unexplained hard cut.

## 5. Economy, Shop, and Selling

- **FR-5.1 — Gold:** Gold shall be a persistent numeric resource visible during gameplay. All purchases shall subtract their displayed cost, and all sales shall add their displayed proceeds.
- **FR-5.2 — Shop:** The distinct shop region shall offer at least the three crop seed types and any implemented supplies. Every listing shall show an icon, item name, price, and quantity or purchase action. A successful purchase shall visibly decrease gold and increase the correct finite inventory quantity.
- **FR-5.3 — Purchase boundaries:** A purchase shall fail without changing state when the player lacks enough gold or inventory capacity, if capacity is implemented. The interface shall state the reason.
- **FR-5.4 — Selling:** A shop counter or shipping bin shall allow harvested crops and the fishing reward to be sold from inventory. The player shall choose an item and supported quantity, or deposit items into a clearly represented shipping flow. Completion of the sale—immediate or at bedtime, as communicated by the interface—shall decrease the relevant inventory count and increase gold by the configured unit value multiplied by quantity.
- **FR-5.5 — Closed loop:** Proceeds from harvested crops or fishing shall be spendable on seeds/supplies that return to inventory and can be used in subsequent farming actions. Economy labels without corresponding state changes shall not satisfy this loop.
- **FR-5.6 — Transaction feedback:** Buying and selling shall provide visible item/gold change feedback, such as animated counters, item cards, floating values, or confirmation messages.

## 6. Secondary Activity: Fishing

- **FR-6.1 — Fishing location:** The waterside shall include a visibly marked fishing spot reachable through normal navigation and recognizable through water animation, a dock/bank prop, and a contextual interaction cue.
- **FR-6.2 — Fishing interaction:** Activating fishing at the valid spot shall initiate a distinct interaction with its own visible action state or brief timing/response sequence; it shall not be an uncontextualized button that directly grants gold.
- **FR-6.3 — Cost and reward:** A completed fishing attempt shall consume stamina and may yield a visually represented fish item according to clearly communicated success/failure behavior. A caught fish shall enter finite inventory and be sellable for gold. Insufficient stamina or use away from the fishing spot shall block the attempt with feedback.
- **FR-6.4 — Art and motion:** Fishing shall use authored player/tool, water, and fish/reward visuals plus visible motion or effects that distinguish it from farming.

## 7. Multi-Day Progression

- **FR-7.1 — Persistent goal:** The game shall contain at least one meaningful persistent progression system beyond repeating the base crop cycle, such as field expansion, a tool upgrade, crop unlock, or permanent homestead improvement.
- **FR-7.2 — Requirement and effect:** Each progression purchase or unlock shall state its cost or condition and its gameplay effect. Completing it shall visibly change the farm, available content, efficiency, capacity, or playable area and shall persist across subsequent days and reloads.
- **FR-7.3 — Continued motivation:** At least one progression goal shall require resources earned through ordinary play across crop farming and/or fishing and shall be realistically reachable over multiple days in the vertical slice. Day summaries or shop presentation shall communicate progress toward it.
- **FR-7.4 — Farm transformation:** Progression and accumulated crops shall allow the homestead to become visibly fuller and more colorful than its initial state; persistent improvements shall use authored artwork rather than only changing a number.

## 8. Save and Load Rules

- **FR-8.1 — Save boundary:** The game shall save only the committed morning state created after a completed sleep transition. The saved state shall include at minimum day, gold, stamina/morning maximum, inventory quantities, every farm tile and crop state, crop definitions needed to resume growth, and persistent upgrades/unlocks.
- **FR-8.2 — Atomic bedtime commit:** The next-morning state shall be written only after overnight processing is complete, so loading cannot produce a partly advanced day.
- **FR-8.3 — Continue:** Continue after returning to the title or relaunching shall restore the most recently saved morning with the same day, gold, inventory, tile/crop states, and progression state.
- **FR-8.4 — Mid-day abandonment:** Actions performed after the last saved morning shall remain playable in memory but shall not overwrite the save. Quitting or returning to title before sleeping, then choosing Continue, shall restore the last saved morning and discard those uncommitted mid-day changes.
- **FR-8.5 — New save replacement:** Starting New Farm when a save exists shall require confirmation that the existing farm will be replaced. The replacement shall not occur until the player confirms.

## 9. Visual and Audio Presentation

- **FR-9.1 — Art direction:** Title, farm, farmhouse, shop, waterside, player, crops, items, HUD, menus, and summaries shall share a warm, sunlit cartoon-pastoral visual language using greens, ochres, soft wood tones, and cohesive outlines, texture, scale, and lighting.
- **FR-9.2 — Authored environment:** Grass, soil, paths, water, farmhouse, fences, trees, shop/shipping objects, and region-specific props shall use finished illustrated or pixel-art assets with internal detail. Raw `ColorRect` scenery, untextured geometric blocks, default gray UI, and labels used in place of world art are not acceptable final visuals.
- **FR-9.3 — State legibility:** At gameplay scale and without text labels, the player shall be able to distinguish untilled, tilled, watered, planted, growing, mature, harvested/empty, blocked, and non-tillable tiles, as well as the bed, shop/bin, entrances, and fishing spot.
- **FR-9.4 — Gameplay sprites:** The player shall be a recognizable authored character sprite. Each crop shall have visibly distinct authored growth stages; shop and inventory entries shall have matching item icons. At least one player movement animation and one action animation shall be present.
- **FR-9.5 — Durable feedback:** Tilled soil, wetness, planted crops, and harvested tiles shall remain visibly changed for as long as their underlying state persists. Failed actions shall have a visible refusal cue; successful farming, purchases, sales, growth, and rewards shall use effects or animation as well as counter changes where applicable.
- **FR-9.6 — Motion polish:** Major menus and region/day transitions shall use fades, tweens, or equivalent authored motion. Button states, counter changes, crop growth reveal, player actions, and fishing shall provide responsive visual animation.

# Acceptance Criteria

The implementation is accepted when all of the following observable scenarios pass. Bracketed identifiers provide traceability to `tests/rubric.json`.

1. **Build and launch [BUILD]:** Running `godot --headless --path /workspace/game --quit-after 5` exits with code 0 and no fatal errors; interactive launch reaches the themed title screen.
2. **Complete farming cycle [M1, M3, V2, V3]:** From a new farm, the player walks to a valid field tile, tills it, plants a seed from finite inventory, and waters it. Each action visibly and durably changes the tile and deducts stamina. The crop does not advance during the day, advances only after sleep when watered, eventually becomes visibly mature, and can be harvested into inventory.
3. **Crop variation [D1, A3]:** The shop and inventory show at least three separately named and illustrated crops/seeds with differing functional data. In ordinary play, at least two types can be purchased or planted and display distinct growth-stage and mature art.
4. **Closed economy [M2, V3]:** Harvested produce can be sold through the shop or shipping bin; the correct inventory count decreases and gold increases. The resulting gold can buy seed; gold decreases, that seed count increases, and the seed can then be planted.
5. **Enforced exhaustion [M3]:** Repeated meaningful actions reduce stamina without passive recovery. At insufficient stamina, another action is rejected with visible feedback and no relevant state change. Sleeping advances exactly one day and restores full morning stamina.
6. **Day-bound save [M4]:** After sleeping, relaunching and choosing Continue restores the new day, gold, inventory, tile/crop states, and persistent progression. After making different mid-day changes and quitting without sleep, Continue instead restores the unchanged last saved morning.
7. **Connected navigation [M5, D2]:** In one execution, the player can go from title to a new or continued farm, visit the field, farmhouse, shop/shipping area, and waterside through working traversal/transitions, sleep, and resume on the next day. At least three regions have materially different layouts, props, and authored backgrounds.
8. **Fishing loop [D3]:** At the waterside fishing spot, the player receives a contextual cue and can perform a distinct visible fishing interaction that consumes stamina. A successful catch enters inventory and can be sold for gold; invalid or exhausted attempts are rejected with feedback.
9. **Persistent progression [D4]:** The player can inspect and work toward at least one multi-day upgrade, expansion, unlock, or permanent improvement. Meeting its stated condition produces a visible and functional persistent change that remains after sleep and Continue.
10. **HUD and interface [V1, V4]:** Throughout gameplay, day, stamina, gold, selected action/tool, and relevant inventory are readable in stable HUD areas. Title, inventory, shop, pause/menu, and day summary screens have clear hierarchy, styled controls, adequate contrast, no clipping, and do not cover essential gameplay information.
11. **World-state visuals [V2, A2]:** Side-by-side terrain and crop states are distinguishable at normal gameplay scale without explanatory labels. The farm, buildings, paths, fences, trees, soil, water, shop/bin, and region props are finished illustrated or pixel-art assets rather than flat placeholder geometry.
12. **Success and failure feedback [V3]:** Tilling, watering, planting, harvesting, buying, selling, and fishing each show observable successful feedback. At least one invalid farming action and one resource-limited action show an observable refusal cue without corrupting state.
13. **Cohesive presentation [A1, A3]:** Sampled title, farm, shop, waterside, crop, character, HUD, and day-summary views read as one authored cozy-pastoral game. The player, crops, and items use recognizable final-quality sprites/icons; crop variants are not merely tint swaps, and movement/action animation is visible.
14. **Polish and motion [A4]:** Title controls, HUD, inventory, shop, summary, and menus use custom styling. Navigation/day transitions, counter changes, crop growth reveal, and representative player actions use visible authored animation, tweening, or fades rather than only hard cuts and static default widgets.
15. **Gentle failure model:** Missing watering stalls a crop rather than destroying the farm; insufficient resources block the attempted action with explanation; there is no unavoidable catastrophic loss or game-over that prevents the multi-day accumulation loop.
