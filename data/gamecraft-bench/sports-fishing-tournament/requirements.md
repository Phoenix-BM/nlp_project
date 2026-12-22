# Overview

Sports Fishing Tournament is a polished Godot 4 micro-game about competitive angling. The player enters timed tournament matches, studies the venue and changing weather, equips a rod, line, and lure, and uses casting and line-tension skill to land fish. Catches contribute weight to the current match, update a persistent species logbook, and earn prize money used to purchase stronger or more specialized equipment. Winning matches advances the player through a visible tournament bracket; completing the species logbook unlocks bonus tournaments.

The game shall present one coherent outdoor/nature art direction throughout. Lakes, fish, equipment, interface panels, and weather effects shall use compatible illustrated or textured artwork with a natural green-and-blue palette. Primary screens and controls shall be themed rather than left as default Godot UI.

## Game Purpose

The game shall deliver the fantasy of tournament angling under time pressure. Success shall require both preparation—choosing a lake- and weather-appropriate loadout—and execution—casting into productive areas and managing a fighting fish without snapping the line or allowing it to escape. The player shall be able to complete the entire title-to-tournament-progression loop in one application session without restarting.

# Functional Requirements

## 1. Application and Navigation

- The deliverable shall be a Godot 4 project located at `/workspace/game/` and shall launch without fatal errors using `godot --headless --path /workspace/game --quit-after 5`.
- The initial screen shall be a title screen showing the game name in rustic/outdoors-styled lettering, a non-default lakeside dawn or fishing-themed background, and an interactive Play control styled as a tackle-box latch.
- Activating Play shall transition to the tournament bracket. Screen changes shall use brief fade animations rather than hard cuts.
- From the appropriate game screens, the player shall be able to inspect the bracket, tackle shop/loadout, lake choices, and species logbook without restarting the application.
- The connected progression path shall be: title screen → tournament bracket → gear selection/shop → lake selection and fishing → catch details as catches occur → tournament results → bracket advancement or match outcome → gear purchasing and the next playable match.

## 2. Tournament Bracket and Progression

- The bracket shall visibly identify the current tournament, matchups, named or otherwise distinct AI opponents, target species, prize money, completed results, and the player's current position.
- Each match shall have a visible countdown timer. The player and the current AI opponent shall accumulate total caught weight while time remains.
- A catch shall count toward the player's match total only after it is successfully landed. The bracket or fishing HUD shall visibly update the player's weight and current ranking after each successful catch.
- When time expires, the game shall stop accepting new casts, resolve the opponent's total, and show a tournament-results presentation containing both totals and a clear win/loss outcome.
- The player advances in the bracket only when the player's qualifying total weight exceeds the opponent's total weight. The implementation shall define and consistently display the handling of an exact tie without treating a tie as outperforming the opponent.
- Winning shall award the displayed prize money and unlock the next bracket match or tournament node. A non-winning result shall not advance the bracket and shall provide a visible route to retry or otherwise continue from a valid game state.
- Tournament results and bracket advancement shall animate over multiple frames rather than appear instantaneously.

## 3. Lakes

- Lake selection shall offer at least these three playable venues, each with a displayed difficulty and gameplay description:
  - **Shallow Pond — Easy:** shallow habitat with predominantly small fish.
  - **Deep Reservoir — Medium:** deep water with a broader, varied species population.
  - **Mountain Stream — Hard:** moving mountain water containing rare trophy fish.
- Each venue shall use a recognizably different environment composition, water treatment, shoreline/background treatment, and fish population. Changing only a label or tint is insufficient.
- Lake choice shall determine which fish species can be encountered and shall interact with weather-specific availability rules. Casting location or distance shall also influence encounter opportunities so the player can search for productive or hidden trophy spots.
- Water surfaces shall be textured, illustrated, or animated; they shall not be uniform single-color fills.

## 4. Tackle Shop, Loadout, and Economy

- Before entering a fishing session, the player shall choose exactly one rod, one line, and one lure from a visible tackle-shop/loadout interface.
- The shop shall show each item's category, name, owned/locked state, price where applicable, and gameplay-relevant attributes or suitability. Equipment shall use detailed, category-recognizable icons.
- The player shall always have an owned starter option in each category, ensuring that a valid loadout can be assembled without a purchase.
- Rod choice shall affect casting distance. Line choice shall affect line strength and therefore the safe tension range or resistance to snapping. Lure choice shall affect fish attraction, including bite likelihood and/or which species and conditions it suits.
- Different equipment options shall produce observable gameplay differences; gear shall not be cosmetic-only. The loadout shall matter to species, lake, and/or weather strategy.
- Unowned gear may be purchased only when the player has at least its displayed price. A successful purchase shall deduct tournament winnings and make the item selectable. An unaffordable purchase shall leave currency and ownership unchanged and provide visible feedback.
- The player's current winnings balance and equipped rod, line, and lure shall remain visible in the shop and shall persist while navigating the current game session.

## 5. Weather

- Fishing gameplay shall support sunny, overcast, and rainy weather. The current condition shall always be named or iconically identified by a visible weather indicator.
- Weather shall change at least once during a sufficiently long tournament fishing session, rather than remaining fixed for all gameplay.
- A weather transition shall visibly animate the environment over multiple frames, such as through lighting, cloud, rain, water, and ambience changes.
- Weather shall modify fish activity and encounter probabilities or availability according to these rules:
  - Overcast weather shall increase surface activity.
  - Rain shall activate or increase bottom-feeder activity.
  - Sunny weather shall make fish favor shaded areas.
- At least some species shall have measurably different activity between weather states. Rare-species eligibility shall require both the designated lake and designated weather condition.

## 6. Casting, Bites, and Reel Mini-game

- During an active match, the player shall be able to initiate a cast. The cast shall show a smooth multi-frame casting arc and line deployment; selected rod attributes shall affect reachable casting distance.
- After the lure lands, the game shall enter a waiting-for-bite state. A bite shall occur after a nonzero wait when the current lake, location/distance, weather, lure, and eligible fish population produce an encounter. Waiting and bite states shall have distinct visual feedback.
- When a fish bites, the game shall enter a reel mini-game; a fish shall never be awarded immediately on bite.
- The reel mini-game shall show a continuously updating tension meter with clearly distinguishable low/safe/high regions, plus visible fish-fight and line/reel motion.
- Reeling shall make progress toward landing the fish while increasing line tension. Releasing or pausing the reel shall reduce tension but shall allow the fish to pull away or reduce landing progress. The player must alternate these actions based on tension and fish behavior.
- If tension exceeds the upper failure threshold for the implemented grace interval, the line shall snap and the fish shall be lost. If tension remains below the lower failure threshold while the fish escapes beyond its limit, the fish shall escape. Both failures shall provide distinct visible feedback and return the player to a valid fishing state while match time continues.
- Landing progress reaching its success threshold before either failure condition shall land the fish and open the catch screen.
- Larger/heavier fish shall fight harder through stronger, faster, or less predictable pulls and/or a narrower effective tension margin. Selected line strength shall observably affect the player's ability to withstand those pulls.
- Casting, line tension, fish fighting, and reel operation shall each be represented with smooth multi-frame animation or tweening rather than single-frame position/state changes.

## 7. Fish Species and Catch Resolution

- The game shall include at least five distinct fish species. Each species shall have its own recognizable sprite or illustration, size/weight range, habitat/lake eligibility, and fight characteristics.
- Species populations shall differ between lakes; no two lakes shall expose an identical complete population.
- At least one species shall be rare. Every rare species shall be encounterable only in its specified lake and specified weather condition, and those restrictions shall be enforced by encounter generation.
- A successfully landed fish shall receive a weight within that species' defined range. Its visual scale/size and reel difficulty shall correspond to its generated size or weight.
- The catch screen shall display the species name, catch weight, lake record status/value, and updated tournament total or ranking. It shall include a clear control to continue fishing while match time remains.
- The catch reveal and celebration shall animate over multiple frames.

## 8. Species Logbook and Unlocks

- The logbook shall list every species represented in the game. Uncaught species shall appear as undiscovered silhouettes or equivalent concealed entries; caught species shall show their name and artwork.
- For each caught species, the logbook shall store and display the largest successfully landed weight. A smaller later catch shall not replace that record; a larger catch shall replace it and trigger visible “new record” feedback on the catch screen.
- Successfully landed catches shall update the logbook immediately. Snapped-line and escaped fish shall not be recorded.
- The logbook shall communicate rare-species lake/weather clues sufficiently for completion to be achievable through play without revealing an uncaught fish as already collected.
- When every species entry has been caught at least once, the game shall visibly announce completion and unlock at least one bonus tournament. The bonus tournament shall become visible and selectable through the tournament interface.

## 9. Presentation and Feedback

- Fish shall use distinct, recognizable species artwork rather than identical sprites or solid-color primitives.
- Interface panels, buttons, meters, bracket nodes, shop cards, catch cards, and timers shall use a consistent fishing/outdoors theme and readable typography; primary UI shall not appear as raw default Godot widgets.
- The fishing HUD shall simultaneously communicate match time, player/opponent standings or weight, current weather, equipped lure or loadout access, and the current fishing action state.
- Player actions and state changes—including purchase success/failure, cast, bite, reel input, dangerous tension, line snap, fish escape, landed catch, record update, match result, prize award, and unlock—shall each produce visible feedback.
- Weather effects, casting, fish fighting, reeling, catch celebration, tournament results, and scene transitions shall be continuous multi-frame animations. Animation shall not prevent input from resuming after the presentation completes.

# Acceptance Criteria

- **BUILD — Project execution:** Running `godot --headless --path /workspace/game --quit-after 5` exits with code 0 and no fatal errors.
- **M1 — Fishing mechanic:** A tester can cast, wait for a bite, and enter a non-instant reel mini-game. Reeling raises tension and advances landing; releasing lowers tension while risking lost progress. Excessive tension snaps the line, insufficient control permits escape, and balanced control lands the fish.
- **M2 — Gear system:** Before fishing, a tester can choose a rod, line, and lure in a tackle-shop interface. Changing rod changes cast distance, changing line changes tension tolerance, and changing lure changes attraction or eligible/likely catches. Purchasable improvements use tournament winnings.
- **M3 — Weather system:** Sunny, overcast, and rainy conditions are visibly identified; weather visibly transitions during gameplay; and encounter behavior changes so surface fish favor overcast, bottom feeders favor rain, and fish seek shade in sun.
- **D1 — Lake depth:** The lake selector exposes the Shallow Pond, Deep Reservoir, and Mountain Stream with easy, medium, and hard characteristics respectively. Each has unique environmental art and a non-identical fish population.
- **D2 — Tournament:** A visible bracket shows AI matchups and results. A timed match compares accumulated catch weight, only a greater player total advances, results are shown, and winnings are awarded as advertised.
- **D3 — Species depth:** At least five species have distinct appearances, habitats, weights, and size ranges. The catch screen names the species, weight, and lake record, and a larger fish is observably harder to land.
- **D4 — Collection:** The logbook distinguishes caught from uncaught species and preserves the largest catch per species. Rare fish are obtainable only under their configured lake-and-weather combinations. Catching every species visibly unlocks selectable bonus tournament content.
- **V1 — Complete fishing loop:** In one connected run, a tester can select gear, choose a lake, cast, wait for a bite, manage reel tension, land a fish, view catch details, and confirm the logbook update, with a visible state change at every step.
- **V2 — Complete game loop:** Without restarting, a tester can proceed from title to bracket, gear selection, lake fishing, catches, tournament result, bracket advancement, and purchase/use of improved gear.
- **A1 — Title presentation:** The game opens on a lakeside-dawn or fishing-image title screen with rustic game lettering and a working, tackle-box-latch-styled Play control; it does not launch directly into fishing.
- **A2 — Visual coherence:** All inspected lake, fish, gear, weather, and UI art shares an illustrated/textured outdoor style and natural green-and-blue palette without incompatible neon, unrelated photorealism, or obvious placeholder geometry.
- **A3 — Asset and UI quality:** Water has visible texture or illustration, every species is recognizable from its artwork, gear has detailed icons, and primary controls/panels are custom themed rather than unstyled defaults.
- **A4 — Motion polish:** Casting arc, tension response, fish fight, reel motion, weather changes, catch celebration, tournament result, and scene fades each visibly interpolate over multiple frames; none of these required moments is an instantaneous snap or hard cut.
