# Overview

Thunder Valkyrie is a complete, shippable 2D vertical-scrolling bullet-hell shoot-'em-up built in Godot 4. The game combines precise arcade dodging and automatic weapon fire with persistent progression between runs. Its playable loop is title screen → hangar → sector map → stage flight → boss encounter → results, all without restarting the executable.

The presentation must consistently use a bright, kinetic deep-space-neon style. Authored sprite or illustrated assets, custom themed UI, layered stellar backgrounds, animation, and particle effects must be used throughout; raw geometric placeholders, solid-color screens, and default Godot controls are not acceptable as the final presentation.

## Game Purpose

The player pilots a lone starfighter through dense, readable enemy bullet patterns, using smooth movement and a small glowing vulnerable core to locate safe paths. Successful runs earn gold and premium components, defeat bosses, and unlock later constellation stages. Between sorties, the player spends gold on persistent upgrades that materially alter survivability or weapon output in subsequent stages.

# Functional Requirements

## 1. Application and Game Flow

- **FR-1.1** The project shall be a Godot 4 game located at `/workspace/game/` when deployed and shall launch without fatal errors using `godot --headless --path /workspace/game --quit-after 5`. [BUILD]
- **FR-1.2** The game shall provide an end-to-end flow from the styled title screen to the hangar, sector map, flight gameplay, boss encounter, and results overlay without requiring an executable restart. [V1]
- **FR-1.3** The title screen shall show a cosmic backdrop, the game title, and a clearly identifiable control that proceeds to the hangar. [V1, A1, A3]
- **FR-1.4** After a run ends, the results overlay shall provide a clear route back into the between-sortie flow so another sortie can be prepared and launched without restarting the game. [V1]

## 2. Hangar, Loadout, and Persistence

- **FR-2.1** The hangar shall display the player's current gold and persistent loadout, including starfighter level, shield type, sub-weapon, and wingman. [D1]
- **FR-2.2** The hangar shall offer at least three purchasable upgrade slots. Collectively, the available upgrades shall include observable gameplay effects such as increased shield HP, altered projectile patterns, or additional weapon beams. [D1]
- **FR-2.3** Each upgrade shall display its identity, current state or level, cost, and resulting benefit before purchase. A purchase shall succeed only when the player has enough gold, deduct the stated cost exactly once, update the loadout immediately, and remain unchanged when funds are insufficient. [D1]
- **FR-2.4** Purchased upgrades shall affect the next sortie in actual gameplay rather than serving only as cosmetic or descriptive changes. [D1]
- **FR-2.5** Purchased upgrades and unlocked stages shall be saved to persistent storage and restored after closing and relaunching the game. Earned and spent gold shall remain consistent with that saved progression. [M5]

## 3. Sector Map and Stage Progression

- **FR-3.1** The sector map shall contain at least two selectable constellation stages. Each stage shall have a visually distinct stellar backdrop, a different enemy composition, and a different boss encounter. [D3]
- **FR-3.2** Initially unavailable stages shall be visibly marked as locked and shall not be deployable. Defeating a stage boss shall unlock the next stage and persist that unlock. [M4, M5]
- **FR-3.3** The player shall be able to select any unlocked stage and deploy into it from the sector map. [V1]

## 4. Player Controls and Weapons

- **FR-4.1** During flight, the starfighter shall move smoothly in response to either directional-key input or mouse position and shall never leave the visible play area. Movement shall not teleport the ship. [M1]
- **FR-4.2** Primary lasers shall fire continuously during active flight without requiring a fire-button input. [M1]
- **FR-4.3** Equipped sub-weapons and wingmen shall add visible flanking or additional fire according to the selected loadout. Their fire shall be visually distinguishable from the primary laser pattern. [D1]
- **FR-4.4** The starfighter sprite shall have a recognizable silhouette, continuously animated engine exhaust, and a small glowing core that clearly marks the only player-vulnerable hitbox. The collision area shall correspond to that core rather than the full ship artwork. [M3, V2, A2, A4]

## 5. Scrolling Stage and Enemy Waves

- **FR-5.1** Active stages shall scroll vertically over a layered parallax starfield containing multiple depth layers and nebula or stellar artwork. [M1, A2]
- **FR-5.2** Enemy interceptors shall enter from the top in recognizable geometric formations and shall use scripted, repeatable bullet configurations that travel downward into the player area. Enemy placement and fire direction shall not be purely random. [M2]
- **FR-5.3** At least three visually and functionally distinct enemy types shall appear across stage waves. They shall differ in authored ship design and in at least one gameplay property: HP, movement pattern, bullet configuration, or special behavior. Color-only variants with identical behavior do not satisfy this requirement. [D2]
- **FR-5.4** Player lasers shall damage enemies on contact; enemies whose HP reaches zero shall be destroyed and removed. Enemy bullets shall be removed when consumed by a damaging collision or when they leave the relevant play area. [M2, M3]
- **FR-5.5** Waves shall advance in a defined sequence toward the stage boss. The HUD shall expose the current wave number or equivalent stage-progress indicator. [V3]

## 6. Collision, Shield, and Run Failure

- **FR-6.1** An enemy bullet contacting the player's glowing-core hitbox shall reduce shield HP and produce an immediate hull flash, screen shake, or both. Projectiles outside the core shall not damage the player merely because they overlap non-vulnerable ship artwork. [M3, V4]
- **FR-6.2** Current shield HP shall be shown continuously in a stable HUD region and shall visibly decrease when damage is received. [M3, V3]
- **FR-6.3** When shield HP reaches zero, active gameplay shall stop and a defeat results overlay shall appear. It shall show at least the gold earned in that run and the number of waves survived. [M4]
- **FR-6.4** Destroyed enemies, spent projectiles, and the destroyed player entity shall cease participating in collision and shall be removed or transitioned out so they cannot cause repeated unintended effects. [M3]

## 7. Elite Enemies, Pickups, and Frenzy

- **FR-7.1** Capital-ship or elite enemies shall drop collectible red power crystals when destroyed. Ordinary enemies are not required to drop them. [D4]
- **FR-7.2** Contact between the player and a power crystal shall collect and remove the crystal, show a visible pickup effect, and activate frenzy. [D4, V4]
- **FR-7.3** While frenzy is active, the player's fire rate shall be exactly twice its normal value and nearby collectible pickups shall move toward the player for automatic collection. [D4]
- **FR-7.4** Frenzy shall be clearly communicated for its entire duration by both a stable HUD indicator and a pulsing visual aura or equivalent distinct effect around the player. When frenzy ends, fire rate and pickup behavior shall return to their normal values. [V3, A4]

## 8. Boss Encounters and Victory

- **FR-8.1** Each stage shall culminate in its own boss encounter. When the boss encounter begins, normal vertical scrolling shall lock until the encounter resolves. [D3, D5]
- **FR-8.2** Each boss shall have a visible, themed boss health bar and at least two distinct attack phases. A phase transition shall occur based on boss battle progress and shall visibly change the layered bullet patterns presented to the player. [D5, A3]
- **FR-8.3** Boss patterns shall combine multiple scripted bullet layers while preserving visually readable projectiles and navigable seams. [D5, V2]
- **FR-8.4** Reducing the boss's HP to zero shall stop the encounter, display a victory state distinct from defeat, unlock the next stage when one exists, and award premium components. The results presentation shall also communicate the run outcome and earned rewards. [M4]

## 9. Scoring, Gold, and HUD

- **FR-9.1** The game shall track score or gold during flight and shall award run gold through gameplay outcomes. Gold earned by the end of a run shall match the value reported on the results overlay and made available for later hangar purchases. [M4, V3]
- **FR-9.2** Throughout active gameplay, the HUD shall continuously show shield HP, score or gold, wave number or stage progress, and the active frenzy indicator. [V3]
- **FR-9.3** HUD elements shall occupy stable, non-overlapping screen regions, remain legible at 1280×720, and avoid obscuring the player's critical dodging area. [V2, V3]

## 10. Visual Readability, Feedback, and Presentation

- **FR-10.1** At 1280×720 during active play, the player ship, glowing hitbox, enemy ships, player lasers, enemy bullets, and red power crystals shall remain immediately distinguishable by silhouette, authored artwork, effects, and contrasting palette. Player and enemy projectiles shall not share the same visual treatment. [V2]
- **FR-10.2** Laser impacts shall create hit sparks or flashes, enemy destruction shall use a multi-frame explosion or particle burst, player damage shall create a hull flash or screen shake, and crystal collection shall create a pickup effect. [V4]
- **FR-10.3** Player lasers shall have visible travel trails; engine exhaust shall animate continuously; frenzy shall use a pulsing aura; and transitions between major screens shall use fades, wipes, or an equivalent animated transition rather than hard cuts. [A4]
- **FR-10.4** Starfields, ships, projectiles, explosions, UI panels, and menus shall share a coherent palette based on deep-space blues, neon plasma colors, and bright particle effects. [A1]
- **FR-10.5** The title screen, hangar, sector map, flight HUD, results overlay, and boss health display shall all use custom sci-fi presentation, including styled panels, borders, icons, glowing frames, or a themed font. Default unstyled Godot widgets and plain floating debug text shall not be visible in the shipped experience. [A3]
- **FR-10.6** The player, each enemy type, stage backdrops, bosses, loadout variants, and important pickups shall use real illustrated or sprite assets with distinct designs. Programmatic polygons, raw `ColorRect` elements, solid fills, and text labels alone shall not substitute for final gameplay or UI art. [M1, M2, M3, M4, D1, D2, D3, D4, D5, A1, A2, A3, A4]

# Acceptance Criteria

- **AC-1 — Build:** Launching the deployed project with `godot --headless --path /workspace/game --quit-after 5` exits successfully with code 0 and no fatal errors. [BUILD]
- **AC-2 — Complete loop:** From a fresh launch, a tester can navigate title → hangar → sector map, select an unlocked stage, play its waves, enter its boss encounter, reach either victory or defeat, view a results overlay, and return to the between-sortie flow without restarting. Victory and defeat are visibly distinct. [V1, M4]
- **AC-3 — Player mechanic:** In flight, directional keys or mouse position move the ship smoothly; the ship remains inside the screen; primary lasers fire without a firing input; and the illustrated scene continues to scroll behind it. [M1]
- **AC-4 — Combat and collision:** A tester can observe formation-based enemies firing scripted downward patterns, player lasers reducing enemy HP and destroying enemies, enemy bullets reducing shield HP only on contact with the small glowing core, and destroyed entities no longer colliding. [M2, M3]
- **AC-5 — Defeat reporting:** Allowing shield HP to reach zero stops the run and displays the correct run gold and waves survived. [M4]
- **AC-6 — Functional upgrades:** The hangar presents at least three purchasable upgrade slots. After purchasing and deploying, a tester can observe the promised difference in projectile pattern, shield HP, or additional beams; insufficient-gold purchases do not alter gold or loadout. [D1]
- **AC-7 — Persistence:** After buying an upgrade and unlocking a stage by defeating the preceding boss, closing and relaunching the game retains both the purchased upgrade and stage unlock. [M5]
- **AC-8 — Content breadth:** Across the game, a tester can identify at least three enemy types that differ in both authored design and behavior, and at least two selectable stages with different authored backdrops, enemy compositions, and bosses. Locked stages cannot be launched. [D2, D3]
- **AC-9 — Frenzy:** Destroying an elite produces a collectible red crystal. Collecting it produces pickup feedback, a visible frenzy indicator and pulsing effect, attracts nearby pickups, and measures as twice the normal fire rate for the active duration before returning to normal. [D4]
- **AC-10 — Boss:** Reaching a boss stops the background scroll, displays a boss health bar, and exposes at least two observably different layered bullet-pattern phases. Defeating it enters victory, awards premium components, and unlocks the next stage when applicable. [D5, M4]
- **AC-11 — HUD and readability:** At 1280×720, shield HP, score or gold, wave/stage progress, and frenzy state remain readable in non-overlapping HUD regions. The player, core hitbox, enemy types, friendly lasers, hostile bullets, and crystals are distinguishable during motion without pausing. [V2, V3]
- **AC-12 — Action feedback:** Laser hits produce sparks or flashes; enemy destruction produces multi-frame explosions or particle bursts; player damage produces a flash or shake; and crystal collection produces an effect. [V4]
- **AC-13 — Shippable presentation:** Every major screen uses cohesive cosmic-neon authored art and custom themed UI. The starfield shows parallax depth; the starfighter shows animated exhaust; lasers show trails; frenzy pulses; major scene changes animate; and no final-facing element relies on default widgets, debug text, plain polygons, or untextured solid-color placeholders. [A1, A2, A3, A4]
