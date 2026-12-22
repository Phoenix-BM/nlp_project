# Overview

Zoo Keeper is a complete, playable zoo-management tycoon micro-game built in Godot 4. The player starts a new zoo, develops a top-down park grid, acquires and cares for animals, serves simulated visitors, manages staff and finances, and pursues conservation objectives across advancing seasons. The presentation must be polished enough for a commercial vertical slice rather than a systems prototype.

The game’s central tradeoff is observable in play: popular animals and visitor amenities increase attendance and income, while overcrowding, unsuitable habitats, and inadequate care reduce animal welfare and make exhibits less attractive. A successful zoo therefore requires both commercial performance and animal welfare.

## Game Purpose

The player’s goal is to create a financially sustainable zoo in which animals thrive, visitors are happy, and conservation objectives are completed. Play should communicate why each species needs a particular environment and reward the player for good habitat design, compatible social groups, breeding, and genetic diversity. Each season ends with a clear assessment of the zoo’s visitor, financial, welfare, and conservation performance.

# Functional Requirements

## Game Flow and Time

- **FR-01 — Title screen:** On launch, the game shall show a styled title screen identifying the game as **Zoo Keeper** and offering an action to start a new zoo.
- **FR-02 — New zoo:** Starting a new zoo shall initialize the park grid, entrance gate, starting money, empty or starter management state, season clock, and all tracked statistics, then transition to the playable zoo view.
- **FR-03 — Complete loop:** The playable flow shall support title screen → new zoo → build/manage/observe → advancing season time → thriving or failing outcome → seasonal result screen. The player shall be able to begin another new zoo after reaching the result screen.
- **FR-04 — Time progression:** Game time shall advance visibly during management play. The HUD shall identify the current season, and season completion shall occur through a consistent, communicated timer or progress system.
- **FR-05 — Seasonal resolution:** At the end of a season, the game shall evaluate the zoo using its financial state, visitor performance, animal welfare, and conservation progress, classify the zoo as thriving or failing, and show a styled result screen. The outcome rules shall be visible to the player before or when the result is presented.
- **FR-06 — Seasonal summary:** The result screen shall show at least total visitors, visitor happiness, income, expenses, net financial result, overall animal welfare, and conservation progress for the completed season.

## Zoo View and Construction

- **FR-07 — Park view:** Management play shall use a top-down grid that visibly contains an entrance gate and separates the playable park area from the build/catalog interface.
- **FR-08 — Build interaction:** The player shall be able to select build tools, target valid grid cells, see which cells will be affected, confirm construction, and see the resulting object or terrain appear immediately. Invalid placement shall be rejected with visible feedback and shall not charge the player.
- **FR-09 — Paths:** The player shall be able to build connected paths from the entrance through the zoo. Visitors shall travel on the path network; destinations that cannot be reached from the entrance shall not be treated as accessible.
- **FR-10 — Enclosures:** The player shall create enclosures by fencing a bounded grid area. The game shall clearly distinguish enclosed cells from unenclosed park cells and prevent animals from being placed outside a valid enclosure.
- **FR-11 — Biome assignment:** Each enclosure shall be assigned one of four supported biome types: **savanna, arctic, jungle, or aquatic**. The assigned biome shall affect habitat compatibility and visibly change the enclosure’s textured terrain and environmental details.
- **FR-12 — Construction economy:** Paths, enclosures, amenities, and staff buildings shall have visible prices and deduct money when successfully constructed. An unaffordable action shall be disabled or rejected without changing the park.
- **FR-13 — Staff buildings:** At least one buildable staff facility shall support zoo operations and be visually distinct from visitor amenities.

## Animals and Welfare

- **FR-14 — Animal catalog:** The player shall be able to inspect and purchase animals from a catalog. Every animal entry shall show its species, illustrated species image, purchase cost, required biome, minimum enclosure-size requirement, temperature or biome preference, companion requirement, popularity rating, and relevant conservation/endangered status.
- **FR-15 — Species depth:** The catalog shall contain at least five species. Species shall have meaningfully different costs, popularity values, habitat requirements, and real visually distinct creature sprites—not labels, primitive shapes, or simple recolors of one sprite.
- **FR-16 — Animal placement:** A purchased animal shall be placed only in a valid enclosure with enough available space. A successful placement shall deduct the listed cost and make the animal visibly appear inside that enclosure.
- **FR-17 — Per-animal welfare:** The game shall continuously track welfare for every animal. Welfare shall respond to at least enclosure size, biome suitability, enclosure maintenance, and whether the animal’s companion requirement is met.
- **FR-18 — Mood feedback:** Each animal shall expose a visible, themed mood/welfare indicator. A change in habitat conditions shall cause the indicator and displayed welfare state to update so that happiness and stress are distinguishable without relying only on hidden values.
- **FR-19 — Habitat consequences:** A biome mismatch, undersized enclosure, poor maintenance, or unmet companion need shall cause stress and lower welfare. Suitable, adequately sized, maintained habitats with compatible companions shall improve or preserve welfare.
- **FR-20 — Welfare gameplay effect:** Stressed animals shall contribute less exhibit appeal than healthy animals, reducing visitor interest, happiness, length of stay, and/or spending. Healthy animals and good enclosure quality shall improve exhibit appeal.
- **FR-21 — Animal behavior:** Animals shall remain within their enclosures and show movement and/or idle animation appropriate to living creatures rather than remaining entirely static.

## Visitors and Amenities

- **FR-22 — Visitor simulation:** Visitors shall visibly enter through the entrance gate, walk along connected paths, stop at reachable enclosures to view animals, visit reachable amenities, and eventually leave the zoo.
- **FR-23 — Visitor identity:** Visitors shall use recognizable animated character sprites rather than dots or featureless geometric markers.
- **FR-24 — Admission and attendance:** Each admitted visitor shall generate admission income. Visitor attraction/arrival rate shall increase with animal variety, species popularity and rarity, baby animals, and enclosure quality; stressed animals shall be less attractive.
- **FR-25 — Visitor happiness:** The game shall track visitor happiness and make its current aggregate value visible. Happiness shall respond to animal variety, enclosure quality, path accessibility/layout, and amenity availability.
- **FR-26 — Happiness consequences:** Happier visitors shall stay longer and spend more than unhappy visitors under otherwise equivalent conditions.
- **FR-27 — Amenity types:** The player shall be able to build at least three visitor amenity types: **food stall, gift shop, and rest area**. Each shall have a distinct illustrated appearance and shall visibly affect nearby or visiting guests.
- **FR-28 — Amenity effects:** Food stalls and gift shops shall generate purchase income when used. Rest areas shall improve visitor happiness or length of stay. Amenity availability shall contribute to overall visitor happiness; amenities shall not be cosmetic-only.
- **FR-29 — Visitor reactions:** When viewing an exhibit or using an amenity, visitors shall visibly stop, animate, display a reaction, or otherwise change state so the interaction can be observed.

## Economy, Staff, and Management

- **FR-30 — Money economy:** Money shall be a persistent gameplay resource. Admission and applicable amenity transactions shall add money; animal acquisition, construction, and staff salaries shall subtract money. Core management content shall not be universally free.
- **FR-31 — Revenue scaling:** Increasing actual visitor admissions and purchases shall increase revenue; the game shall not award the same visitor revenue independently of visitor count.
- **FR-32 — Staff roles:** The player shall be able to hire **keepers, vets, and janitors**, with each role presented distinctly and assigned to zoo work or an operating area. Hired staff shall incur a visible recurring salary expense.
- **FR-33 — Staff effects:** Keepers shall support animal/enclosure maintenance, vets shall support animal health/welfare, and janitors shall support park cleanliness/visitor happiness. Staffing choices shall affect the corresponding simulation values rather than serving as labels only.
- **FR-34 — Staff constraints:** Hiring shall fail without sufficient money, and assignments shall only target compatible work or areas. Unstaffed or inadequately staffed needs shall produce a visible adverse management effect over time.

## Breeding and Conservation

- **FR-35 — Breeding eligibility:** Breeding shall become possible when compatible breeding animals of the same species share a suitable, sufficiently spacious, well-maintained enclosure and have adequate welfare. The interface shall communicate unmet breeding conditions.
- **FR-36 — Birth feedback:** A successful breeding event shall create a visibly identifiable baby animal in the enclosure and provide an on-screen notification or equivalent feedback.
- **FR-37 — Baby effect and choice:** A baby animal shall increase exhibit appeal/visitor draw. The player shall be able either to keep it in the zoo, subject to enclosure capacity and welfare rules, or trade it for conservation points.
- **FR-38 — Conservation goals:** The game shall provide bonus objectives beyond profit, including objectives for breeding an endangered species, maintaining genetic diversity, and reaching or maintaining an animal-welfare target.
- **FR-39 — Goal progress and rewards:** Each conservation goal shall show its condition, current progress, and completion state. Completing a goal shall award a visible reward such as conservation points or an unlock.
- **FR-40 — Conservation tracking:** Conservation progress/points shall remain visible during play and shall be included in the seasonal result.

## HUD, Feedback, and Presentation

- **FR-41 — Persistent HUD:** During management play, the HUD shall continuously show money, visitor count, overall animal welfare, conservation progress, and current season in clear, non-overlapping regions.
- **FR-42 — Management information:** Selecting an animal, enclosure, visitor, amenity, or staff member shall expose the information needed to understand its current state and relevant effects, including why an animal is stressed or why a placement/operation is invalid.
- **FR-43 — Immediate feedback:** Construction, animal placement, spending, earning, welfare changes, visitor reactions, goal completion, breeding, and failed actions shall each produce an observable visual change, notification, animation, or value update.
- **FR-44 — Visual language:** The park, characters, and interface shall share a coherent bright, educational zoo style using lush natural tones. Informational plaques or equivalent exhibit information shall reinforce the educational theme.
- **FR-45 — Authored world art:** Animals and visitors shall be illustrated or pixel-art sprites. Paths and amenities shall have illustrated appearances. Biomes shall use real textured tiles and environmental detail such as grass, snow, foliage, and water, rather than flat color fields or untextured primitive geometry.
- **FR-46 — Styled interface:** Menus, dialogs, catalogs, animal cards, result screens, and HUD elements shall use themed nature-park styling. Animal cards shall have illustrated frames, welfare indicators shall use themed icons, and panels shall use natural-material backgrounds rather than default Godot controls.
- **FR-47 — Atmosphere:** The zoo shall show ambient life through multiple details such as birds, foliage motion, water motion/features, animal idles, visitor movement, and visible amenity activity. The management view shall not read as an entirely static board.
- **FR-48 — Readability:** Paths, fences, each biome, animals, visitors, amenities, staff facilities, placement previews, and selected objects shall remain visually distinguishable at the normal gameplay zoom. UI panels shall not obscure the persistent HUD or essential build area.

## Boundary and State Rules

- **FR-49 — Grid validity:** Construction shall stay within buildable grid bounds and shall not overlap incompatible occupied cells, the entrance gate, or other protected objects.
- **FR-50 — Connectivity changes:** If building changes make an enclosure or amenity unreachable, visitors shall cease selecting it until a valid entrance-connected path exists; they shall not walk through fences or impassable terrain.
- **FR-51 — Capacity:** Enclosure capacity shall be derived from usable enclosure size and animal space requirements. Adding or retaining animals beyond the supported space shall be prevented or shall produce an explicit overcrowding welfare penalty communicated to the player.
- **FR-52 — Safe transactions:** Money, visitor count, welfare, and conservation points shall not become invalid or non-numeric. Rejected purchases, placements, trades, and hires shall not partially apply their cost or effect.
- **FR-53 — Failure communication:** If the zoo reaches a failing financial or welfare condition, the game shall clearly identify the cause and resolve it through the seasonal outcome; the player shall not be left in an unexplained, non-progressing state.

# Acceptance Criteria

- **AC-01 (FR-01–FR-06):** Launching the project shows the styled title screen. Starting a zoo enters the playable park, visible time advances through a season, and season completion produces a thriving/failing result screen containing visitor, happiness, income, expense, net, welfare, and conservation statistics, with a route to start again.
- **AC-02 (FR-07–FR-13, FR-49):** From a new zoo, the player can build a connected path and fence a valid enclosure on the top-down grid, assign savanna, arctic, jungle, or aquatic terrain, and see each biome rendered distinctly. Invalid, overlapping, out-of-bounds, and unaffordable builds are rejected without charging money.
- **AC-03 (FR-14–FR-21, FR-51):** The catalog exposes at least five visibly distinct species with different costs, popularity, and requirements. Placing an animal in a suitable enclosure displays its sprite and positive mood; changing to unsuitable size, biome, maintenance, or companion conditions visibly lowers its welfare and exhibit appeal.
- **AC-04 (FR-22–FR-29, FR-50):** Recognizable visitor sprites enter through the gate, follow connected paths, stop at exhibits, use food stalls, gift shops, and rest areas, and leave. Admission and shop use generate money, amenities alter happiness/spending or stay duration, and inaccessible destinations are not used.
- **AC-05 (FR-30–FR-34):** The permanently visible money value rises from admissions and sales and falls from construction, animals, and recurring salaries. Keepers, vets, and janitors can be hired and validly assigned, and each role produces an observable maintenance, welfare, or cleanliness/happiness effect.
- **AC-06 (FR-35–FR-40):** Compatible animals in a suitable, maintained, high-welfare enclosure can produce a visibly distinct baby. The baby increases visitor draw and can be kept or traded for conservation points. Goals for endangered breeding, genetic diversity, and welfare expose progress and grant a visible reward when completed.
- **AC-07 (FR-41–FR-43, FR-48):** Throughout management play, money, visitors, overall welfare, conservation progress, and season are simultaneously readable without overlap. Building, placement, transactions, stress, visitor interaction, breeding, goals, and rejected actions all provide immediate visible feedback.
- **AC-08 (FR-44–FR-47):** At normal play scale, the game presents a coherent bright educational zoo using authored sprites, illustrated amenities and paths, textured biome tiles, themed UI frames/icons/backgrounds, animal and visitor animation, amenity activity, and ambient environmental motion; it does not rely on default Godot styling or primitive flat shapes as final art.
- **AC-09 (FR-52–FR-53):** Repeating invalid or unaffordable actions does not corrupt counters or partly apply transactions. A failing zoo reaches a clear seasonal result that identifies whether finance and/or welfare caused the failure.
- **AC-10 — Build gate:** The Godot 4 project at `/workspace/game/` shall launch with `godot --headless --path /workspace/game --quit-after 5`, exit with status code 0, and emit no fatal errors.
