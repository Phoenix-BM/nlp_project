# Overview

**Cozy Harbor Delivery** is a complete 2D top-down delivery-routing micro-game for Godot 4. The player pilots a courier boat through a compact, obstacle-filled harbor, collects parcels, and delivers each parcel to its matching customer before its order timer expires. Several orders run concurrently, so route choice, order priority, and cargo capacity affect the outcome of each shift.

The playable loop shall proceed, without restarting the executable, from a styled title screen to a timed harbor shift, then to a performance-dependent results screen and an upgrade/planning screen from which another shift can begin. The game shall be composed and readable at 1280x720 and presented as a polished vertical slice rather than a prototype or debug scene.

## Game Purpose

The game shall create a cozy but consequential logistics puzzle. Its surface mood shall be warm, leisurely, and nautical, while expiring orders, constrained waterways, limited carrying capability, and competing destinations require the player to decide which parcel to collect and deliver first. Successful play shall increase earnings and/or reputation, missed orders shall reduce the achievable result, and between-shift upgrades shall visibly alter subsequent play.

# Functional Requirements

## 1. Application flow and game states

- **FR-1.1 — Launch:** The Godot 4 project shall launch successfully into the title screen without fatal errors.
- **FR-1.2 — Title screen:** Before gameplay begins, the title screen shall show the name **Cozy Harbor Delivery**, a clearly interactive Start control, a harbor-map illustration, and a visually identified courier boat. It shall use the same nautical art direction as the rest of the game.
- **FR-1.3 — Start transition:** Activating Start shall initialize a new shift and transition to the playable harbor without restarting the executable.
- **FR-1.4 — Shift:** During a shift, boat control, collision/slowdown, cargo pickup, matching delivery, active order timers, earnings/reputation updates, and a shift countdown shall all be active.
- **FR-1.5 — Shift end:** The shift shall end when its shift timer or shift meter reaches its terminal value. The game shall then display results derived from that completed shift.
- **FR-1.6 — Results:** The results screen shall display deliveries completed, earnings, performance rating, and missed orders. It shall have visually distinct high-performance and low/failure outcomes rather than showing the same generic result for every score.
- **FR-1.7 — Post-shift controls:** Results shall provide controls to retry/play another shift and return to the title screen. The continuing-shift flow shall expose the upgrade/planning screen before the next playable shift.
- **FR-1.8 — Upgrade flow:** The player shall be able to select an upgrade, continue into another shift, and observe that upgrade's effect during play, all within the same running executable.

## 2. Harbor, boat movement, and navigation

- **FR-2.1 — Top-down steering:** The player shall steer the boat in two dimensions using keyboard, mouse, or a documented combination of the two. Input shall produce continuous visible translation and turning/gliding, not teleportation.
- **FR-2.2 — Water feel:** Movement shall use responsive directional control or acceleration/deceleration so that the boat has an observable sense of momentum or water resistance.
- **FR-2.3 — Harbor boundaries:** The boat shall remain inside the navigable harbor.
- **FR-2.4 — Interior constraints:** Islands, docks, moored hulls and/or comparable interior obstacles shall constrain routes. The boat shall not pass through them. Contact shall cause collision response such as stopping, sliding, deflection/bounce, or slowdown.
- **FR-2.5 — Near-obstacle behavior:** At least one authored environmental constraint shall visibly slow or deflect the boat near or against it, supporting the intended risk of tight shortcuts.
- **FR-2.6 — Navigable map:** The map shall include connected water lanes and multiple viable routes among pickup points and destinations; obstacles shall make route choice consequential rather than leaving every point connected by an unobstructed straight line.
- **FR-2.7 — Gameplay landmarks:** The playable harbor shall visibly contain water, wooden docks, rocky islands or equivalent land obstacles, painted buoys, pickup points, waiting customers, and destination/route markers. These elements shall be recognizable from their art, not only from labels.

## 3. Orders, cargo, pickup, and delivery

- **FR-3.1 — Concurrent orders:** At least two orders shall be active simultaneously during normal play so the player must choose an order sequence. Each active order shall identify its cargo or pickup, matching destination, remaining time, and urgency/status.
- **FR-3.2 — Distinct destinations:** The harbor shall contain at least three simultaneously recognizable customers or destinations at different map locations. They shall have distinct authored customer/destination visuals and distinct cargo needs, icons, or reward/timing characteristics that affect delivery choice; names or color swaps alone are insufficient differentiation.
- **FR-3.3 — Differing urgency:** Orders shall have differing timers or priorities. At least one order shall visibly enter an urgent state while time remains.
- **FR-3.4 — Expiry:** When an order timer reaches zero before delivery, that order shall become missed, cease to be deliverable for reward, and count toward the missed-order result. Its customer shall provide visible disappointment/departure feedback.
- **FR-3.5 — Pickup eligibility:** A parcel shall be collected only when the boat reaches its pickup point and has available hold capacity.
- **FR-3.6 — Persistent cargo:** Collected cargo shall remain in a carried state until correctly delivered or otherwise resolved by the shift ending. Pickup shall visibly alter the boat silhouette/load or an icon-based HUD loadout; a transient score change or text-only notice is not sufficient.
- **FR-3.7 — Capacity decision:** The boat shall have a finite cargo capacity. The capacity and current occupied slots shall be visible, and a full hold shall reject additional pickup. This limitation, together with concurrent orders, shall make pickup and delivery sequencing affect timers, reward, or missed orders.
- **FR-3.8 — Destination matching:** Each parcel shall be associated with exactly one intended customer/destination. Reaching that destination while carrying the matching parcel shall complete and clear that order and remove the parcel from the hold.
- **FR-3.9 — Wrong destination:** A destination shall not accept cargo assigned to another customer. The game shall ignore or visibly reject the attempt without granting its delivery reward or clearing the order.
- **FR-3.10 — Successful reward:** A correct, on-time delivery shall visibly increase coins/earnings, stars, and/or reputation. The updated value shall persist through the shift and be reflected on the results screen.
- **FR-3.11 — Route guidance:** Map markers shall identify relevant pickup and destination locations. Route hints or lines shall aid navigation without obscuring obstacles or making destination matching ambiguous.
- **FR-3.12 — Order turnover:** Completed and expired orders shall be removed from the active-order list or clearly marked resolved, permitting further orders or remaining concurrent work to continue until shift end.

## 4. Shift pressure, scoring, and outcomes

- **FR-4.1 — Shift countdown:** A visible day/shift timer or meter shall continuously count down during active play and determine when the round ends.
- **FR-4.2 — Planning consequence:** Harbor travel time, obstacle layout, order urgency, and finite capacity shall ensure that changing the pickup/delivery sequence can change earnings, completion count, or missed-order count.
- **FR-4.3 — Live totals:** The gameplay HUD shall update earnings/reputation and delivery/order status immediately after successful delivery or expiry.
- **FR-4.4 — Performance calculation:** The performance rating shall be computed from actual shift outcomes, including successful deliveries and missed orders, rather than being fixed. Better completion and earnings performance shall not produce a worse rating than lower performance under otherwise equal conditions.
- **FR-4.5 — Outcome presentation:** Results shall communicate whether the shift was successful/high-rated or failed/low-rated through both the displayed rating and visibly different themed feedback.

## 5. Upgrades and persistent between-shift effects

- **FR-5.1 — Upgrade choices:** The upgrade/planning screen shall offer at least three visually distinct choices: a faster engine, a larger cargo hold, and improved route hints. Each choice shall state its gameplay effect.
- **FR-5.2 — Selection:** The player shall be able to choose an offered upgrade according to the game's displayed purchase/selection rules. The chosen upgrade shall persist into the next shift.
- **FR-5.3 — Engine effect:** The faster-engine upgrade shall measurably increase the boat's movement capability in the subsequent shift, such as maximum speed or acceleration.
- **FR-5.4 — Hold effect:** The larger-hold upgrade shall visibly increase the number of parcels the boat can carry in the subsequent shift.
- **FR-5.5 — Route-hint effect:** The route-hint upgrade shall visibly improve subsequent navigation guidance, such as by adding, extending, or clarifying route lines or destination cues.
- **FR-5.6 — Visible state:** The upgrade screen and subsequent gameplay HUD shall make the selected upgrade or its changed value/effect observable; an upgrade shall not be merely decorative.

## 6. HUD and player feedback

- **FR-6.1 — HUD regions:** During gameplay, the HUD shall show current carried cargo and capacity, active orders and their countdowns, destination hints, current earnings/reputation, and remaining shift time in clear, non-overlapping regions.
- **FR-6.2 — At-a-glance mapping:** Cargo icons in the hold, order panels, map markers, and customers shall use consistent iconography so the player can determine which cargo belongs to which destination without relying on color alone.
- **FR-6.3 — Urgency feedback:** An order approaching expiry shall use an animated warning treatment, such as a pulsing timer/panel or flashing urgent indicator, while remaining readable.
- **FR-6.4 — Pickup feedback:** Pickup shall produce visible motion or effects—such as a pop, tween, or particles—in addition to updating the persistent loadout.
- **FR-6.5 — Delivery feedback:** A correct delivery shall produce animated celebratory feedback, such as sparkles, coin motion, customer response, or an animated earnings change.
- **FR-6.6 — Rejection feedback:** A wrong-destination attempt and a full-hold pickup attempt shall provide immediate, distinguishable visual feedback and shall leave state unchanged.
- **FR-6.7 — Movement feedback:** While the boat moves, a wake, ripple, bobbing motion, or comparable animated water response shall be visible.
- **FR-6.8 — Marker feedback:** Route or destination markers shall include a subtle animated state so active objectives can be located during movement.

## 7. Visual and presentation requirements

- **FR-7.1 — Cohesive art direction:** Title, harbor, boat, cargo, customers, route indicators, HUD, upgrades, and results shall share a cozy watercolor, illustrated, or similarly authored nautical style with a consistent palette, typography, iconography, spacing, and hierarchy.
- **FR-7.2 — Authored environment art:** Water, docks, islands, buoys, boat, cargo, customers, and other major map elements shall use real sprite, tile, texture, or illustrated assets. Plain `ColorRect` fills, untextured geometry, and default Godot primitives shall not serve as the primary representation of the environment or gameplay objects.
- **FR-7.3 — Distinct asset variants:** Different destination/customer and map-element variants shall be distinguished through authored silhouettes, icons, or illustrations, not solely through programmatic shapes, labels, or color swaps.
- **FR-7.4 — Styled interface:** Order cards, cargo indicators, timers, buttons, upgrade cards, and result panels shall use a consistent custom theme with styled panels/frames, icon buttons where applicable, and custom or deliberately styled numeric typography. Raw default Godot widgets shall not dominate any screen.
- **FR-7.5 — 1280x720 readability:** At 1280x720, the boat, obstacles, cargo/pickups, customer icons, timers, route hints, and HUD shall be distinguishable. HUD elements shall not overlap one another or obscure essential navigation space, and text shall remain legible.
- **FR-7.6 — Animation breadth:** Animated feedback shall cover multiple categories, including boat/water motion, pickup, delivery/reward, urgency, and/or route markers; a single animated element is insufficient for the overall presentation.
- **FR-7.7 — State consistency:** Visual indicators shall always reflect gameplay state: carried icons match the actual hold, cleared/expired orders no longer appear active, countdowns agree with order state, earnings agree with awarded rewards, and upgrade indicators agree with active effects.

# Acceptance Criteria

- **AC-BUILD (FR-1.1):** Running `godot --headless --path /workspace/game --quit-after 5` exits with code 0 and produces no fatal errors.
- **AC-V1 (FR-1.2, FR-7.1–FR-7.4):** On launch, a styled title screen visibly contains the exact game name, Start control, harbor illustration, and identified courier boat; gameplay does not begin until Start is activated.
- **AC-V2 (FR-1.3–FR-1.8):** In one executable session, a tester can start a shift, steer to collect and correctly deliver cargo, reach shift end, view performance-derived results, visit the upgrade/planning layer, select an upgrade, and enter another shift. Retry and title controls are functional.
- **AC-M1 (FR-2.1–FR-2.2, FR-6.7):** Sustained directional input makes the illustrated boat visibly turn/glide with responsive acceleration or water resistance and visible movement feedback; it neither remains static nor teleports.
- **AC-M2 (FR-2.3–FR-2.6):** Attempting to cross an island, dock, or other interior obstacle is blocked, deflected, or slowed, and the tester must navigate around interior constraints rather than only being clamped at map edges.
- **AC-D1 (FR-2.6–FR-2.7, FR-7.2):** The navigable map visibly includes authored water lanes, docks, islands/obstacles, buoys, pickup points, customers, and route markers, and these elements guide or constrain actual play.
- **AC-M3 (FR-3.5–FR-3.7, FR-6.4):** Reaching an eligible pickup with free capacity adds the correct parcel to persistent carried state and visibly changes the boat load or icon-based loadout with animated feedback. A full hold rejects another parcel without changing carried state.
- **AC-D2 (FR-3.2, FR-3.8–FR-3.9, FR-7.3):** At least three authored, visually distinct customers/destinations are visible at different locations and demand distinguishable cargo. Their differences affect which parcel is accepted, route, reward, or timing and are not only names or color swaps.
- **AC-M4 (FR-3.8–FR-3.10, FR-6.5–FR-6.6):** Taking cargo to its matching customer clears that order, removes the cargo, visibly awards value, and plays delivery feedback. Taking it to a nonmatching customer grants nothing, clears nothing, and provides rejection or no-acceptance feedback.
- **AC-M5 (FR-3.1, FR-3.3–FR-3.4, FR-4.1–FR-4.2, FR-6.3):** Multiple orders count down concurrently with at least one visibly urgent order. Allowing one to expire marks it missed, removes its possible reward, triggers customer feedback, and changes the result; serving orders in different sequences can change the outcome.
- **AC-D3 (FR-3.7, FR-4.2):** During a shift, finite hold capacity and concurrent, differently urgent jobs create an observable sequencing decision whose choice changes reward, timing, completed deliveries, or misses.
- **AC-V3 (FR-6.1–FR-6.2, FR-7.7):** The HUD simultaneously and accurately presents cargo/capacity, active orders and timers, destination guidance, earnings/reputation, and remaining shift time in separate readable regions.
- **AC-D4 (FR-5.1–FR-5.6):** The planning screen presents authored choices for engine speed, hold capacity, and route hints. Selecting each choice in a test run causes its stated, visually observable effect in the next shift.
- **AC-D5 (FR-1.6–FR-1.7, FR-4.3–FR-4.5):** Results list deliveries, earnings, rating, and misses matching the prior shift. A strong run and a poor/missed-order run produce visibly different ratings/outcome treatment, and retry and title controls work.
- **AC-V4 (FR-6.1–FR-6.3, FR-7.5):** At 1280x720, a tester can distinguish the boat, collision obstacles, parcels, three customer identities, order countdowns, urgent state, route guidance, and all HUD totals without overlaps or ambiguous mappings.
- **AC-A1/A2/A3 (FR-7.1–FR-7.5):** All screens use a coherent cozy nautical art language; the main environment and gameplay entities use authored sprite/tile/illustrated assets; and interface chrome uses consistent custom styling and styled typography rather than raw default widgets or primitive-filled placeholders.
- **AC-A4 (FR-6.3–FR-6.8, FR-7.6):** Play visibly demonstrates animations in multiple feedback categories, including moving-boat water response plus pickup, delivery/reward, warning, or marker motion; state changes are not all silent instant snaps.
