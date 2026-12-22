# Overview

## Game Purpose

Open-World Ghost Hunting shall be a complete, shippable 2D micro-game built with Godot 4 and runnable as a project at `/workspace/game/`. The player explores a connected haunted town, enters themed locations, uses specialized equipment to gather and cross-reference evidence, identifies a hidden ghost type, survives the resulting hunt, and captures the ghost. The experience shall feel atmospheric, tense, and investigative while remaining readable and playable as a polished vertical slice.

The presentation shall use a coherent illustrated or pixel-art visual language rather than default Godot controls, untextured primitives, placeholder rectangles, or mere color swaps. Muted colors, shadowed environments, animated fog, flickering lights, and other ambient motion shall establish a dark atmosphere while keeping the player, interactable objects, evidence, hazards, and feedback visually distinct.

# Functional Requirements

## 1. Launch, Title, and Continuous Game Flow

- The Godot 4 project shall launch without fatal errors and initially display a styled title screen rather than starting directly in gameplay.
- The title screen shall show the game name, a clearly labeled **Begin Hunt** or **Play** control, and authored spooky artwork containing a haunted silhouette plus atmospheric elements such as a foggy graveyard or flickering lantern.
- Activating the start control shall enter the town hub through an animated transition.
- A player shall be able to complete this sequence without restarting the executable: title screen, town hub, haunted location, tool use, evidence collection, evidence-board review, ghost identification, hunt phase, defensive-item use, and ghost capture.
- Every required transition and action in that sequence shall be reachable through visible in-game controls or clearly communicated gameplay input.

## 2. Town Exploration and Movement

- The town shall be an open, connected 2D play space in which the player can move smoothly in eight directions.
- The player character shall use recognizable authored sprite art and a visible walking animation while moving.
- The town shall contain entrances to four visually distinct haunted locations: the Abandoned Mansion, Haunted Forest, Old Lighthouse, and Derelict Hospital.
- At least three of the four locations shall be enterable during normal play; all four shall exist as visibly distinct, authored areas rather than text labels, tint variants, or copies of one layout.
- Entering and exiting a location shall not expose a broken transition or require an application restart. Each entrance shall provide an animated visual transition such as a fade, opening door, or thickening fog.

## 3. Haunted Locations

Each location shall have its own layout treatment, tiles or illustrated terrain, color palette, ambient effects, props, associated ghost type or encounter configuration, and gameplay modifier:

- **Abandoned Mansion:** dark broken windows, cracked architecture, overgrown garden or vines, and interior furnishings. Creaking floors shall audibly or visibly alert the ghost and increase its awareness or aggression when crossed.
- **Haunted Forest:** twisted trees, dense animated fog, and glimpses of glowing eyes. Fog shall reduce the player's effective visibility or detection range.
- **Old Lighthouse:** coastal terrain, animated waves, weathered or creaking wood, and a lighthouse structure. Wind shall shorten flashlight effectiveness or extinguish vulnerable light sources faster.
- **Derelict Hospital:** damaged corridors, wheelchairs or medical debris, and flickering lights. Unstable power shall intermittently disable or disrupt detection tools.

At least two of these modifiers shall be directly observable and mechanically active during a play session. Environmental art shall include textured or illustrated detail such as cracks, shadows, broken furniture, drifting dust, vines, waves, or fog; plain uniform backgrounds are insufficient.

## 4. Ghost Presence and Types

- A location's active ghost shall not be continuously visible during ordinary exploration. The player shall locate it through detection equipment; manifestations may become visible as explicit equipment feedback, ghost activity, hallucinations, attacks, or the hunt phase.
- The game shall implement four mechanically distinct ghost types with distinct authored sprites or visual tells and different evidence patterns:
  - **Poltergeist:** throws nearby environmental objects; displaced or airborne objects provide its behavioral tell.
  - **Wraith:** produces freezing-breath or cold effects and can pass through walls or solid room boundaries.
  - **Banshee:** emits a visible and/or audible scream warning before attacking.
  - **Shade:** favors darkness, hides or weakens its manifestation in light, and retreats from or is repelled by illumination.
- The four types shall not differ only by name, color, or sprite. Their behaviors shall affect play and their different responses to the three detection tools shall support deduction.
- Ghost movement, manifestations, and flickering shall be animated rather than presented solely as instant state changes.

## 5. Detection Equipment

- The player shall always have access during investigation to three switchable tools: **EMF Reader**, **Thermal Camera**, and **Spirit Box**.
- The HUD shall display the currently active tool. Switching tools shall immediately change this indicator and produce visible feedback such as an equipment animation, icon highlight, or overlay transition.
- Each tool shall use distinct themed artwork and fundamentally different feedback:
  - The **EMF Reader** shall display animated pulses or changing levels and emit beeps whose frequency increases as the player approaches genuine ghost activity.
  - The **Thermal Camera** shall place a readable blue/cold color overlay or cold-spot visualization over the gameplay view. The overlay shall fade or animate and shall not obscure navigation.
  - The **Spirit Box** shall present ghost voices as readable on-screen text or text crawl, accompanied by distinct audio feedback where audio is available.
- Tool output shall vary by ghost type so that a combination of EMF level, temperature behavior, and spirit response can distinguish the four types.
- A tool shall signal when its output yields collectible evidence. Collecting that clue shall create visible confirmation and update the evidence count and evidence board.
- When sanity is low, tools may show false readings, but genuine clues and the accumulated journal state shall remain usable for completing the game.

## 6. Evidence Board and Identification

- A themed evidence board or journal shall be openable during investigation and no later than the hunt phase.
- Opening and closing the board shall show a visible panel transition and shall not silently discard player progress.
- The board shall persistently track collected clues in at least these categories: EMF level, temperature/cold reading, and spirit response.
- The board shall show enough information for the player to cross-reference the collected pattern against candidate ghost types.
- Once the required evidence threshold is reached, the player shall be able to select and confirm one of the four ghost types as the identification.
- Correct identification shall confer an explicit gameplay advantage during the hunt, such as a weakened or slower ghost or a longer hunt timer.
- Incorrect identification shall impose an explicit disadvantage, such as a faster or more aggressive ghost or a shorter hunt timer.
- Confirming an identification shall visibly show the selected result and the applied advantage or disadvantage.

## 7. Sanity and Safety

- A continuously visible sanity meter shall appear on the gameplay HUD.
- Sanity shall decrease while the player remains in darkness, observes ghost activity, stays near a ghost for an extended period, or remains alone away from safety too long.
- Lit areas and designated safe rooms shall restore sanity while the player remains within them.
- Crossing a defined low-sanity threshold shall cause observable hallucinations, including at least one visual effect such as fake shadow sprites or screen distortion and at least one deceptive investigation effect such as false EMF readings.
- Low sanity shall also increase ghost aggression through a measurable change such as higher movement speed, shorter attack intervals, or more frequent activity.
- Sanity changes and threshold effects shall be visibly communicated without preventing the player from reading critical HUD or navigation information.

## 8. Hunt Phase

- Collecting the required amount of evidence shall trigger the hunt phase during the same running game session.
- The transition into a hunt shall be unmistakable: lights shall flicker or go out, the environment shall distort, the ghost shall become aggressive, and a visible countdown timer shall begin.
- The hunt timer's starting duration or the ghost's strength shall reflect whether the player's identification was correct or incorrect.
- During a hunt, the ghost shall actively threaten or pursue the player and respond to defensive-item effects.
- The player shall be able to capture the ghost before the timer expires by using the investigation result and defensive mechanics communicated by the game.
- Successful capture shall stop the threat and timer and provide a distinct visible completion effect, such as particles, flash, containment animation, or screen effect. The completed result shall remain readable and shall offer an in-game route to continue or return rather than requiring relaunch.
- If the timer expires or the ghost defeats the player, the game shall clearly communicate failure and offer an in-game retry or return route.

## 9. Defensive Items

- The player shall have access during a hunt to three visually distinct defensive items: **Crucifix**, **Salt Circle**, and **Flashlight**.
- The items shall have different tactical effects rather than equivalent renamed actions:
  - The **Crucifix** shall block ghost movement or prevent an attack within a visibly marked influence area.
  - The **Salt Circle** shall create a temporary visible safe zone or barrier that the ghost cannot enter or cross normally.
  - The **Flashlight** shall project visible light that repels or briefly stuns the ghost; it shall also interact with the Shade's fear of light.
- At minimum two defensive items shall be usable to survive any hunt, while all three shall be implemented and visibly distinct.
- Activating each item shall produce an observable authored effect such as a glow, barrier, beam, repulsion reaction, particles, or trail. Effects shall animate and communicate duration or expiration where applicable.

## 10. HUD, Feedback, and Input Communication

- During gameplay, the HUD shall simultaneously present the active tool, sanity meter, collected-evidence count, and current location name in clear, non-overlapping regions.
- The hunt timer shall appear prominently only when relevant and shall not cover navigation-critical screen space.
- The evidence board, tool indicators, meters, buttons, and other UI chrome shall use a coherent haunted-game theme with illustrated icons, frames, textures, and styled widgets rather than raw default Godot controls.
- The game shall communicate the controls needed to move, switch/use tools, collect evidence, open the evidence board, identify a ghost, choose/use defensive items, and capture the ghost.
- Tool switching, detection, clue collection, board opening, identification, hunt onset, defense activation, and capture shall each cause a visible state change. Important actions may additionally use audio, screen shake, particles, or animation.
- The player, each ghost manifestation, tool overlays, hazards, evidence, and interactive props shall remain distinguishable through silhouette, value, color, and animation against dark backgrounds.

## 11. Audio, Animation, and Art Direction

- Each detection tool shall have distinct feedback; EMF feedback shall include proximity-based beeping, and the Thermal Camera and Spirit Box shall use their own differentiated sound treatment where audio is available.
- Location ambience and ghost tells shall reinforce gameplay events, including mansion creaks, banshee warning screams, lighthouse wind, and hunt-state escalation.
- The scene shall retain ambient motion during play, including effects such as swaying or drifting fog, flickering lights, moving waves, drifting dust, or animated shadows.
- EMF pulses, thermal fades, spirit text crawl, ghost motion, light flicker, defensive effects, sanity distortion, location transitions, and capture feedback shall use animations, tweens, particles, or trails rather than all snapping instantly.
- Player sprites, four ghost sprites, equipment, defensive items, environments, and UI shall share a consistent level of detail and visual language. Authored bitmap, illustrated, or pixel-art assets shall be used for principal visible content; programmatic geometry may support effects but shall not substitute for the principal art.

# Acceptance Criteria

## Build and End-to-End Acceptance

- **BUILD:** Running `godot --headless --path /workspace/game --quit-after 5` exits with code 0 and produces no fatal errors.
- **M6:** From a fresh launch, a tester can use only in-game controls to progress through Title → Enter Location → Use Tools → Collect Evidence → Check Evidence Board → Identify Ghost → Hunt Phase → Use Defensive Items → Capture Ghost, without relaunching the executable or encountering a broken transition.

## Core Mechanics Acceptance

- **M1:** A tester can switch among EMF Reader, Thermal Camera, and Spirit Box; the HUD identifies the active tool; each produces its specified distinct visual response near ghost activity; EMF also changes beep frequency with proximity; and a ghost is not continuously visible without equipment or an explicit manifestation.
- **M2:** After enough evidence is collected, aggressive ghost behavior, flickering or extinguished lights, environmental distortion, and a visible countdown all occur. At least two defenses can preserve the player, and each implemented defense visibly affects the ghost or protected area.
- **M3:** The evidence board records EMF, temperature, and spirit clues, permits selection of a ghost type, and visibly confirms the choice. A correct choice makes the hunt easier, while an incorrect choice makes it harder.
- **M4:** The HUD sanity meter demonstrably decreases under darkness, ghost activity, or prolonged proximity and increases in light or a safe room. Low sanity visibly creates hallucinations or false readings and measurably increases ghost aggression.
- **M5:** The player moves smoothly in eight directions with a walking animation, can reach location entrances, can visit at least three haunted locations, and sees a working animated effect when entering or exiting each visited location.

## Content Depth Acceptance

- **D1:** The Mansion, Forest, Lighthouse, and Hospital are all present and immediately distinguishable through different authored environment art, layouts or tiles, palettes, and themed props; at least three are playable. Their differences are more substantial than labels or tint swaps.
- **D2:** Poltergeist object throwing, Wraith freezing/wall traversal, Banshee pre-attack screaming, and Shade darkness/light behavior can each be observed. Their evidence patterns and authored sprites or visual tells are distinct enough to demand different identification strategies.
- **D3:** EMF uses changing pulses/beeps, Thermal uses a cold viewport overlay, and Spirit Box uses voice/text output. The responses differ across ghost types and collectively support identification.
- **D4:** At least two location-specific modifiers visibly alter investigation gameplay; decorative ambience alone does not satisfy this criterion.
- **D5:** Crucifix, Salt Circle, and Flashlight use distinct authored visuals and respectively provide movement/attack blocking, a safe zone or barrier, and repulsion or stun. Each effect is observable during a hunt.

## Functional Visual Acceptance

- **V1:** At a gameplay glance, the tester can locate and read the active tool, sanity, evidence count, and location name without overlap. These elements use themed frames, icons, or textures rather than relying solely on plain labels or raw shapes.
- **V2:** Against every dark location background, the player, manifestations, evidence, interactive objects, and hazards remain mutually distinguishable. EMF, thermal, and spirit feedback remains readable while leaving the navigable scene visible.
- **V3:** Switching tools, detecting evidence, collecting a clue, opening the board, confirming an identification, starting a hunt, activating each defense, and capturing a ghost each produces an unmistakable visible change.
- **V4:** Launch displays a styled title screen containing the game name, start control, spooky authored backdrop, and animated atmospheric element; no default raw title UI is presented.

## Presentation and Art Acceptance

- **A1:** Screenshots across the title, hub, locations, equipment, evidence board, and hunt use a cohesive dark-atmospheric palette and consistent art style, with no principal element represented as a default Godot widget or placeholder rectangle.
- **A2:** The player, four ghost types, and three defensive items use recognizable authored sprite or illustrated art. Ghost silhouettes and details are visibly different from one another and from the player.
- **A3:** Every location uses textured or illustrated terrain and unique props with atmospheric detail; none is a plain color field or a recolored copy of another setting.
- **A4:** During ordinary play, ambient elements continuously animate. Tool feedback, ghost manifestations, hunt flicker, defense effects, sanity effects, and transitions use animation or effects, and the HUD uses styled themed widgets.

## Boundary and Outcome Acceptance

- A player cannot become permanently unable to finish merely by closing the evidence board, switching tools, leaving and re-entering a location, receiving a hallucinated reading, or making an incorrect identification.
- Evidence and identification state persist through the hunt until success, failure, or an explicit retry/new-hunt action.
- Overlays and effects never fully hide the player, required exits, critical evidence prompts, sanity meter, or hunt timer.
- Success, failure, correct identification, incorrect identification, defensive-item activation, and temporary tool disruption each have distinguishable visible feedback.
