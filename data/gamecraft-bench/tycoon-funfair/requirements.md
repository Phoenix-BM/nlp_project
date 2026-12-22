# Overview

Tycoon: Funfair is a complete, playable Godot 4 micro-game in which the player turns an initially bare, grid-based lot into a busy amusement park. The game combines spatial planning, cash management, guest needs, attraction queues, pricing, and upgrades. Its central loop is: build connected paths and facilities, attract and serve visible guests, earn cash, monitor satisfaction, and reinvest earnings to expand the park.

The park must behave as one connected simulation. Layout determines where guests can travel; prices and park quality affect attendance and retention; queues and unmet needs affect satisfaction; and satisfaction in turn affects the size and spending of the crowd. Player progress must persist between launches.

The presentation must be a polished, bright, cheerful, sunlit carnival. The playable park, characters, facilities, controls, and feedback must use a coherent authored visual style rather than placeholder geometry or unstyled Godot controls.

## Game Purpose

The player's goal is to grow a profitable and well-liked funfair while balancing expansion costs against guest patience and demand. A successful park has connected paths, a varied set of rides and amenities, manageable queues, reasonable prices, high satisfaction, and a visibly large moving crowd. Poor connectivity, excessive prices, insufficient variety or amenities, and long queues must create visible and economic consequences, including unhappy guests, lower spending, departures, and a thinner crowd.

# Functional Requirements

## Game Flow and Persistence

- The game shall launch into a themed title screen with controls to start a new park and to continue a saved park when one exists. **[M5]**
- Starting a new park shall initialize a bare buildable lot containing a fixed entrance gate, a small positive cash balance, and no player-built paths, rides, or amenities. **[M1, M2, M5, D6]**
- Selecting New Park when save data exists shall require confirmation before replacing that progress.
- Continuing shall enter the playable park without restarting the application and restore the saved grid layout, facility types and upgrades, cash, player-set prices, and other simulation state needed to resume the same park. **[M5]**
- The simulation clock shall advance during park play, causing guest arrivals, movement, queues, purchases, need changes, ride/service completion, departures, income, and satisfaction updates. The player shall be able to pause and resume simulation time.
- The game shall save progress to disk during play and when leaving the park through an in-game control. Save failure shall produce a visible notice rather than silently reporting success. **[M5]**

## Grid Construction and Connectivity

- The park shall display a clearly delineated buildable grid separated from the HUD and build controls. The entrance shall occupy a fixed, visually distinct location at the lot boundary. **[M1, V2]**
- The player shall be able to select a Path tool and place individual path tiles on valid, unoccupied grid cells by clicking or tapping the map. Each successful placement shall immediately create a visible textured/illustrated path tile and deduct its displayed cost. **[M1, M2, V3, D6, A3]**
- The player shall be able to select each available ride or amenity from the build interface, inspect its cost and relevant gameplay traits, preview its footprint on the grid, and place it only when its complete footprint is valid. **[M1, D1, D2, V4]**
- A placement is valid only if every required cell lies inside the buildable lot, does not overlap the entrance or another structure, and satisfies the facility's required path access. Occupied or invalid cells shall be shown with an invalid preview and shall not change the park or cash when activated.
- A path or facility purchase shall fail when cash is below its cost. The unavailable option and/or preview shall be visibly disabled or invalid, and a notice shall explain the insufficient funds; no object shall be placed and no cash shall be deducted. **[M2, V3, V4]**
- Walkable connectivity shall be computed from orthogonally adjacent path tiles connected to the entrance. A facility is guest-accessible only when its designated access/queue cell touches the entrance-connected path network. **[M1]**
- Guests shall travel only on the entrance-connected path network. They shall not cross empty ground, structures, or disconnected path components to reach a destination. Disconnected facilities shall receive no guests and shall visibly indicate that they lack access. **[M1, D4, V3]**
- Layout changes shall visibly transform the map and influence guest routes, gathering points, queues, purchases, and the park's ability to attract or retain visitors. **[M1, D6]**

## Economy and Pricing

- Current cash shall remain visible throughout park play. Every build option shall display its purchase cost before selection or placement. **[M2, D1, V1]**
- Successful construction and upgrades shall deduct their full stated costs exactly once. Guest admission and/or completed ride and amenity purchases shall add the applicable revenue to cash. **[M2, D6]**
- Cash changes shall be visibly communicated through the updating total and short-lived gain/spend feedback at the relevant guest, facility, or HUD location. **[V3, A5]**
- The player shall have at least one persistent, clearly labeled price control for admission, a ride, or a stall. It shall show the current price, permit increases and decreases within defined minimum and maximum bounds, and visibly confirm each accepted change. **[M4, V3, V4]**
- Prices shall create an explicit tradeoff: raising a price increases potential revenue per corresponding purchase but reduces perceived value, purchase willingness and/or arrival/retention; lowering it reduces revenue per purchase but improves demand and crowd potential. A price change shall feed into subsequent guest decisions and park satisfaction rather than acting only as display text. **[M3, M4]**
- Economy and demand parameters shall be balanced so the initial cash can purchase a connected starter path and at least one usable attraction, and so serving guests can fund additional construction without free builds.

## Rides, Amenities, and Upgrades

- The build menu shall offer at least four ride types. Each type shall use a recognizably different authored sprite or silhouette, have a displayed cost, and differ functionally from the others in one or more of footprint, thrill/gentleness appeal, capacity, service duration, queue throughput, draw, or income. Recoloring one asset shall not constitute a distinct ride. **[D1, A2]**
- The build menu shall also offer multiple service amenities covering at least two distinct guest needs, such as food, drink, souvenirs, or rest. Each amenity shall use distinct authored art and shall address a need or purchasing behavior different from ride excitement. **[D2, A2]**
- Rides and amenities shall expose their operational state and relevant queue or usage state when selected. Guests must be able to queue, complete the activity/service, pay when applicable, and then select another destination or leave.
- At least one attraction shall support a paid upgrade or a clearly defined higher tier. The selection UI shall show the upgrade cost and effect before purchase, and unaffordable upgrades shall be disabled. **[D5, V4]**
- A successful upgrade shall produce an observable visual change to the attraction and improve at least one consequential property such as size, draw, capacity, queue throughput, or income. The improvement shall cause a visible simulation consequence such as a larger queue/crowd, faster service, or changed earnings; a text-only stat increment is insufficient. **[D5, D6, V3]**

## Guests, Needs, and Queues

- Guests shall spawn as visible authored character sprites at the entrance, enter via connected paths, walk with animation, choose reachable destinations, wait in visible queues, buy/use services, and eventually walk back to the gate and leave. They shall never exist solely as a numeric counter. **[D4, A3, A5]**
- The guest population shall include visibly distinguishable character variants and varied preferences or changing need states. Supported motivations shall include at least thrill rides, gentle rides, food, drink, and rest, with different guests or states prioritizing different destinations. **[D3]**
- Each guest shall evaluate reachable facilities using relevant need, preference, price/value, queue length, and facility availability. Guests shall not select an unreachable facility as if it were usable.
- Needs shall change over time and in response to activities. Using the matching amenity shall satisfy the corresponding need; riding shall address the relevant entertainment preference.
- If a needed facility is absent, unreachable, unaffordable to the guest, or has an intolerable queue, the guest shall visibly show dissatisfaction through an icon, expression, animation, or state indicator and shall reduce spending, abandon the destination, and/or leave early. This outcome shall lower overall satisfaction. **[D3, M3, V3]**
- Queues shall have finite service throughput tied to facility capacity and service duration. Waiting guests shall visibly gather at the facility access area instead of disappearing, and excessive waiting shall reduce their satisfaction or patience. **[M3, D4]**
- Completed purchases shall be visible through guest/facility feedback and a corresponding cash increase. **[M2, D4, V3]**

## Satisfaction, Attendance, and Park Growth

- The HUD shall continuously show overall satisfaction as a clearly labeled bounded meter or percentage and current guest count as a separate readout. **[M3, V1]**
- Overall satisfaction shall be derived from recent or current guest experiences, including successful activities, fulfilled/unfulfilled needs, price value, queue waits, accessible path layout, and available ride/amenity variety. It shall not be a static or purely time-driven value. **[M3]**
- Relevant player and simulation events shall visibly move the satisfaction meter. Short-lived positive/negative feedback shall identify major causes such as fair/expensive prices, satisfied/unmet needs, good/long queues, lack of variety, or inaccessible destinations. **[M3, V3, A5]**
- Satisfaction and price value shall feed back into attendance and retention: a happier, better-value park shall support a higher arrival rate and/or longer visits, while an unhappy or overpriced park shall reduce arrivals and/or cause earlier departures. **[M3, M4, D4]**
- Changes in park quality shall be visible in the play area: successful operation shall produce a growing, busy crowd and popular queues, while sustained failures shall thin the paths and increase departures. **[D4]**
- New connected rides, useful amenities, variety, and meaningful upgrades shall increase the park's draw or ability to serve more guests. Reinvestment shall therefore allow the lot to evolve visibly from a bare starter area into a sprawling fairground. **[D5, D6]**

## Interface, Feedback, and Controls

- During park play, cash, guest count, and satisfaction shall occupy clear, non-overlapping HUD regions and remain visible alongside the current build tool or selection state. HUD panels shall not obscure essential grid interaction. **[V1, V2]**
- The build interface shall group paths, rides, and amenities; use recognizable icons/art; display names and costs; visibly highlight the selected tool; and render locked, invalid, or unaffordable actions differently from enabled actions. **[V4, A4]**
- The player shall be able to cancel the active build tool and select a placed attraction to access its price, status, and upgrade controls. Clickable controls shall have distinct normal, hover/focus, pressed, selected, and disabled states. **[V4]**
- Placement shall show a footprint preview before commitment, followed on success by the authored sprite, construction animation/particles, the cash deduction, and confirmation feedback. Invalid placement shall provide visible rejection feedback without mutating state. **[V3, A5]**
- Notices shall be concise, styled, non-overlapping, and time-limited unless they require player confirmation. They shall cover at least insufficient funds, invalid placement, disconnected access, successful price changes, upgrades, and save results.
- Essential controls and their bindings shall be discoverable from the title screen and/or an in-game help/pause panel.

## Visual and Audio Presentation

- Paths, grounds, entrance, rides, stalls, scenery, guests, icons, and UI shall share one coherent bright candy-coloured fairground art direction. Primary world elements shall use authored illustrated or pixel-art assets, not plain rectangles, featureless dots, or default primitives. **[A1, A2, A3]**
- Ground and path tiles shall contain surface detail while preserving clear grid and connectivity readability. Entrance, paths, rides, amenities, and guests shall be mutually distinguishable without relying on text labels alone. **[V2, A3]**
- UI chrome shall use a consistent custom theme with styled panels, buttons, meters, icons, frames, and numeric typography. Raw default Godot styling shall not remain in the title screen or primary park UI. **[V1, V4, A4]**
- Operational rides shall animate in ways appropriate to their type; guests shall animate while walking; and money, satisfaction, construction, purchase, and upgrade events shall use tweening, animation, particles, or equivalent authored feedback rather than only instant changes. **[A5]**
- The active park shall maintain ambient life through continuous ride motion, strolling/queueing crowds, and subtle fairground effects such as flags, lights, particles, or environmental animation. Effects shall not obscure grid state or controls. **[A5]**
- Music and sound effects, if included, shall follow the cheerful carnival tone, provide feedback for building, purchases, earnings, errors, and UI actions, and provide independent volume or mute controls.

## Boundary and Failure Conditions

- Attempts to build outside the lot, overlap occupied cells, cover the entrance, violate a footprint/access rule, or spend more cash than available shall leave both map and cash unchanged.
- Guest pathfinding shall handle dead ends, disconnected tiles, full queues, deleted/unavailable targets if removal is supported, and loss of a route without freezing or crossing blocked terrain; affected guests shall choose another reachable target or exit.
- Guest count, cash, prices, satisfaction, queue sizes, and need values shall remain within their defined bounds and shall not become invalid after long-running simulation.
- Loading shall tolerate absence of a save by disabling Continue. Invalid or incompatible save data shall produce a visible recovery choice and shall not crash the game.
- The playable interface shall remain legible at the project's supported window size: text and controls shall not clip, overlap, or cover one another.

# Acceptance Criteria

- **AC-BUILD:** Running `godot --headless --path /workspace/game --quit-after 5` exits with code 0 and no fatal errors.
- **AC-M1:** From a new park, the player can buy paths from the entrance and place a ride beside the connected network. Guests walk that network to the ride. A ride next to a disconnected path receives no guests and displays an access warning.
- **AC-M2:** Cash is always visible; successful building and upgrading deduct the shown amounts; a completed guest transaction increases cash; and an unaffordable action places nothing and communicates why.
- **AC-M3:** Satisfaction is visible and changes after observable positive and negative conditions. Sustained high satisfaction increases arrival/retention relative to sustained low satisfaction, which produces more departures or fewer arrivals.
- **AC-M4:** A visible price control changes an actual charge. Raising the price increases revenue per successful purchase while reducing demand/value, and lowering it produces the inverse tradeoff over subsequent guest decisions.
- **AC-M5:** The player can traverse title screen to New Park or Continue, play while time advances, save, return to the title without relaunching, and continue the saved park. Relaunching restores its cash, prices, upgrades, and layout.
- **AC-D1:** The build UI contains at least four rides with displayed costs, distinct authored silhouettes/sprites, and at least one meaningful mechanical difference per type.
- **AC-D2:** The player can build visually distinct service amenities for at least two different non-thrill needs, and guests use them to satisfy the corresponding needs.
- **AC-D3:** Guests demonstrate varied ride and service needs. An unmet need produces visible unhappiness plus a behavioral/economic consequence rather than merely changing hidden data.
- **AC-D4:** Visible character guests enter at the gate, walk paths, form queues, transact, and leave. A well-performing park visibly carries a larger crowd than the same park under sustained poor satisfaction or excessive pricing.
- **AC-D5:** At least one attraction can be upgraded for cash; its appearance and a consequential operational property change, and the resulting crowd, queue, capacity, or income effect is observable.
- **AC-D6:** Spending on paths, facilities, and upgrades visibly changes the map and increases useful capacity/draw, allowing the original bare lot to become a larger active fairground.
- **AC-V1:** Cash, guest count, satisfaction, and active build selection are simultaneously readable in separate styled HUD regions during normal play.
- **AC-V2:** A viewer can distinguish the grid, entrance, connected paths, rides, service stalls, guests, and HUD by visual treatment without depending on labels alone.
- **AC-V3:** Building, rejection, cash gains/spending, guest purchases/queues, satisfaction movement, price changes, upgrades, and saves each produce visible confirmation or state change.
- **AC-V4:** Build categories and items can be selected and placed; selection is highlighted; price and upgrade controls are reachable; and invalid/unaffordable actions have visually distinct disabled states.
- **AC-A1:** A representative full-park view presents a consistent bright, colourful amusement-park style across world art, scenery, icons, and UI, without placeholder primary elements.
- **AC-A2:** Every ride and amenity type uses recognizable authored sprite art; distinct types are not represented only by recolors or text.
- **AC-A3:** Grounds, paths, entrance, and grid have illustrated/textured surface detail, and guests are recognizable character sprites rather than dots or squares.
- **AC-A4:** Title and park interfaces use consistent themed panels, buttons, icons, meters, and numeric typography, with no raw default Godot widgets in the primary interface.
- **AC-A5:** During active play, guests walk, operational rides move, queues visibly change, and construction/economy/satisfaction events animate; the scene retains ambient motion even without immediate player input.
