# Overview

Horror Lighthouse is a complete Godot 4 micro-game about a lone lighthouse keeper protecting ships during an endless storm while an ocean creature attempts to extinguish the light. The game shall combine resource management, location-based maintenance, ship guidance, escalating supernatural interference, and a success-or-failure climax in one uninterrupted playable session.

The presentation shall use a coherent dark maritime style: stormy blues and greys for the sea, sky, lighthouse, and interface, contrasted by warm light from the lamp. The mood shall communicate isolation, duty, worsening weather, and cosmic dread. Lighthouse architecture, ocean effects, ships, creature elements, and interface graphics shall be finished and recognisable rather than unthemed placeholder geometry or default Godot controls.

## Game Purpose

The player's goal is to keep the lighthouse operational long enough to warn approaching ships away from the rocks. To do so, the player must ration limited fuel, move between lighthouse areas, refuel and maintain the lamp, repair damage, distinguish real ships from the creature's false lights, and survive increasingly dangerous nights. On the final night, the player must withstand a direct assault and guide the last ship to safety. The ending shall reflect whether that final objective succeeds or fails.

# Functional Requirements

## 1. Application and Title Screen

- The project shall be implemented for Godot 4 and launch without fatal errors using the declared headless build command.
- The first interactive screen shall be a title screen rather than gameplay.
- The title screen shall show the name **Horror Lighthouse** in a weathered serif treatment, an interactive Play button, and a non-solid illustrated stormy coastal background with a lighthouse beam sweeping through visible rain.
- Activating Play shall begin the first night through a brief fade transition. The Play control and other primary interface elements shall use themed graphics and states rather than raw Godot default styling.

## 2. Play Space and Movement

- Gameplay shall use a readable cross-section view of the lighthouse and adjacent dark ocean.
- The lighthouse shall contain at least three accessible floors:
  - **Lamp room (top):** contains the lamp, lens, rotation mechanism, brightness control, and their maintenance interactions.
  - **Living quarters (middle):** provides a visually distinct interior and at least one usable interaction associated with resisting or monitoring creature interference.
  - **Fuel storage (bottom):** contains the limited reserve and an interaction for collecting fuel to carry to the lamp.
- The dock and ocean shall be visibly represented outside the lighthouse. The dock shall be the site of tentacle interference and associated repair or defence interactions.
- The player shall be able to move between all three lighthouse floors during every gameplay night. Current player location and interactable objects shall be visually clear.
- Each floor shall have distinct illustrated surfaces, props, lighting, and at least one functional interactive element; no floor may exist solely as decoration.

## 3. Lamp, Fuel, and Brightness

- The lighthouse lamp shall consume fuel continuously while lit. A persistent, clearly labelled gauge shall show the remaining usable fuel.
- Fuel shall be finite. The lamp shall not continue operating at zero fuel, and a refuel action shall require fuel obtained from the bottom-floor storage.
- Refuelling shall be an observable player interaction, such as clicking or holding an indicated control, and shall animate the lamp's fuel level increasing rather than changing without feedback.
- The player shall be able to switch between two operating modes:
  - **Full brightness:** consumes fuel faster and provides the reliable/safest warning to real ships when the lamp is otherwise functional.
  - **Dim mode:** consumes fuel more slowly, but ships exposed only to the dim beam shall have a non-zero risk of failing to see the warning and crashing.
- The active brightness mode and its relative fuel-consumption consequence shall be visible in the interface and in the beam's appearance.
- Supply boats shall arrive periodically during the multi-night run and replenish the finite fuel reserve when they successfully arrive. Storm delays shall make their arrival timing less reliable, and later-night scarcity shall reduce the fuel available to the player through delayed and/or smaller replenishment.
- Fuel values shall remain within their defined minimum and maximum bounds. Refuelling at maximum capacity shall not exceed the maximum, and attempting to use an empty reserve shall not create fuel.

## 4. Lamp Maintenance and Breakdown

- The lamp shall periodically require attention in addition to fuel:
  - Sea spray shall coat the lens and reduce beam effectiveness until the player performs a visible cleaning interaction.
  - The rotation mechanism shall jam and stop or impair beam rotation until the player performs a visible repair interaction.
  - Creature attacks shall damage lighthouse or dock systems, requiring a separate visible repair interaction.
- Every maintenance task shall have a clear problem indicator, a player-performed clicking, holding, or mini-game interaction, visible progress or animation, and a visible restored state when completed.
- Lens cleaning shall use a smooth multi-frame wipe/clearing effect. Rotation repair and creature-damage repair shall show progressive repair feedback rather than resolving in a single frame.
- The lamp beam shall rotate smoothly whenever the mechanism is operational. Fuel depletion, a jam, an unclean lens, structural damage, and the chosen brightness mode shall visibly affect lamp or beam operation.
- If fuel reaches zero or damage extinguishes the lamp, the lamp and beam shall visibly go dark. An approaching ship that is not warned because of the failed light shall be able to crash; the game shall not treat an extinguished lamp as effective.

## 5. Ships and Guidance

- Real ships shall appear on the dark ocean as recognisable distant vessel lights or silhouettes moving toward a hazardous rock route.
- Ship motion shall be continuous and animated. Ships shall approach often enough for the player to observe both the warning window and the outcome.
- A real ship receiving an effective rotating beam warning shall visibly change to a safe course and pass the rocks.
- A real ship that receives no effective warning—because the lamp is out, jammed, obscured, damaged, or missed due to dim operation—shall be capable of striking the rocks.
- A crash shall be visibly communicated and shall add persistent visible wreckage to the coast or water for the remainder of the run. The game shall also communicate the keeper's guilt through themed visual or textual feedback.
- Successful passage and crashes shall have distinguishable feedback and update a visible record or status so the player can understand the consequence of lamp maintenance.
- False bioluminescent lures shall be visually similar enough to distant ship lights to demand player attention, while still supporting a learnable distinction through motion, timing, colour nuance, or behaviour. False lures shall not count as rescued ships.

## 6. Creature Interference

- The water creature shall be recognisable through animated tentacles, bioluminescent elements, silhouettes, or other consistent maritime-horror imagery, and its actions shall have direct gameplay effects.
- Across the game the creature shall perform at least these three distinct actions:
  1. Animated tentacles reach from the water toward the dock and damage the dock or lighthouse if not repelled or addressed.
  2. Bioluminescent lures mimic distant ship lights and attempt to confuse the player about which contacts require guidance.
  3. Whispers urge the keeper to extinguish the lamp and interfere with play through a visible/audible pressure state that the player can resist using a clear interaction.
- Creature-inflicted damage shall degrade a relevant system until repaired. The damaged system, required response, repair progress, and recovery shall all be visible.
- Resisting creature interference and fending off tentacles shall require deliberate player input; ignoring the creature shall produce a gameplay consequence rather than only cosmetic animation.
- On the final night, the creature shall directly assault the lighthouse with visibly more forceful and frequent attacks while the last ship is approaching.

## 7. Nights, Escalation, and Outcomes

- The game shall contain at least three sequential nights in one run. Night 3 or the last configured night shall be the final climax.
- Each night shall begin with a clear night identifier and shall end at dawn after its survival interval and required ship events are resolved. Night and dawn transitions shall use brief fades or smoothly changing light, not hard cuts.
- Escalation from one night to the next shall be perceptible in all of the following ways:
  - Rain and wind become visibly more intense.
  - Fuel becomes scarcer through supply delays, reduced replenishment, increased pressure on consumption, or a combination of these.
  - Ships arrive more frequently.
  - Creature interference becomes more frequent, damaging, persistent, or difficult to resist.
- The final night shall combine direct creature assault, ongoing lamp upkeep, and a designated last ship that must be guided to safety.
- The successful ending shall occur when the player keeps or restores an effective light, guides the last ship safely past the rocks, and reaches dawn.
- The failure ending shall occur if the final ship crashes or the final-night objective otherwise becomes impossible because the light is not restored in time. The ending shall clearly communicate the outcome.
- From either ending, the game shall provide a clear way to return to the title screen or begin a new run.
- The entire sequence—title screen, Night 1, maintenance and guidance, dawn, later nights, final assault, and outcome—shall be reachable without closing or restarting the application.

## 8. Feedback, Interface, and Presentation

- During gameplay, the interface shall show at minimum: current night, lamp fuel, stored fuel or supply status, brightness mode, lamp/lens/rotation condition, and actionable creature or structural damage states.
- Prompts shall identify the available interaction and shall change or disappear when the associated task is completed or out of range.
- The environment shall include animated ocean waves and storm effects. The ocean shall not be a flat, static rectangle, and the lighthouse shall use detailed illustrated surfaces rather than a uniform fill.
- Ships and the creature shall use recognisable, stylistically compatible art. All visible game elements shall remain within a unified palette of stormy blues/greys and warm lamp highlights, without unrelated or clashing assets.
- Lamp rotation, rain/wind, waves, ships, tentacles, fuel-gauge depletion, lens cleaning, and night transitions shall each use continuous multi-frame animation or tweening. State changes that represent these actions shall not visibly snap in one frame.
- Important events—maintenance becoming necessary, successful repairs, supply arrival or delay, effective ship warning, ship crash, creature attack, and night completion—shall have immediate, distinguishable visual feedback; sound may reinforce but shall not be the sole feedback channel.

## 9. Connected Gameplay Loop

- The playable maintenance loop shall connect all of the following actions and consequences: monitor fuel, obtain stored fuel, refuel the lamp, select brightness, clean the lens, repair the rotation mechanism or creature damage, keep the beam rotating, guide real ships, identify creature lures, and fend off or resist the creature.
- Each action in the loop shall modify visible game state, and each degraded lamp state shall influence the probability or certainty of ship survival as specified above.
- Required events shall remain completable when their corresponding interaction is available; overlapping attacks and maintenance needs shall not permanently block access to a necessary floor or control.

# Acceptance Criteria

- **BUILD:** Running `godot --headless --path /workspace/game --quit-after 5` exits successfully with code 0 and no fatal error.
- **M1 — Lamp maintenance:** During play, fuel visibly decreases; the player can fetch fuel and visibly refuel, clean an obscured lens, and repair a jammed rotation mechanism through explicit interactions. An extinguished or ineffective light can visibly cause an unwarned ship to crash.
- **M2 — Fuel management:** Fuel is limited and shown on a gauge. Full brightness visibly consumes it faster than dim mode; dim mode conserves fuel but can miss a ship. Periodic supply boats replenish fuel and can be delayed by the storm.
- **M3 — Ship guidance:** Animated ships approach visible rocks. An effective rotating beam causes ships to take a safe route, while failed warnings can cause crashes that leave visible persistent wreckage. Changing lamp condition demonstrably changes ship outcomes.
- **D1 — Lighthouse areas:** The player can move among the visually distinct lamp room, living quarters, and fuel storage. Each area contains at least one working, context-relevant interaction.
- **D2 — Creature:** Gameplay demonstrates animated dock-reaching tentacles, false bioluminescent ship lures, and coercive whispers. These are three distinct consequential actions; damage can be repaired and interference can be resisted or repelled.
- **D3 — Escalation:** A single uninterrupted run includes at least three nights. Later nights visibly intensify rain/wind, make fuel scarcer, increase ship frequency, and increase creature aggression.
- **D4 — Climax and ending:** The final night includes a direct assault during the last ship's approach. Saving that ship and reaching dawn produces a success ending; failing to guide it produces a clearly different failure ending.
- **V1 — Maintenance-loop continuity:** The player can, as relevant state changes occur, monitor fuel, refuel, clean the lens, repair damage, guide ships, and fend off the creature. Each step provides visible state feedback and no required link is decorative or disconnected.
- **V2 — Full-loop continuity:** Without restarting the application, the player can use the title-screen Play button, begin and finish successive nights, maintain the lighthouse, guide ships, resist the creature, reach the final assault, and receive an ending.
- **A1 — Title presentation:** The initial screen includes the game title in a weathered serif style, a functional themed Play button, and an animated stormy-coast/lighthouse-beam background rather than a default or solid-colour screen.
- **A2 — Art coherence:** Lighthouse, ocean, ships, creature, storm effects, and UI share a dark maritime visual language based on blue/grey storm colours and warm lamp light, with no conspicuously unrelated assets or placeholder treatment.
- **A3 — Asset and UI quality:** The lighthouse has illustrated surface detail, the ocean has waves and storm treatment, ship and creature forms are recognisable, and primary controls and gauges are custom styled rather than default Godot widgets.
- **A4 — Animation polish:** Beam rotation, weather, ship movement, tentacles, fuel depletion, lens cleaning, and night/scene transitions are visibly smooth multi-frame animations or tweens; scene changes use fades and none of the listed moments is presented as an instantaneous snap.
