# Overview

**Music Label** is a polished, playable music-label management tycoon micro-game for Godot 4. The player starts an independent label, scouts and signs artists, produces and markets albums, schedules tours, and advances the simulation one week at a time. The central challenge is allocating limited money, studio time, marketing budget, and artist stamina while reacting to changing genre trends.

The complete play loop is: title screen → start a new label → sign artists → produce albums → allocate release marketing → release albums and schedule tours → advance weeks and receive financial and artist outcomes → review quarterly results → continue managing the label or reach bankruptcy.

The game shall use a coherent, authored music-industry presentation suitable for a shippable vertical slice. Artist portraits, album covers, management-screen backgrounds, and interface decoration shall use illustrated or pixel-art assets rather than relying entirely on default Godot widgets, plain solid fills, or untextured geometric shapes.

## Game Purpose

The player’s goal is to build a successful independent label by increasing revenue, reputation, chart performance, artist fanbases, and quarterly achievements without exhausting artists or spending the label into bankruptcy. Decisions shall create visible trade-offs: more studio time can improve an album but consumes limited capacity; marketing increases exposure but costs money and has diminishing returns; tours produce income and fans but require an upfront payment and reduce morale; and releasing into a favorable genre trend increases sales.

# Functional Requirements

## Game flow and time

- The title screen shall identify the game as **Music Label** and provide a control that starts a new label.
- Starting a new label shall initialize the label’s finances, reputation, current week, genre trends, scouting pool, empty signed roster, and all release and tour state, then open the label dashboard.
- Time shall advance only in discrete one-week steps initiated through a clearly labeled control. Each advance shall resolve scheduled production, releases, album sales and streaming royalties, tours, merchandise, recurring studio rent, staff salaries, artist morale changes, and genre-trend changes that apply to that week.
- Every quarter shall comprise a defined, consistent number of weeks. At a quarter boundary, normal progression shall display a styled quarterly result screen before the player continues.
- The quarterly result screen shall summarize that quarter’s achievements and outcomes, including financial performance, label reputation, release/chart performance, and notable artist results. It shall provide a way to continue into the next quarter.
- If the label can no longer meet its financial obligations, the game shall enter a bankruptcy outcome rather than allowing unrestricted play with an unusable economy. The bankruptcy state shall clearly show the failure and provide a route to begin a new game or return to the title screen.

## Dashboard, HUD, and navigation

- A persistent HUD on management screens shall show current money, label reputation, and current week in separate, readable, non-overlapping regions.
- The main dashboard shall provide an at-a-glance signed-artist roster, upcoming release information, financial summary, and visible genre-trend chart.
- The artist roster shall be directly accessible from the dashboard. Each signed-artist entry shall show a distinct portrait, name, genre, talent, current morale, fanbase, current album status, and current marketing allocation where applicable.
- The player shall be able to navigate among distinct dashboard, scouting, studio/production, marketing/release, tour, and finance views. The active view and available actions shall be visually clear, and navigation shall preserve current game state.
- The finance view or dashboard summary shall distinguish income sources—album sales, streaming royalties, tour profit, and merchandise—from expenses—studio rent, staff salaries, artist advances, studio production, marketing, and tour costs.
- Management screens shall use authored recording-studio or label-office backgrounds. Record-sleeve styling shall frame artist and album cards, ledger styling shall identify financial information, and studio-panel styling shall frame menus and controls. Charts shall use a consistent themed palette.

## Genres and market trends

- The game shall include at least four genres: rock, pop, electronic, and hip-hop.
- Each genre shall have its own changing trend cycle; genre trends shall not all move identically. The trend chart shall show the current and recent trend level for every genre and remain available from the main management interface.
- A release’s sales/exposure calculation shall apply the current trend of the matching artist or album genre. A release during a higher trend shall receive a larger trend multiplier than the same release under otherwise identical conditions during a lower trend.
- Genre variants shall be visually distinguishable through authored genre-specific artwork or decorative assets, not solely by names or simple color swaps.
- Trend changes shall animate when weeks advance so the player can perceive market movement.

## Scouting and artist contracts

- The scouting pool shall contain at least four available artists, including different specialties across the supported genres. At least three shall always be available at the point when the signing mechanic is first evaluated.
- Every scoutable artist shall have a name, distinct authored portrait/appearance, genre specialty, talent rating, current morale, fanbase, signing advance, and at least one personality trait.
- Artists shall differ meaningfully in genre, talent, and personality. Personality traits shall modify a documented studio-related behavior or outcome, such as response to producer style, production speed, quality, or morale cost.
- Signing an artist shall require and deduct the displayed advance. Signing shall be disabled when the label cannot afford that advance.
- A successful signing shall remove the artist from the scouting pool, add them to the signed roster, commit the label to producing an album for them, and show immediate join-roster feedback.
- An artist already signed by the label shall not be signable again.

## Album production and releases

- The player shall be able to begin an album for a signed artist by allocating a positive number of production weeks and choosing exactly one producer style: **polished**, **raw**, or **experimental**.
- Starting production shall deduct its displayed studio cost and reserve/consume the selected studio time. Limited studio capacity shall prevent incompatible production bookings from using the same capacity at the same time.
- Album production shall advance with weekly time progression and display remaining time or a visible progress bar throughout production.
- Final album quality shall depend on the allocated production time, selected producer style and its fit with the artist/genre, artist talent, personality effects, and artist morale. More production investment shall be capable of changing quality; producer styles shall not be cosmetic equivalents.
- Low morale at production time shall reduce album quality relative to otherwise identical production at healthy morale.
- On completion, the album shall receive a distinct illustrated cover and become ready for marketing/release. The player shall be able to release it rather than production ending without a commercial outcome.
- A released album shall receive a chart position and generate album-sale revenue over subsequent weekly advances. It shall also contribute streaming royalties; its sales shall be affected by quality, marketing reach, fanbase, and the release-time genre trend.
- The release view shall show launch feedback and a sales history/chart. Sales totals or revenue numbers shall visibly tick upward as new results resolve.

## Marketing

- Before releasing an album, the player shall be able to allocate a finite monetary budget independently across **social media**, **radio**, **press**, and **touring** marketing channels.
- Confirming marketing shall deduct the total allocated spend from label money; the player shall not be able to confirm a total that exceeds available funds.
- Each channel shall have a different effectiveness profile across genres, so changing the allocation can change reach for the same total spend. Channels shall use distinct authored visual elements rather than identical controls distinguished only by text.
- Each channel shall have diminishing marginal returns: adding the same additional amount to a channel at a higher existing allocation shall add less reach than adding it at a lower allocation.
- The marketing screen shall show per-channel allocation and resulting reach indicators before confirmation, allowing the player to compare allocations.
- Marketing reach shall increase album sales/exposure and artist fanbase growth. Under otherwise identical conditions, a marketed release shall outperform an unmarketed release; marketing shall not be a cosmetic expense.
- The dashboard and applicable artist/album cards shall retain and display the confirmed allocation for the current release.

## Tours

- The player shall be able to schedule a tour for an eligible signed artist, with its upfront cost, duration, and expected effects shown before confirmation.
- Scheduling shall require and immediately deduct the tour’s upfront cost. A tour that the label cannot afford shall not be schedulable.
- Tours shall resolve through weekly progression, generate tour revenue and merchandise income, and grow the touring artist’s fanbase.
- Tour success and revenue shall depend on the artist’s fanbase and relevant marketing; these inputs shall produce differing results rather than a fixed return.
- Touring shall reduce artist morale, creating a trade-off between income/fan growth and artist welfare. Tour state and its remaining duration shall be visible.

## Morale, workload, and artist departure

- Each signed artist shall have a bounded, visible morale value and an understandable displayed state such as healthy, strained, or exhausted.
- Production workload and tour scheduling shall reduce morale. Album success shall affect morale, with successful outcomes improving it relative to unsuccessful outcomes.
- Low morale shall visibly reduce album quality and shall create a risk that the artist leaves the label. Leaving shall occur through a defined, state-based rule rather than arbitrary UI-only flavor.
- When morale changes, the artist card/portrait shall show a visible reaction and the game shall identify the cause and direction of the change.
- If an artist leaves, the game shall notify the player, remove the artist from the active roster, and prevent new management actions for that artist while preserving historical financial and release records.

## Economy, reputation, and records

- Label money shall be the shared constraint for advances, production/studio costs, marketing, tours, recurring studio rent, and staff salaries.
- Weekly accounting shall add album sales, streaming royalties, tour proceeds, and merchandise income, and deduct due recurring and scheduled expenses. The permanently visible money counter and financial summary shall update after resolution.
- The game shall track label reputation, total revenue, and album chart positions. Management outcomes shall be capable of changing reputation, and the player shall be able to inspect these records.
- Each weekly advance shall present visible feedback for material transactions and state changes rather than silently changing values.

## Presentation, animation, and feedback

- Artist portraits shall be real illustrated or pixel-art characters with distinct appearances. Album covers shall be illustrated objects rather than plain text placeholders.
- The dashboard, cards, charts, menus, and result screens shall share a modern creative-studio/music-industry visual language and shall not display as default Godot grey controls.
- Required action feedback shall include: an artist visibly joining the roster after signing; a production progress bar changing each week; release sales appearing on a chart; marketing reach indicators responding to allocation; and artist reactions when morale changes.
- Album release shall use a visible launch effect. The dashboard shall contain ambient activity, such as animated equalizer bars or notification pulses, without obscuring controls or required information.
- Motion shall support state comprehension: trend lines animate to new values, numeric sales updates tick toward resolved totals, and feedback completes without preventing subsequent interaction.

# Acceptance Criteria

- **BUILD — Launchability:** Running `godot --headless --path /workspace/game --quit-after 5` exits successfully with code 0 and no fatal errors.
- **M1 — Signing:** From a new game, the player can open a populated scouting pool, inspect genre/talent/morale and an advance for each artist, pay a nonzero advance, and see the selected artist’s illustrated card move into the signed roster.
- **M2 — Production:** A signed artist can receive an album with allocated studio weeks and one of three producer styles; progress advances by week, time/style change quality, and the completed release produces ongoing sales revenue with illustrated album presentation.
- **M3 — Marketing:** For a release, the player can divide paid budget among social media, radio, press, and touring; the allocation changes visible reach, later sales, and fan growth.
- **M4 — Economy:** Money remains visible during management; album and tour income and rent, salary, advance, studio, and marketing expenses change it; excessive financial failure can end in bankruptcy.
- **M5 — Complete loop:** A playable run can proceed from title to new label, signing, production, marketing, release/touring, weekly progression with shifting trends, and a quarterly results screen.
- **D1 — Genre depth:** Rock, pop, electronic, and hip-hop have visibly distinct authored treatments and independently changing charted trends; matching trend level modifies release sales.
- **D2 — Artist depth:** At least four distinct illustrated artists are scoutable with different genre specialties, talent levels, personalities, and morale values; no fewer than three are available initially.
- **D3 — Morale consequences:** Workload, tours, and album success modify visible morale; low morale reduces quality and can cause a clearly communicated artist departure.
- **D4 — Tour trade-off:** A tour costs money upfront, resolves over time, earns revenue and fans according to fanbase/marketing, and drains morale.
- **D5 — Marketing strategy:** Four visually distinct channels have different genre effectiveness and diminishing returns, making allocations with the same total budget capable of producing different reach.
- **V1 — HUD clarity:** Money, reputation, week, and the genre-trend chart are simultaneously readable in non-overlapping themed regions, and the roster is directly accessible.
- **V2 — Dashboard clarity:** Signed artists show portraits, album status, and marketing allocation; the financial summary is readable; and scouting, studio, marketing, tour, and finance screens are visually and navigationally distinct.
- **V3 — Action feedback:** Signing changes the roster, production changes a progress bar, releases populate sales charts, allocation changes reach indicators, and morale changes produce artist reactions.
- **A1 — Coherent art:** Dashboard, cards, charts, album covers, and UI consistently resemble a modern music-label/creative-studio product and do not rely entirely on programmatic shapes or default widgets.
- **A2 — Character and album art:** Each artist has a distinct authored illustrated or pixel-art portrait, and completed albums use illustrated covers.
- **A3 — Environments and charts:** Management screens use illustrated studio/office backgrounds, while charts use intentionally styled themed colors rather than flat default presentation.
- **A4 — Themed interface:** Record-sleeve artist cards, ledger-like financial displays, and studio-panel menus are implemented with authored visual assets and styled widgets.
- **A5 — Animation and atmosphere:** Trend changes animate, sales values tick up, morale reactions are visible, releases have launch effects, and at least one unobtrusive ambient dashboard element remains active.
