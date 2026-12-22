# Overview

Open-World Beast Tamer is a complete, polished Godot 4 micro-game in which the player explores an interconnected world, discovers and tames biome-specific wild creatures, switches among those creatures to use distinct traversal and puzzle-solving abilities, and evolves companions through continued use. The game must present one continuous adventure rather than a collection of disconnected demonstrations or menus.

This specification uses requirement identifiers (`FR-*`) to connect implementation requirements to the observable acceptance criteria and the source rubric identifiers (`BUILD`, `M1`–`M3`, `D1`–`D4`, `V1`–`V2`, and `A1`–`A4`).

## Game Purpose

The game must deliver the fantasy of forming bonds with powerful wild beasts and relying on their unique skills to reach previously inaccessible places. Exploration must create curiosity through distinct biomes and undiscovered species; taming must create tension through active, species- or biome-specific challenges in which mistakes can spook the target; and progression must reward successful taming and creature use with new access, stronger evolved forms, enhanced ability effects, and harder challenges.

# Functional Requirements

## 1. Project, Startup, and Game Flow

- **FR-001 — Godot project:** The deliverable must be a Godot 4 project located at `/workspace/game/`, with a configured main scene and all resources required to run without fatal errors. [Trace: BUILD]
- **FR-002 — Title screen:** On launch, the game must display the game name, a vibrant composition containing recognizable creature silhouettes and multiple biome motifs, and an interactive Play button. [Trace: A1]
- **FR-003 — Start transition:** Activating Play must visibly transition from the title screen into controllable biome exploration. [Trace: A1, V2]
- **FR-004 — Continuous session:** Title, exploration, discovery, taming, party acquisition, ability use, puzzle completion, area unlocking, experience gain, evolution, and later challenges must operate in one persistent play session without requiring a restart. [Trace: V1, V2]
- **FR-005 — Persistent state:** During the session, the game must preserve the player's location, discovered and tamed species, party composition, active creature, solved obstacles, unlocked routes, creature experience, and evolution state across biome transitions and temporary UI screens. [Trace: V1, V2]

## 2. Player and World Exploration

- **FR-006 — Player control:** During exploration, the player must be able to move freely through traversable terrain using clearly communicated controls. Movement must be blocked by terrain and unsolved ability-gated obstacles where appropriate. [Trace: D1, V2]
- **FR-007 — Interconnected world:** Jungle, tundra, desert, and swamp must all be playable and connected by traversable boundaries or routes, allowing the player to move between them during the same adventure. [Trace: instruction, D1]
- **FR-008 — Biome identity:** Each biome must have a visibly distinct terrain treatment, natural color palette, environmental detailing, and ambient presentation. Boundaries must be visually legible through changes in terrain and scenery, not merely labels or adjacent flat color patches. [Trace: D1, A2, A3]
- **FR-009 — Biome ecology:** Each biome must contain biome-specific wild creatures and visible ambient life or motion. The same complete creature population must not be reused in every biome. [Trace: D1]
- **FR-010 — Readable world objects:** The player, creatures, terrain, interactable obstacles, and open routes must be recognizable from their art and animation without depending on explanatory labels. Terrain must include biome-appropriate visual detail rather than only flat geometric blocks. [Trace: A2, A3]
- **FR-011 — New-area progression:** At least three routes or areas must begin inaccessible and become traversable only after the corresponding environmental puzzle is solved. Unlocking an area must lead to further exploration, discovery, or a harder challenge. [Trace: D3, V2]

## 3. Wild Creatures and Discovery

- **FR-012 — Species count:** The world must contain at least five creature species. Each species must be distinguishable by all four of the following: a species-specific sprite or silhouette, an observable behavior pattern, a biome habitat, and a distinct gameplay ability. Simple recolors or identical shapes with different names do not constitute different species. [Trace: D2, A3]
- **FR-013 — Wild behavior:** Wild creatures must move within their native biomes over time and exhibit visible behavior patterns such as roaming, pausing, fleeing, guarding, feeding, or reacting to the player. They must not exist only as stationary menu entries. [Trace: M1, D2, A4]
- **FR-014 — Creature presentation:** Every wild species must have a unique sprite and an idle or locomotion animation. Shapes and motion must make creatures recognizable without labels and fit the game's shared visual style. [Trace: instruction, D2, A2, A3, A4]
- **FR-015 — Discovery state:** Encountering a species in the world must change its bestiary state from unknown to discovered. Successfully taming it must change the state from discovered to tamed. [Trace: D2]
- **FR-016 — Bestiary:** The player must be able to open and close an in-game bestiary. It must show unknown species as silhouettes and visually distinguish unknown, discovered-but-not-tamed, and tamed entries. Known entries must expose enough species imagery and information to associate them with their habitat and ability; it must not be only a static text list. [Trace: instruction, D2]

## 4. Taming

- **FR-017 — Taming trigger:** Approaching a tameable wild creature within its interaction range must start or offer an actual taming interaction tied to that creature in the exploration world. [Trace: M1]
- **FR-018 — Active challenge:** Taming must require player performance over multiple inputs or a sustained interaction. It must not resolve through one unconditional button press, a static menu selection with no gameplay, or labels that merely describe the process. [Trace: M1]
- **FR-019 — Challenge variety:** The game must implement multiple mechanically different taming rules, including stealth positioning, bait selection/use, and rhythm or timing input. Species within the game must not all use the same generic capture interaction. [Trace: instruction, D4]
- **FR-020 — Biome-specific examples:** At minimum, the jungle must include a taming challenge that requires approaching without being detected or startling the target, the tundra must include a challenge requiring the correct warm bait, and the desert must include a rhythm/timing challenge. The swamp must also contain a playable species challenge and may use one of these interaction families only if its timing, pattern, or failure conditions are meaningfully species-specific. [Trace: D4, instruction]
- **FR-021 — Feedback during taming:** Each taming interaction must visibly communicate its current objective and progress through in-world cues or a focused overlay, and must provide immediate visual feedback for correct and incorrect player actions. [Trace: M1, A4]
- **FR-022 — Failure and spooking:** Missing the required timing, choosing incorrect bait, or being detected during stealth must be able to fail the attempt and visibly spook the creature. A spooked creature must flee, retreat, or impose a retry delay before another attempt; failure must not add it to the party. [Trace: instruction, M1]
- **FR-023 — Successful capture:** Completing the challenge must play a capture/bond animation over time, remove or update the wild encounter as appropriate, add the species to the player's party, update the bestiary to tamed, and visibly confirm acquisition. [Trace: M1, V1, A4]

## 5. Party and Creature Abilities

- **FR-024 — Party display:** Exploration UI must show the tamed creatures available to the player, identify the active creature, and show the active creature's evolution or experience progress. [Trace: M2, M3, V1]
- **FR-025 — Switching:** The player must be able to switch the active creature during play among tamed party members. The active creature must be visibly identifiable in the world or HUD. Untamed species must not be selectable. [Trace: M2]
- **FR-026 — Ability activation:** The player must be able to deliberately trigger the active creature's ability during exploration. Activation must produce a species-specific animation/effect and must interact only with compatible obstacles or traversal situations. [Trace: M2, A4]
- **FR-027 — Distinct abilities:** At least five species must have meaningfully distinct abilities. The required world-altering capability set must include fire/heat, burrowing/digging, flight/carrying, and brute strength; any fifth ability must have its own observable exploration or puzzle effect. Abilities must not differ only by name or cosmetic effect. [Trace: instruction, M2, D2]
- **FR-028 — Context feedback:** When an ability is used, the game must visibly indicate successful activation, incompatibility, or being out of range. An incompatible ability must not solve the obstacle. [Trace: M2, D3]

## 6. Environmental Puzzles and Unlocking

- **FR-029 — Puzzle variety:** The world must contain at least three environmental puzzle types that require different creature abilities. Decorative obstacles do not count. [Trace: D3]
- **FR-030 — Required puzzle mappings:** Fire/heat must melt an ice barrier or frozen route; flight must carry the player across a gap or chasm; and brute strength must break a sealed cave entrance or gate. Soft-ground barriers requiring the burrow/dig ability must also appear as an additional ability-specific interaction. [Trace: instruction, M2, D3]
- **FR-031 — Ability specificity:** Each puzzle must accept only its designated ability or an explicitly compatible enhanced form. No single creature ability may solve all puzzle types. [Trace: M2, D3]
- **FR-032 — Persistent world change:** Solving a puzzle must animate over time and visibly change the obstacle and navigation state—for example, ice recedes, a carried crossing completes, ground opens, or a gate breaks. The resulting path must remain open for the session. [Trace: D3, V1, A4]
- **FR-033 — Progress consequence:** A solved puzzle must permit actual traversal into a previously blocked path or area; a text confirmation or cosmetic effect without changed traversal is insufficient. [Trace: D3]

## 7. Experience and Evolution

- **FR-034 — Action-based experience:** A tamed creature must gain experience from player actions involving that creature, including successful ability use on world interactions or puzzles and/or active exploration. Experience must not advance solely with passive UI time or unrelated actions. [Trace: instruction, M3]
- **FR-035 — Experience gauge:** The active creature's experience must be represented by a visible gauge that fills as qualifying actions occur and clearly communicates when the evolution threshold is reached. [Trace: instruction, M3]
- **FR-036 — Evolution trigger:** Reaching a full experience gauge must trigger that creature's evolution without resetting the overall adventure or erasing world progress. [Trace: M3, V2]
- **FR-037 — Visible transformation:** Evolution must include a smooth, visible transformation sequence and replace the creature's appearance with a recognizably changed, stronger form. A progress label, text-only announcement, or unchanged sprite is insufficient. [Trace: instruction, M3, A4]
- **FR-038 — Enhanced result:** An evolved creature must have an observably enhanced ability effect, such as greater range, power, duration, traversal capacity, or access to a harder compatible obstacle. The enhancement must be usable in play after evolution. [Trace: instruction, M3, V2]

## 8. Interface, Feedback, and Presentation

- **FR-039 — Gameplay HUD:** The HUD must communicate the active creature, usable ability/control, party membership, and active creature experience without obscuring the playable area. Contextual prompts must appear when the player can tame a creature, use an ability, or interact with a relevant obstacle. [Trace: M1, M2, M3]
- **FR-040 — Control communication:** The title screen or early gameplay must present controls for movement, interaction/taming, ability use, active-creature switching, and bestiary access. [Trace: V1, V2]
- **FR-041 — Coherent art direction:** Biomes, creatures, player, puzzle objects, capture effects, ability effects, evolution effects, title composition, HUD, and menus must use a consistent art style and readable natural palettes. Objects must not primarily be labeled primitives or generic template panels. [Trace: A2, A3]
- **FR-042 — Animated actions:** Roaming, taming input feedback, spooking, capture, ability activation, obstacle resolution, and evolution must visibly animate across multiple frames or over a perceptible duration. Instant state swaps, blinking labels, and static before/after illustrations are insufficient. [Trace: A4]
- **FR-043 — State feedback:** Every major player action must have visible feedback: taming success/failure, party addition, active-creature change, compatible/incompatible ability use, experience gain, puzzle completion, route unlocking, and evolution. [Trace: M1–M3, V1]

# Acceptance Criteria

## Build and Startup

- **AC-01 [BUILD, FR-001]:** Running `godot --headless --path /workspace/game --quit-after 5` exits with code 0 and reports no fatal errors.
- **AC-02 [A1, FR-002–FR-003]:** Launching normally shows the named game title, creature silhouettes, multiple biome motifs, and a working Play button; using the button visibly enters controllable exploration.

## Connected Core Loop

- **AC-03 [V1, FR-004–FR-005]:** In one uninterrupted session, a tester can explore, find a moving wild creature, complete its active taming challenge, see it enter the party, select it, use its ability on a compatible puzzle, enter the unlocked route, and observe its experience advance.
- **AC-04 [V2, FR-004–FR-005, FR-036–FR-038]:** The same persistent adventure connects the title, all exploration systems, bestiary updates, taming, puzzles, unlocking, evolution, and a subsequent harder challenge without a required restart or loss of party/world state.

## Exploration and Content

- **AC-05 [D1, FR-006–FR-010]:** A tester can walk between jungle, tundra, desert, and swamp. Each is identifiable without relying on its label by terrain, palette, scenery, boundary treatment, and native creature population.
- **AC-06 [D2, FR-012–FR-016]:** At least five species can be distinguished simultaneously by visual shape, behavior, habitat, and gameplay ability. The bestiary changes entries from silhouette/unknown to discovered and then tamed in response to play.
- **AC-07 [A2–A3, FR-010, FR-014, FR-041]:** Player, species, terrain, obstacles, and effects are recognizable without labels and share a coherent style; the experience is not constructed primarily from solid circles, rectangles, flat blocks, or generic panels.

## Taming

- **AC-08 [M1, FR-013, FR-017–FR-023]:** Approaching a visibly roaming creature begins a multi-input or sustained taming interaction. Correct play produces an animated capture and persistent party addition; incorrect play visibly spooks the creature and does not add it.
- **AC-09 [D4, FR-019–FR-020]:** Direct play demonstrates materially different taming rules: stealth in the jungle, correct warm bait in the tundra, rhythm/timing in the desert, and a playable species-appropriate swamp challenge. These differences affect player input and failure, not only instructional text.

## Abilities and Puzzles

- **AC-10 [M2, FR-024–FR-028]:** A tester can switch between at least two tamed creatures, trigger visibly different abilities in exploration, and observe those abilities alter compatible world objects while incompatible abilities fail with feedback.
- **AC-11 [D3, FR-029–FR-033]:** At least three distinct ability-gated puzzle types visibly and persistently open traversable routes. Testing includes fire melting ice, flight crossing a gap, and brute strength opening a sealed cave/gate; burrowing also affects soft ground. No one ability solves every puzzle.

## Evolution and Animation

- **AC-12 [M3, FR-034–FR-038]:** Repeated qualifying exploration or ability actions visibly fill a creature's experience gauge. At the threshold, the creature transforms through an animation, receives a changed sprite, and gains an enhanced ability effect usable in play.
- **AC-13 [A4, FR-042–FR-043]:** Observation confirms smooth time-based animation for creature roaming, taming, spooking/capture, ability use, puzzle resolution, and evolution; none of these is represented solely by an instant state change or text notification.

## Usability and Feedback

- **AC-14 [V1, FR-039–FR-040]:** Without external instructions, a tester can identify the controls for movement, taming/interaction, ability use, creature switching, and bestiary access, and can identify the active creature and its experience from the HUD.
- **AC-15 [M1–M3, FR-021, FR-028, FR-043]:** Taming inputs, capture outcome, party changes, selection changes, ability compatibility, experience gains, puzzle completion, unlocked routes, and evolution each produce immediate visible feedback consistent with the resulting persistent state.
