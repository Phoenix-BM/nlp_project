# Overview

Open-World Submarine is a polished, self-contained 2D exploration micro-game for Godot 4. The player pilots a recognizable submarine through a large ocean cross-section, where increasing depth changes visibility, scenery, encounters, and pressure risk. The connected progression loop is: launch from the surface, navigate and use sonar, discover and interact with underwater locations, manage oxygen and hull integrity, return to the surface, convert recovered cargo into salvage credits, purchase upgrades, and begin a deeper dive without restarting the game.

The implementation shall run as a Godot project at `/workspace/game/`. It shall launch successfully with `godot --headless --path /workspace/game --quit-after 5`, exit with code 0, and produce no fatal errors.

## Game Purpose

The game shall deliver the fantasy of descending into a dark and dangerous abyss to find wrecks, caves, rare resources, and strange creatures that are initially obscured by limited visibility. Sonar-driven discovery, oxygen depletion, depth-pressure damage, and the possibility of losing cargo shall create tension. Successful exploration shall earn persistent rewards that improve the submarine and unlock safer, longer, and deeper subsequent dives.

# Functional Requirements

## 1. Game Flow and Persistent Session State

- On launch, the game shall display a title screen before gameplay begins.
- The title screen shall present the game name in glowing bioluminescent lettering, a dark deep-ocean composition, visible rising-bubble animation, and an interactive Play button.
- Activating Play shall visibly transition from the title screen into the surface/dive state.
- The player shall be able to complete the entire loop in one connected session: leave the surface, navigate underwater, ping sonar, discover and interact with a location, acquire cargo or another reward, encounter oxygen and pressure risks, surface, sell recovered cargo, purchase an upgrade, and launch another dive.
- Surfacing, selling, upgrading, and relaunching shall not require an application restart or a return to disconnected showcase scenes.
- Salvage credits, purchased upgrades, upgrade effects, research progress, and cargo retained after a successful return shall persist across dives for the duration of the play session.
- Starting a new dive shall reset dive-specific conditions such as oxygen and hull integrity to the values determined by the currently purchased upgrades, while preserving persistent progression.

## 2. Submarine Navigation and Camera

- During a dive, directional player input shall move the submarine continuously and freely through the traversable 2D ocean cross-section. Movement shall not teleport the submarine between points.
- The submarine shall visibly change its facing or orientation to communicate its direction of travel.
- Propulsion shall animate over time while moving, using visible effects such as propeller motion, exhaust, bubbles, or a wake.
- The camera and world shall allow the player to travel from the surface into deeper layers and back again while maintaining a clear view of the submarine and its immediate surroundings.
- The ocean shall have defined traversable boundaries. Attempting to move beyond a boundary shall keep the submarine within the playable area without teleporting, crashing, or becoming permanently stuck.
- A clearly readable HUD shall remain available during exploration and shall show, at minimum, current depth, rated safe depth, oxygen, hull integrity, carried cargo relative to cargo capacity, and salvage credits.

## 3. Ocean Depth Layers

- Depth shall increase as the submarine moves downward, and the numeric or graduated depth display shall update continuously to match the submarine's vertical position.
- The ocean shall contain at least three spatially distinct depth layers:
  - a shallow reef layer using lighter blue water, reef or coral scenery, lower pressure risk, and shallow-water encounters;
  - a mid-depth layer using darker water, kelp and/or wreck scenery, wreck-focused discoveries, and increased isolation;
  - a deep abyss using navy-to-black water, bioluminescent elements and/or abyssal creatures, scarce ambient light, and the greatest pressure risk.
- Transitions between layers shall be visually evident through graded color and light changes rather than a uniform ocean fill.
- Each layer shall differ in both recognizable environmental content and gameplay risk or encounters; the layers shall not be cosmetic recolors containing identical content.
- Ambient visibility shall decrease with depth so that sonar and, when acquired, the headlight have meaningful value.

## 4. Active and Passive Sonar

- The game shall expose a discoverable player input for an active sonar ping.
- Each active ping shall produce one or more visible rings that expand outward from the submarine over time.
- Objects outside current visibility or not recently scanned shall remain concealed, indistinct, or substantially harder to identify; the ocean shall not expose all terrain, wrecks, caves, and creatures by default.
- When an expanding sonar wave reaches nearby terrain, wrecks, cave features, or creatures within the submarine's current sonar range, those contacts shall become visibly revealed or highlighted for a finite, readable period.
- The reveal shall identify contacts through their shapes and visual treatment, not solely through text labels. The reveal effect shall animate rather than switch between two static panels.
- Passive sonar shall show moving creature contacts as moving blips even when no active ping is in progress. Blip motion shall correspond to contact motion and shall be visually distinct from a static active-sonar radius.
- Active sonar range shall be a gameplay value used by contact detection, and purchasing sonar upgrades shall increase the actual reveal radius and the displayed pulse reach.

## 5. Discoveries and Interactions

- The ocean shall include multiple instances across at least three discoverable location or encounter types, with each type recognizable from its artwork without depending on a label:
  - **Sunken wrecks:** the player can approach or dock with a visibly damaged ship or submarine wreck and perform a salvage interaction that adds cargo, subject to cargo capacity.
  - **Underwater caves:** the player can enter or explore recognizable cave openings to collect rare minerals; at least one cave shall contain an air pocket that refills oxygen while the submarine occupies it.
  - **Coral or creature habitats:** the player can approach a recognizable coral habitat or strange moving creature and perform a photography/research interaction that records research progress and awards or makes available a research bounty.
- Interaction prompts shall appear only when the submarine is in the valid range or context for the relevant action and shall communicate the required input and resulting action.
- Completing a valid interaction shall change game state: salvage or minerals shall increase carried cargo, and successful photography shall update research/bounty progress. Repeating an already exhausted one-time discovery shall not grant unlimited duplicate rewards unless the game visibly presents it as replenished.
- Cargo collection shall respect the current cargo-hold capacity. When the hold is full, further cargo collection shall be prevented and the player shall receive visible feedback.
- Salvage collection, mineral collection, and successful photography shall each provide time-based audiovisual or animated visual feedback rather than only an instantaneous number change.
- Wrecks, caves, coral, and creatures shall use distinct silhouettes and environmental artwork; they shall not be represented as otherwise identical markers with different labels.

## 6. Oxygen and Recovery Failure

- Oxygen shall continuously decrease over time whenever the submarine is submerged.
- The oxygen gauge shall visibly change warning state at low oxygen, using an animated visual warning in addition to the changing numeric/bar value.
- Reaching the surface shall refill oxygen. Remaining in a cave air pocket shall also refill oxygen while the submarine is within the designated pocket.
- Oxygen capacity shall determine the maximum oxygen value and therefore the possible submerged duration; oxygen-tank upgrades shall increase that capacity in subsequent dives.
- When oxygen reaches zero, normal diving control shall be interrupted by a visible blackout and forced-ascent sequence.
- Oxygen failure shall remove some or all currently carried, unsold cargo before control is restored. The lost amount shall be communicated to the player.
- The forced ascent shall return the player to a valid surface state and allow the loop to continue rather than leaving the game in an unwinnable state.

## 7. Depth Pressure and Hull Integrity

- The submarine shall have a rated safe depth displayed on the HUD.
- While at or above the rated safe depth, depth pressure shall not apply ongoing hull-stress damage.
- Descending below the rated safe depth shall trigger a clear pressure warning and animated hull-stress feedback, and shall reduce hull integrity over time while the unsafe depth condition continues.
- Greater depth beyond the rating shall not become safer; pressure danger shall remain active and may increase in severity.
- Returning to a safe depth shall stop pressure-based hull loss, but shall not silently restore already lost hull integrity during the dive.
- If hull integrity reaches zero, the submarine shall visibly implode or be destroyed, ending the current dive and returning the player to a recoverable surface/post-dive state. Unsold cargo from that dive shall be lost.
- Hull-plating upgrades shall increase the actual rated safe depth used by the pressure system, allowing access to deeper water before warnings and hull damage begin.

## 8. Surfacing, Selling, and Upgrades

- Returning to the surface alive shall expose a clear way to end or service the current dive and access selling and upgrades.
- Selling recovered salvage and rare minerals shall remove the sold cargo from the hold and increase salvage credits according to clearly displayed values.
- The upgrade interface shall show each upgrade's name, current level or owned state, gameplay effect, and credit cost. A purchase shall be allowed only when the player has enough salvage credits and the upgrade is not already at its maximum level.
- A successful purchase shall deduct the displayed cost, persist the new level, give animated/visible confirmation, and affect subsequent gameplay. An unaffordable or maximum-level purchase shall not deduct credits and shall explain why it failed.
- At least three upgrade categories shall be purchasable and mechanically effective. The available set shall include effects drawn from the following source-defined categories:
  - hull plating increases rated safe depth;
  - oxygen tanks increase maximum oxygen;
  - improved sonar increases active sonar reveal range;
  - cargo-hold expansion increases maximum carried cargo;
  - a headlight provides a visible forward-lit area without requiring a sonar ping.
- If the headlight upgrade is offered, purchasing it shall visibly add or activate a directional beam that reveals nearby forward scenery in darkness; listing a headlight with no exploration effect shall not count as an upgrade.
- The player shall be able to leave the upgrade interface and launch a new dive with all purchased effects active.

## 9. Presentation and Feedback

- The submarine shall be recognizable through a detailed silhouette containing features such as a hull, conning tower/periscope, windows or lights, and propulsion hardware; it shall not be only a plain oval, rectangle, or labeled icon.
- Terrain, wrecks, cave entrances and interiors, coral, creatures, depth layers, sonar effects, and HUD elements shall share a coherent dark-ocean/bioluminescent visual style and remain legible against their local depth-layer backgrounds.
- Pressure damage shall produce animated stress feedback such as hull shaking, distortion, cracks, sparks, or impact pulses synchronized with integrity loss.
- Low oxygen, pressure danger, full cargo, successful pickup, successful surfacing, sale completion, and upgrade purchase shall each provide immediate, distinguishable visual feedback.
- Surfacing shall be shown as a continuous movement or transition into the surface state rather than an unexplained instant menu switch.
- HUD changes shall visually correspond to underlying state changes: depth to vertical position, oxygen to remaining oxygen, hull to remaining integrity, cargo to collected unsold cargo, and credits to available upgrade currency.

## 10. Controls and State Safety

- All required gameplay actions—movement, active sonar, contextual interaction, photography/research where separate, and menu activation—shall have usable input bindings and shall be communicated in-context or in a compact controls reference.
- Menu controls shall not move the submarine or accidentally trigger dive actions while a modal title, sale, upgrade, failure, or pause interface has focus.
- The game shall prevent duplicate rewards from a single input event, duplicate upgrade charges, negative credits, oxygen above its upgraded maximum, hull above its maximum, and cargo above hold capacity.
- Failure, successful surfacing, selling, upgrading, and relaunching shall each lead to a valid next state with functional controls; no normal outcome shall require restarting the application.

# Acceptance Criteria

- **BUILD — Launch stability:** Running `godot --headless --path /workspace/game --quit-after 5` exits successfully with code 0 and no fatal errors.
- **M1 — Navigation and dive HUD:** From gameplay, directional input moves a recognizable submarine continuously through the 2D ocean; descending changes the visible depth layer and depth readout, and the HUD visibly includes rated depth and hull integrity. Teleport-only movement, a static depth display, or a label/plain primitive in place of submarine artwork fails this criterion.
- **M2 — Functional sonar:** Triggering sonar visibly emits an expanding ring. A previously concealed or indistinct terrain feature, wreck, cave, or creature becomes visibly revealed when reached by the ring, and at least one moving creature produces a corresponding moving passive-sonar blip. A static circle or an already fully revealed ocean fails this criterion.
- **M3 — Oxygen loop:** While submerged, the oxygen value and gauge visibly decrease; low oxygen activates an animated warning. Surfacing and occupying a cave air pocket refill oxygen. Allowing oxygen to reach zero produces a blackout/forced ascent and communicated cargo loss.
- **D1 — Distinct discoveries:** A tester can interact with a recognizable wreck to acquire salvage cargo, a recognizable cave to acquire rare minerals and access an air pocket, and a recognizable coral/creature habitat to complete photography/research. Each interaction changes cargo, oxygen, research, bounty, or credit-related state and provides distinct feedback.
- **D2 — Pressure consequences:** Crossing below the displayed rated depth produces a pressure warning and animated stress while hull integrity declines. Reaching zero hull causes an implosion/dive failure. After purchasing hull plating, the displayed and enforced safe-depth threshold increases.
- **D3 — Effective upgrade economy:** At least three distinct upgrades can be purchased with earned salvage credits. Credits decrease on purchase, the upgrade persists into another dive, and each purchased upgrade visibly or measurably changes its stated mechanic. Merely listing upgrades does not pass.
- **D4 — Layered ocean:** A single dive can traverse a lighter shallow reef, a darker mid-depth kelp/wreck zone, and a navy/black deep abyss. The three layers contain visibly different scenery or encounters and escalating visibility or pressure risk.
- **V1 — Connected exploration loop:** Without restarting, a tester can leave the surface, use sonar, discover and interact with a location, collect cargo, observe oxygen and pressure systems, return to the surface, sell cargo, purchase an upgrade, and retain the resulting progression.
- **V2 — Complete repeat-dive flow:** The title Play button leads into navigation; navigation leads through discovery and danger to surfacing; the surface state leads to sale and upgrades; and the player can launch a deeper repeat dive with retained credits/upgrades and functional controls.
- **A1 — Title presentation:** The initial screen contains the game name rendered as glowing bioluminescent lettering, a dark ocean composition, animated rising bubbles, and a working Play button with a visible transition into the dive.
- **A2 — Coherent visual style:** During play, the ocean layers, submarine, wrecks, caves, coral, creatures, sonar, and HUD are visually cohesive and readable. Labels and flat primitives are not the primary means of identifying world objects.
- **A3 — Recognizable assets:** Without reading object labels, a tester can distinguish the detailed submarine, wreck, cave, coral, creatures, shallow layer, mid-depth layer, abyss, and major HUD gauges from their silhouettes and visual treatment.
- **A4 — Animated action feedback:** Propulsion animates while moving; sonar pulses expand; scanned contacts reveal over time; low oxygen and pressure damage animate; pickups and photographs show acquisition feedback; surfacing visibly transitions; and purchases show confirmation. Static before/after panels or blinking text alone do not satisfy these events.
