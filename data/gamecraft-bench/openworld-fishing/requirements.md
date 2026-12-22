# Overview

Open-World Fishing is a polished 2D micro-game built in Godot 4. The player moves through one continuous, tranquil landscape containing a lake, river, and ocean shore, then fishes those waters through a complete skill-based sequence: approach a shore, charge and release a cast, wait for a bite, time the hook, manage line tension, land a fish, and record the catch in a journal. Changing weather and time of day alter the available fish and encourage repeated visits to each habitat.

The game shall be a cohesive, shippable vertical slice rather than a mechanics prototype. All world art, characters, fish, effects, and interface elements shall use one illustrated 2D visual language and a serene, natural palette. Every stage of play shall provide visible feedback, and the entire title-to-journal loop shall remain playable without restarting the application.

## Game Purpose

The game shall deliver the fantasy of patiently reading changing water conditions and earning progressively more difficult or rare catches. Its primary challenge is timing and line control: casting distance is determined by player input, hooking requires a correctly timed action, and landing a hooked fish requires balancing reeling against line stress. The journal provides the collection goal by showing known catches, undiscovered silhouettes, and overall completion.

# Functional Requirements

## 1. Application and Title Screen

- The project shall run in Godot 4 from `/workspace/game/` and shall launch without fatal errors.
- The initial scene shall be a styled title screen rather than the gameplay world.
- The title screen shall show the game name in a themed or custom-styled font, an interactive Play button, and an illustrated or textured serene-water landscape such as a lake, ocean, or sunset scene. It shall not use Godot's plain grey background, a simple solid-colour background, or unstyled default controls as its primary presentation.
- Activating Play shall perform a brief fade transition into the playable world. The transition shall not be an instantaneous scene cut.

## 2. Open World and Player Movement

- The playable area shall be a connected 2D open landscape in which the player can walk freely on land between all fishing locations without restarting or returning to the title screen.
- The player character shall be a recognizable, animated character sprite rather than a plain geometric primitive.
- Land/water boundaries and shorelines shall be visibly readable so that the player can identify where movement ends and fishing access begins.
- The world shall contain at least these three visually and mechanically distinct water bodies:
  - **Calm lake:** light-blue illustrated or textured water with small ripple details; primarily small fish and the easiest fights.
  - **Rushing river:** visibly moving water/current effects; primarily medium fish whose pulls are influenced by the current.
  - **Deep ocean shore:** dark-blue illustrated or textured water; primarily large and rare fish with the hardest fights.
- Each water body shall have visible surface detail rather than a uniform colour fill. The river current shall be animated, while the lake and ocean shall have water-appropriate ripple or wave animation.
- The player shall be able to approach a valid shore at each water body and begin casting. Casting from an invalid position or toward land shall be prevented or rejected with visible feedback, without breaking the gameplay state.

## 3. Casting

- At a valid fishing shore, pressing and holding the cast input shall enter a charging state and display an animated cast-power meter.
- The cast-power value shall change while the input is held. Releasing the input shall commit the cast, and the resulting distance shall be derived from the meter value at release rather than selected randomly.
- The cast shall visibly animate the rod/character action, the fishing line traveling in an arc, and the bobber traveling to the target point. These elements shall move over multiple frames rather than teleporting.
- When the bobber reaches valid water, it shall create an animated splash, particles, or expanding ripple before settling on the surface.
- Once landed, the bobber shall remain visible and animate with a gentle floating/bobbing motion while the game waits for a bite.

## 4. Bite and Hook Timing

- A bite shall occur only after a perceptible waiting period; it shall never be awarded immediately when the bobber lands.
- Fish eligible to bite shall be selected from the cast water body's habitat pool and filtered by the current weather and time-of-day conditions.
- A bite shall be communicated through a clearly visible multi-frame bobber tug/submerge animation and associated on-screen hook cue. Audio may supplement but shall not replace the visible cue.
- The bite shall create a finite hook window. The player must press the hook/reel input during that window to hook the fish.
- Pressing too early or failing to press before the hook window ends shall cause the fish to escape, provide visible failure feedback, and return the player to a state where another cast can be attempted.
- A successful timed press shall enter the fish-fighting state with an animated transition and retain a visible connection between the player, line, and hooked fish/bobber.

## 5. Reel and Line-Tension Fight

- During a hooked-fish fight, holding the reel input shall retrieve line and increase tension according to fish resistance; releasing the input shall stop or reduce retrieval and allow tension to fall.
- A continuously visible, styled tension meter shall show current line stress throughout the fight. Its fill and/or colour shall animate as stress changes and shall clearly distinguish safe, warning, and breaking ranges.
- The hooked fish shall make animated pulls rather than applying constant, invisible resistance. Fish movement, line motion, the tension gauge, and catch progress shall update visibly throughout the fight.
- If tension remains above the breaking threshold, the line shall snap, the fish shall be lost, and a visible line-snap/failure response shall return play to the ready-to-cast state.
- If the player releases too much or fails to maintain sufficient control, the fish shall be able to gain distance and ultimately escape. The escape shall be visibly communicated and shall return play to the ready-to-cast state.
- Reeling the fish fully to the player without snapping the line or allowing escape shall complete the catch.
- Fight behavior shall vary noticeably by habitat:
  - Lake fish shall have lower resistance and more forgiving tension changes.
  - River fish shall make current-assisted directional pulls and require moderate tension correction.
  - Ocean fish shall pull harder and/or more unpredictably, making the tension meter harder to stabilize.

## 6. Fish Content and Catch Results

- The game shall include at least five catchable species across the lake, river, and ocean habitat pools.
- Each species shall define a unique name, distinct fish sprite or clearly distinct illustrated appearance, size range, habitat, rarity, fight characteristics, short flavour text, and any required weather/time availability.
- Generated catch size shall remain within the caught species' defined size range and shall be displayed using a consistent measurement unit.
- At least one species shall be rare. Rare fish shall use a distinctive colour treatment and/or animated sparkle effect so that rarity is visually apparent.
- At least one species shall be available only during rain, and at least one species shall be restricted to dawn or dusk. Other condition combinations may be added provided every species remains obtainable during normal play.
- Completing a catch shall open a styled caught-fish presentation showing the fish's distinct appearance, species name, measured size, short flavour text, and rare visual flair when applicable.
- The caught-fish presentation shall animate into view rather than appearing in one frame and shall offer a clear input to close/continue back to exploration.

## 7. Weather and Day/Night Cycle

- The world shall cycle continuously through discernible times of day, including daylight, dawn or dusk, and night, while the player remains in the game.
- Lighting, scene tint, and water colour shall transition gradually between times of day; changes shall not occur as abrupt one-frame swaps.
- Weather shall change during play among at least **sunny**, **rainy**, and **foggy** states.
- Each weather state shall be visibly identifiable in the world: sunny conditions through clear lighting, rain through animated rainfall and wet/overcast treatment, and fog through an animated or blended fog overlay.
- Weather transitions shall blend or animate rather than appearing instantaneously.
- The current weather and time period shall be readable through the environment and/or a styled HUD indicator.
- Weather and time shall change fish availability, not merely presentation. The eligibility check used for bites shall enforce each species' habitat, weather, and time rules.
- Weather and the day/night cycle shall continue to advance across exploration and repeated fishing attempts. Opening and closing the journal or catch display shall not permanently stop progression.

## 8. Fishing Journal

- The player shall be able to open and close a styled fishing journal from the game world before or after catching fish, without restarting the application.
- The journal shall list every species included in the game. Never-caught species shall remain represented by a visible silhouette outline or obscured fish entry rather than being omitted.
- A caught species entry shall reveal its name and distinct fish art. It may also display recorded catch information, but this shall not replace the required caught/uncaught state.
- The journal shall display both the number of unique species caught out of the total species and a completion percentage calculated as `unique species caught / total species × 100`.
- Landing a species for the first time shall update its journal entry, count, and completion percentage immediately. Repeat catches shall not increase the unique-species count.
- Closing the journal shall resume the same playable world and allow exploration or fishing to continue.

## 9. Visual, UI, and Animation Standards

- Water, land, player, fish, particles, overlays, and UI shall share a consistent illustrated 2D style and serene natural palette; unrelated photorealistic assets, clashing neon treatments, and obvious placeholder primitives shall not be used for final visible elements.
- Each fish species shall have visually distinct art, and all primary HUD elements, meters, prompts, buttons, journal panels, and catch panels shall use themed frames, colours, typography, and interaction states rather than raw Godot defaults.
- Interactive UI controls shall provide visible hover/focus/pressed feedback as applicable.
- The following required moments shall each use a multi-frame sprite animation, procedural animation, or tween: cast-meter charging, line arc, landing splash, bobber floating, bite tug, tension-gauge movement, caught-fish panel appearance, day/night changes, weather changes, and scene fades.
- Prompts and HUD elements shall appear only when relevant to the current state and shall not obscure the player, bobber, fish fight, or essential shoreline context.

## 10. State Flow and Recovery

- The normal gameplay state sequence shall be: title screen → world exploration → valid shore → cast charging → line flight/splash → waiting bobber → bite/hook window → hooked-fish fight → catch result → journal/exploration → another fishing attempt.
- Every state transition shall produce a visible change in character animation, world object, effect, prompt, meter, panel, or lighting as applicable.
- Inputs shall be scoped to the current state so that, for example, the player cannot start a second cast while a bobber is waiting, fighting a fish, or displaying catch results.
- A missed hook, escaped fish, or snapped line shall resolve cleanly to a new-cast-ready state without requiring a scene reload or application restart.
- The player shall be able to repeat the entire fishing loop at any water body and open the journal between attempts in one continuous session.

# Acceptance Criteria

1. **Build gate:** Running `godot --headless --path /workspace/game --quit-after 5` exits with code 0 and reports no fatal errors. (BUILD)
2. **Controlled cast:** At a valid shore, holding cast visibly animates a power meter; releases at different meter values produce visibly different cast distances; the line follows an animated arc and creates a visible animated splash/ripple on water contact. (M1, V1, A4)
3. **Complete bite and fight:** After a nonzero wait, the bobber floats and then visibly tugs. A timely press hooks the fish, while early/late input fails. A successful hook opens a fight in which holding and releasing reel visibly changes an on-screen tension meter, and both line snapping and successful landing can be observed. (M2, V1)
4. **Dynamic conditions:** During continuous play, sunny, rainy, and foggy weather states occur, and the world progresses through day, dawn/dusk, and night with gradual lighting and water-colour changes. A rain-only species cannot bite outside rain, and a dawn/dusk-restricted species cannot bite outside its allowed time. (M3)
5. **Fish depth:** The game exposes at least five species with distinct artwork, size ranges, habitat assignments, and fight parameters. Every successful catch opens an animated display containing the correct species name, generated size, and flavour text; rare catches also show unique colour and/or sparkle treatment. (D1, A3, A4)
6. **Three accessible habitats:** In one session, the player can walk freely on land to clearly visible shores at a light-blue calm lake, an animated-current river, and a dark-blue ocean. Each has textured/illustrated water and its own fish pool. (D2, A3)
7. **Difficulty progression:** Comparable fights demonstrate that lake fish are easiest, river fish receive perceptible current-assisted pulls, and ocean fish impose the strongest or least predictable tension challenge. (D4)
8. **Journal tracking:** Before any catch, the journal visibly lists every uncaught species as a silhouette and reports `0 / total` and `0%`. Immediately after a first catch, the correct entry is revealed and both totals update; catching the same species again does not increase unique completion. (D3)
9. **Connected fishing loop:** A player can walk to shore, charge and release a cast, see the splash, wait for a bite, hook within the timing window, manage tension, land a fish, dismiss the catch display, and see that catch in the journal, with a visible state change at every step. (V1)
10. **Connected game loop:** Starting from the styled title screen, the Play button fades into the world; the player can explore all habitats, catch fish, open and close the journal, and repeat without restarting the application. (V2, A1)
11. **Coherent presentation:** Inspection of the title, world, fish, player, HUD, journal, and catch display shows one serene illustrated art direction, recognizable character and fish sprites, detailed animated water, and themed controls rather than default UI or placeholder shapes. (A2, A3)
12. **Animation polish:** Cast charging, line travel, splash, bobber motion, bite tug, tension changes, catch presentation, weather/lighting changes, and scene transitions all visibly interpolate or animate over multiple frames; none of these required moments is a hard one-frame snap. (A4)
