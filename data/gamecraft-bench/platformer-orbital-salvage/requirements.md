# Overview

Orbital Salvage shall be a complete, polished 2D space-salvage physics micro-game implemented in Godot 4. The game shall present a tense industrial science-fiction setting in which the player pilots a small tug through an orbital debris field, captures wreckage with a tractor beam, and returns it to a recovery station while managing momentum, fuel, hull condition, payload behavior, and environmental hazards.

The playable loop shall connect the title screen, contract selection, field gameplay, salvage delivery or mission failure, performance results, upgrades, and subsequent contract or title navigation without requiring the executable to restart.

## Game Purpose

The game shall make inertia and towing mass the central challenge. The player must choose a contract and salvage target, plan a route through hazards, decide how aggressively to spend fuel, and determine whether to retain or abandon a dangerous payload. Successful recovery awards credits that can be reinvested in the tug, causing later contracts to play differently.

# Functional Requirements

## 1. Application and Screen Flow

- **FR-1.1 — Runtime:** The project shall run as a Godot 4 game and launch without fatal errors.
- **FR-1.2 — Title screen:** On launch, the game shall show a styled title screen containing the name **Orbital Salvage**, a starfield, drifting debris silhouettes, a recognizable tug image or outline, and a clearly labeled control that begins the game flow.
- **FR-1.3 — Contract board:** Beginning from the title screen shall open a contract-selection board. Every offered contract shall display its salvage type, estimated mass, payout, and hazard warning information before selection.
- **FR-1.4 — Mission start:** Selecting a contract shall launch the corresponding playable salvage field and make the selected contract the active mission.
- **FR-1.5 — Mission conclusion:** Successful completion or failure shall lead to a result screen that reflects the completed attempt.
- **FR-1.6 — Continued navigation:** From the result screen, the player shall be able to retry or proceed to another contract and return to the title screen. These transitions shall work without restarting the executable.

## 2. Tug Flight and Player Controls

- **FR-2.1 — Inertia:** Directional thrust input shall accelerate the tug rather than directly set its position. Releasing thrust shall preserve velocity so that the tug visibly coasts and drifts.
- **FR-2.2 — Counter-thrust:** Changing direction or slowing down shall require thrust that opposes existing momentum; the tug shall not stop instantaneously.
- **FR-2.3 — Thruster feedback:** Active thrust shall be shown by animated thruster flare and shall cause an observable change in the tug's velocity.
- **FR-2.4 — Fuel use:** Applying thrust shall consume finite fuel. Sustained or reversing burns shall visibly reduce the fuel supply.
- **FR-2.5 — Fuel consequence:** Low fuel shall produce a visible warning, and exhausted fuel shall impose a gameplay consequence, such as unavailable or reduced thrust or mission failure. Fuel shall never remain effectively infinite during a mission.
- **FR-2.6 — Control communication:** All controls required to thrust, aim or steer, activate the tractor beam, and cut the beam shall be shown in-game before or during the mission.

## 3. Tractor Beam and Salvage Towing

- **FR-3.1 — Attachment conditions:** The player shall be able to fire the tractor beam at salvage. A valid target within the beam's supported capture conditions shall become attached; invalid attempts shall not silently attach distant or unintended objects.
- **FR-3.2 — Visible link:** While attached, an animated or glowing beam shall continuously connect the tug and the actual salvage position, stretching and changing orientation over multiple frames as both objects move.
- **FR-3.3 — Physical response:** Attached salvage shall follow and respond to the tug's movement rather than merely incrementing an inventory counter. The attachment shall cause a visible lurch, trailing motion, or tension response.
- **FR-3.4 — Mass effects:** Salvage mass shall affect at least one handling property and shall be observably different across light and heavy payloads. Heavy salvage shall produce more sluggish acceleration, wider turning or greater drag, a lower towing speed, greater fuel use, or a combination of these effects.
- **FR-3.5 — Beam release:** The player shall be able to cut the beam and abandon an attached payload during play. Released salvage shall cease following the tug and remain in or continue moving through the field according to the game's physics.
- **FR-3.6 — Beam integrity:** Hazards or excessive towing stress may tear a payload loose. Such a loss shall be visibly and immediately communicated.

## 4. Contracts and Content Variety

- **FR-4.1 — Minimum variety:** At least three distinct salvage or contract types shall be available. Types may include light panels, heavy reactor cores, volatile capsules, black boxes, or equivalent authored variants.
- **FR-4.2 — Meaningful distinction:** Each salvage type shall have a visually distinct sprite or illustration and differ from another type in one or more gameplay properties: mass, payout, handling, hazard exposure, volatility, or recovery risk. Text-only renaming or color-only swapping shall not constitute a distinct type.
- **FR-4.3 — Contract objective:** Each mission shall define what salvage must be recovered and visibly track delivery progress or mission status.
- **FR-4.4 — Risk and reward:** Contract payouts and warnings shall correspond to observable mission differences. Higher-value or riskier salvage shall present greater mass, volatility, hazard exposure, routing difficulty, or another playable challenge.
- **FR-4.5 — Escalation:** Challenge shall increase across a run or later contracts through finite fuel, accumulated damage, time pressure, richer salvage placed in harder locations, more dangerous routing, or a combination of these. Escalation shall occur in gameplay and not only in descriptive text.

## 5. Hazards, Damage, and Failure

- **FR-5.1 — Active hazards:** The salvage field shall contain gameplay-affecting hazards drawn from gravity wells, drifting mines, radiation arcs, debris storms, or equivalent threats consistent with the source concept.
- **FR-5.2 — Gravity behavior:** If gravity wells are present, they shall visibly bend or redirect the tug and payload trajectory while within their influence.
- **FR-5.3 — Mine behavior:** If mines are present, contacting or entering their trigger area shall cause a visible detonation and apply damage, impulse, payload loss, or another explicit harmful effect.
- **FR-5.4 — Radiation behavior:** If radiation arcs are present, they shall telegraph activation before firing or becoming harmful, pulse through an active danger phase, and damage or disrupt the tug or payload on exposure.
- **FR-5.5 — Warning feedback:** Every damaging or redirecting hazard shall be recognizable as a threat and provide warning feedback before or during danger through animation, lighting, an indicator, audio, or a combination of these.
- **FR-5.6 — Hull state:** Hazard impacts shall be able to increase hull damage or reduce hull integrity, and the current hull state shall be visible to the player.
- **FR-5.7 — Failure conditions:** A mission shall fail when a defined critical condition occurs, including destruction from accumulated damage and any contract-specific unrecoverable state. If fuel exhaustion is configured as failure, that outcome shall be explicit. Failure shall stop normal mission progression and open the failure result state.

## 6. Recovery Station and Rewards

- **FR-6.1 — Delivery target:** The recovery station and its delivery zone shall be visually distinguishable from hazards and salvage, and the HUD shall help the player locate it.
- **FR-6.2 — Delivery validation:** Salvage shall count as delivered only when an attached required payload enters the station's valid recovery zone under the implemented delivery conditions.
- **FR-6.3 — Delivery response:** A valid delivery shall detach or secure the payload, visibly update contract progress or mission status, and award the corresponding credits.
- **FR-6.4 — Delivery feedback:** Successful recovery shall use visible animated feedback, such as a credit tally animation, recovery effect, particles, or a status transition, rather than only an instantaneous silent state change.
- **FR-6.5 — Completion:** When the active contract objective is satisfied, the mission shall transition to a victory result state.

## 7. Credits and Upgrades

- **FR-7.1 — Persistent run economy:** Successful deliveries shall add the awarded credits to the player's available balance for use between runs.
- **FR-7.2 — Upgrade interface:** A planning or upgrade screen accessible between contracts shall offer purchasable choices affecting the tug. Available categories shall include thrust power, tractor-beam strength, hull plating, fuel capacity, or a source-consistent subset with multiple choices.
- **FR-7.3 — Purchase rules:** Each upgrade shall show its category, cost, and effect. A purchase shall deduct its cost and shall be unavailable when the player lacks sufficient credits.
- **FR-7.4 — Observable effects:** Purchased upgrades shall persist into later missions and measurably alter the stated property. Examples include stronger acceleration, more reliable or capable towing, increased damage tolerance, or a larger starting fuel supply. Merely listing an upgrade without changing play shall not satisfy this requirement.

## 8. HUD and Player Feedback

- **FR-8.1 — Required HUD data:** During gameplay, the HUD shall clearly show fuel, hull damage or integrity, velocity or current thrust state, the active contract, current payload type and its value or mass when attached, total or mission credits, delivery-target direction or location, and active hazard warnings.
- **FR-8.2 — State accuracy:** HUD values and indicators shall update as their underlying states change, including fuel consumption, damage, attachment or release, delivery progress, credit awards, and hazard phases.
- **FR-8.3 — Spatial clarity:** HUD regions shall not overlap each other or obscure the tug, nearby salvage, immediate hazards, or the recovery zone at the target resolution of 1280x720.
- **FR-8.4 — Critical alerts:** Low fuel, severe hull damage, payload loss, imminent radiation discharge, and comparable critical states shall use visually prominent feedback distinct from normal status display.
- **FR-8.5 — Motion feedback:** Thrusters, the tractor beam, trailing salvage, hazard warnings, delivery rewards, and major screen or state changes shall use animation, tweening, particles, or equivalent temporal feedback. The game shall not present all state changes as silent instantaneous snaps.

## 9. Results and Replay

- **FR-9.1 — Outcome distinction:** Results shall visibly identify victory or failure and shall not use the same generic outcome regardless of performance.
- **FR-9.2 — Performance summary:** Every result screen shall show credits earned, fuel spent, salvage delivered, and hull damage taken for the preceding mission attempt. Values shall be derived from that attempt.
- **FR-9.3 — Result controls:** The result screen shall provide clearly labeled controls for retrying or continuing to another contract and for returning to the title screen.
- **FR-9.4 — Retry reset:** Retrying shall reset mission-local state, including tug position and motion, field objects, objective progress, fuel, damage, and temporary warnings, while retaining intended persistent credits and purchased upgrades.

## 10. Visual and Presentation Requirements

- **FR-10.1 — Art direction:** Title, gameplay, contracts, upgrades, HUD, and results shall share a coherent industrial-space art direction with consistent palette, typography, iconography, spacing, and hierarchy suitable for a publishable vertical slice.
- **FR-10.2 — Authored imagery:** The tug, each salvage type, tractor beam, recovery station, asteroids or debris, hazards, starfield, and major screen imagery shall use recognizable authored sprite, illustrated, pixel-art, textured, or procedural-art assets. Primary objects shall not be represented solely by untextured geometric primitives, solid-color rectangles, or debug shapes.
- **FR-10.3 — Styled interface:** Contract cards, gauges, warnings, upgrade choices, buttons, and result panels shall use consistent custom visual styling, including themed widgets, custom panels, icons, illustrated frames, and/or StyleBoxes. Primary UI shall not retain the visibly raw Godot default appearance.
- **FR-10.4 — Typography:** Numeric HUD text and interface typography shall use a deliberate custom or consistently styled font treatment that remains legible at 1280x720.
- **FR-10.5 — Gameplay readability:** At 1280x720, the tug, different salvage types, active beam, station and delivery zone, hazards and their active phases, HUD, and contract information shall be mutually distinguishable without ambiguous overlap.
- **FR-10.6 — Visual continuity:** Screens and gameplay elements shall appear as parts of the same product; placeholder or mismatched art shall not dominate any required screen.

# Acceptance Criteria

## Build and End-to-End Flow

- **AC-BUILD (FR-1.1):** Running `godot --headless --path /workspace/game --quit-after 5` exits with code 0 and reports no fatal error.
- **AC-V1 (FR-1.2, FR-10.1–FR-10.4):** Launching the game displays the Orbital Salvage title, a clear start/contract control, and authored starfield, tug, and debris imagery in a styled interface.
- **AC-V2 (FR-1.3–FR-1.6, FR-6.5, FR-9.3):** In one uninterrupted execution, a tester can navigate from title to contract selection, play a mission, reach either delivery or failure results, and use retry/next-contract and title navigation.

## Core Mechanics

- **AC-M1 (FR-2.1–FR-2.3):** Holding thrust visibly accelerates the tug and animates its thrusters; releasing thrust leaves it coasting over multiple frames; counter-thrust is needed to stop or reverse.
- **AC-M2 (FR-3.1–FR-3.3):** Firing the beam at a valid salvage target creates a continuously adjusting visible link, and the salvage physically follows and responds while the tug moves over multiple frames.
- **AC-M3 (FR-3.4, FR-4.1–FR-4.2):** Towing a heavy salvage type produces an observable handling, speed, or fuel-consumption difference from towing a light type; the compared objects also have distinct authored visuals.
- **AC-M4 (FR-5.1–FR-5.5):** At least one field hazard visibly warns the player and then redirects, damages, disrupts, or detaches the tug or payload when its gameplay condition is met.
- **AC-M5 (FR-2.4–FR-2.5):** Thrust reduces the displayed finite fuel supply; low fuel triggers a warning; reaching zero causes the documented reduced-thrust, disabled-thrust, or failure behavior.

## Content, Progression, and Outcomes

- **AC-D1 (FR-4.3, FR-6.1–FR-6.5):** Bringing a valid attached objective into the recovery zone visibly secures it, changes objective or mission state, awards credits, and can complete the contract.
- **AC-D2 (FR-4.1–FR-4.2):** At least three salvage or contract types can be inspected or encountered, each with a distinct authored visual identity and a meaningful difference in mass, payout, handling, volatility, hazard exposure, or recovery risk.
- **AC-D3 (FR-4.4–FR-4.5):** Comparing earlier/easier and later/harder play reveals an actual increase in pressure through resources, damage, timing, target placement, hazard routing, or another implemented gameplay variable.
- **AC-D4 (FR-7.1–FR-7.4):** A tester can earn credits, buy an affordable upgrade between missions, observe the deduction, begin a later mission, and verify that the purchased stat changes its stated gameplay behavior.
- **AC-D5 (FR-9.1–FR-9.4):** Both victory and failure lead to clearly distinguished results that report attempt-specific credits earned, fuel spent, salvage delivered, and damage taken, with working retry/continue and title controls.

## Interface, Visuals, and Feedback

- **AC-V3 (FR-8.1–FR-8.4):** During a mission, a tester can determine remaining fuel and hull, motion/thrust state, active contract, attached salvage value or mass, credits, delivery direction, and imminent hazards without relying on debug output.
- **AC-V4 (FR-8.3, FR-10.5):** At 1280x720, all required gameplay objects, warnings, contract data, and controls remain legible, distinguishable, and free of consequential overlap.
- **AC-A1 (FR-10.1, FR-10.6):** Title, contract board, field, upgrades, HUD, and results use a consistent industrial-space palette, typography, iconography, spacing, and hierarchy with no screen dominated by default or placeholder presentation.
- **AC-A2 (FR-4.2, FR-10.2):** The environment and interactive objects use recognizable authored sprite, illustrated, pixel-art, textured, or procedural artwork; distinct content is not conveyed only through labels, color swaps, or untextured shapes.
- **AC-A3 (FR-8.1, FR-10.3–FR-10.4):** Gauges, cards, indicators, menus, and result panels share custom chrome and styled typography rather than visibly raw default Godot widgets.
- **AC-A4 (FR-2.3, FR-3.2–FR-3.3, FR-5.5, FR-6.4, FR-8.5):** Across one mission, the tester can observe thruster flare, an adjusting/glowing beam, trailing payload motion, animated hazard warning, animated delivery reward, and temporal feedback for major state changes.
