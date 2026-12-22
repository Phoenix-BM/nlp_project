# Overview

Idle Ant Empire shall be a complete, playable Godot 4 micro-game in which the player grows an ant colony from a single queen into a large, exponentially scaling empire. The game shall connect idle food production, manual gathering, worker allocation, construction, upgrades, special-ant unlocks, seasonal threats, and prestige into one continuous progression loop. All required systems shall be reachable during a single application session.

The presentation shall depict an illustrated side-view cross-section of an underground colony. The visual language shall consistently use earthy browns and greens, recognizable ants, textured tunnels, distinct chambers, and themed interface controls.

## Game Purpose

The player's goal is to expand the colony by deciding how to allocate ants among competing jobs, using generated food and other earned progress to hatch ants, construct chambers, purchase upgrades, unlock specialized ant types, survive periodic threats, and eventually prestige. Prestige resets run-specific colony progress in exchange for permanent improvements, allowing later runs to grow faster and reach larger abbreviated values such as thousands (K), millions (M), and billions (B).

# Functional Requirements

## Application and Navigation

- **FR-01 — Godot project:** The game shall be implemented as a Godot 4 project at `/workspace/game/` and shall launch without fatal errors using `godot --headless --path /workspace/game --quit-after 5`.
- **FR-02 — Title screen:** On launch, the game shall show a title screen before gameplay. It shall contain the name “Idle Ant Empire,” a cross-section or underground-tunnel background with visible marching ants, and an interactive leaf-styled Play button.
- **FR-03 — Start transition:** Activating Play shall transition to the Colony View through a brief multi-frame fade. It shall not use a hard cut.
- **FR-04 — Session continuity:** From the Colony View, the player shall be able to access resource generation, worker assignment, purchases and upgrades, special-ant unlocks, seasonal challenges, prestige, and the enhanced post-prestige run without restarting the application.

## Colony View and Visual Simulation

- **FR-05 — Colony cross-section:** The primary gameplay screen shall present a side-view underground colony with tunnels connecting visible chambers. The queen's chamber, nursery, and food storage shall each have a distinct visual identity.
- **FR-06 — Colony activity:** Recognizable ant sprites shall move continuously between chambers, with some visibly carrying resources. Ant movement shall use smooth multi-frame motion rather than single-frame position changes.
- **FR-07 — Expandable chambers:** The player shall be able to spend resources to purchase new chambers. A purchased chamber shall be visibly constructed and added to the colony cross-section, connected by tunnels.
- **FR-08 — Construction feedback:** Chamber construction shall use a visible multi-frame build animation or tween; the completed chamber shall not appear instantaneously.
- **FR-09 — Chamber function:** Chamber purchases shall create an observable gameplay benefit, such as enabling or improving hatching, food capacity or production support, or colony growth. The interface shall state each chamber's cost and benefit before purchase.

## Resources and Gathering

- **FR-10 — Visible food state:** The Colony View shall continuously display the current food amount and current automatic food-production rate.
- **FR-11 — Idle generation:** Food shall accumulate automatically over time without clicks whenever at least one gatherer is assigned. The amount generated shall be based on gatherer count and all applicable multipliers.
- **FR-12 — Continuous counter feedback:** The food counter shall visibly tick upward during production using smooth number interpolation or repeated multi-frame updates rather than only jumping at long intervals.
- **FR-13 — Manual gathering:** The player shall have an interactive control or colony target that grants an immediate manual food boost when clicked or activated.
- **FR-14 — Manual feedback:** Every successful manual gather shall produce a visible animated effect, such as a floating gain value, resource particle, or collection pulse.
- **FR-15 — Spending validation:** A purchase shall succeed only if the player has the displayed cost. On success, the cost shall be deducted and the purchased state or benefit shall update visibly; on failure, no resource shall be deducted and the interface shall visibly indicate insufficient resources.
- **FR-16 — Number formatting:** Large resource, population, cost, and rate values shall use consistent readable abbreviations, including K, M, and B when those magnitudes are reached.

## Ant Population and Worker Assignment

- **FR-17 — Population:** The game shall track and visibly display total ants, assigned ants, and available unassigned ants. The player shall be able to spend resources or use nursery progress to hatch additional ants.
- **FR-18 — Assignment controls:** The player shall be able to increase and decrease assignments through themed buttons, sliders, or equivalent controls for all four roles: gatherers, builders, soldiers, and nurses.
- **FR-19 — Assignment invariant:** Assigned counts shall be non-negative, and the sum assigned across roles shall never exceed the current assignable population. Removing an assignment shall return that ant to the available pool.
- **FR-20 — Role effects:** Gatherers shall increase food production; builders shall contribute to digging/construction and rain-flood resistance; soldiers shall increase defence against predators; nurses shall increase egg-hatching or ant-production rate.
- **FR-21 — Immediate recalculation:** Changing a role allocation shall immediately update its displayed count and every affected production, hatching, construction, or defence rate in the UI.
- **FR-22 — Allocation tradeoff:** Assigning an available ant to one role shall make that ant unavailable to the other roles until reassigned, making resource allocation a consequential player decision.

## Upgrades and Scaling

- **FR-23 — Purchasable progression:** The Colony View shall offer upgrades and colony growth purchases funded by generated resources. Each purchase control shall show its current cost and resulting effect.
- **FR-24 — Multiplicative upgrades:** At least one purchasable upgrade shall multiply a production-related rate rather than only add a fixed amount. Applied multipliers shall be reflected in the displayed effective rates.
- **FR-25 — Exponential costs:** Repeatable or successive growth purchases shall increase in cost multiplicatively so that later levels cost progressively more than a constant linear increment.
- **FR-26 — Exponential output:** Production shall scale through the combined effects of more workers, special-ant abilities, multiplicative upgrades, chambers, and permanent prestige bonuses, allowing values to progress through K, M, and B magnitudes over multiple prestige cycles.

## Specialized Ant Types

- **FR-27 — Four unlockable types:** The game shall include leaf-cutters, fire ants, flying ants, and mega-ants as unlockable ant types. Each shall display a distinct recognizable sprite, name, locked/unlocked state, unlock condition, and ability description.
- **FR-28 — Leaf-cutters:** Unlocking leaf-cutters shall provide a food-production bonus.
- **FR-29 — Fire ants:** Unlocking fire ants shall provide a defence bonus that helps against predator challenges.
- **FR-30 — Flying ants:** Unlocking flying ants shall provide an exploration-related benefit that yields observable colony progress or resources.
- **FR-31 — Mega-ants:** Unlocking mega-ants shall provide a 10× production effect to the production scope stated in its UI description.
- **FR-32 — Unlock behavior:** A type shall remain unavailable until its displayed condition is met. Meeting and activating the unlock shall visibly change its state and immediately apply its stated ability.

## Seasonal Challenges

- **FR-33 — Periodic events:** While colony gameplay is active, seasonal challenges shall occur periodically and be announced in the interface with their type, threat, relevant defence requirement, remaining time or resolution point, and potential reward or consequence.
- **FR-34 — Rain:** Rain shall flood tunnels and evaluate builder capacity. Assigning more builders shall improve the colony's ability to survive or reduce the rain consequence.
- **FR-35 — Predator attack:** Predator attacks shall evaluate defence strength. Assigning more soldiers and obtaining fire-ant bonuses shall improve the colony's ability to survive or reduce the attack consequence.
- **FR-36 — Winter:** Winter shall reduce food availability or production and evaluate the colony's food stockpile. Entering winter with more stored food shall improve the outcome.
- **FR-37 — Consequential resolution:** Every challenge shall resolve as survived or failed based on its stated response metric. Survival shall grant visibly identified bonus resources; failure shall impose a visible gameplay consequence rather than being purely cosmetic.
- **FR-38 — Challenge animation:** Challenge announcements, active effects, and resolution shall include smooth multi-frame visual animation or tweening. Rain/flooding, predator activity, and winter effects shall be visually distinguishable.

## Prestige

- **FR-39 — Eligibility:** Prestige shall become available when the colony reaches a clearly displayed population-size threshold. Before that threshold, the prestige control shall indicate the unmet requirement.
- **FR-40 — Preview:** The prestige interface shall show the permanent benefit that the current reset will grant before the player confirms it, covering queen fertility, gathering speed, and defence strength multipliers.
- **FR-41 — Reset:** Confirming an eligible prestige shall reset run-specific resources, population, assignments, chambers, upgrades, and unlock progression to their new-run starting states while preserving and increasing the displayed permanent prestige multipliers.
- **FR-42 — Enhanced restart:** After prestige, the player shall return to a playable colony run whose effective queen fertility or hatching, gathering, and defence base rates are greater than in the preceding run because of the retained multipliers.
- **FR-43 — Prestige feedback:** Prestige shall play a visible multi-frame reset animation or tween, update the multiplier display, and transition into the enhanced restart without requiring an application restart.

## Presentation and Feedback

- **FR-44 — Coherent art direction:** Backgrounds, tunnels, chambers, ants, resources, panels, controls, and event effects shall share an illustrated earthy brown-and-green visual language. Neon, unrelated photorealistic assets, raw placeholder geometry, and plain default Godot presentation shall not be used for primary visuals.
- **FR-45 — Environment detail:** Tunnel and soil surfaces shall be textured or illustrated rather than uniform solid-color fills. Chamber artwork shall make the nursery, food storage, queen's chamber, and constructed additions visually distinguishable.
- **FR-46 — Character art:** Normal workers and each specialized ant type shall be recognizable as ants and visually distinguishable; ants shall not be represented only by solid-color dots.
- **FR-47 — Themed controls:** Counters, assignment controls, panels, purchase buttons, challenge notices, and prestige controls shall use styled widgets consistent with the colony theme rather than visibly unstyled engine defaults.
- **FR-48 — Animated state changes:** Resource collection, number changes, ant travel, chamber construction, seasonal events, prestige reset, and major scene transitions shall communicate their changes through smooth multi-frame animation or tweening.

# Acceptance Criteria

- **AC-01 (BUILD, FR-01):** Running `godot --headless --path /workspace/game --quit-after 5` exits with code 0 and reports no fatal errors.
- **AC-02 (A1, FR-02–FR-03):** Launch displays the styled title screen with the game name, underground colony imagery, marching ants, and a functional leaf-styled Play button; Play reaches gameplay through a fade.
- **AC-03 (M1, FR-10–FR-14):** With one or more gatherers assigned, the visible food counter continuously increases without input and displays a nonzero rate. Manual gathering grants food and plays a visible click effect.
- **AC-04 (M2, FR-17–FR-22):** Controls allow assignments to gatherer, builder, soldier, and nurse roles without exceeding population. Adjusting each assignment immediately changes the corresponding visible effective rate or strength.
- **AC-05 (D2, FR-05–FR-09):** The colony view visibly contains the nursery, food storage, queen's chamber, and connecting tunnels. Purchasing an affordable new chamber deducts its cost and adds it through an animated construction sequence.
- **AC-06 (D1, FR-27–FR-32):** Leaf-cutters, fire ants, flying ants, and mega-ants have distinct sprites, visible unlock conditions, and distinct operative abilities; locked types cannot be activated early, and unlocked abilities visibly affect state or rates.
- **AC-07 (D3, FR-33–FR-38):** Rain, predator, and winter challenges can occur and have distinct visuals and response requirements. Resolution produces either a bonus-resource survival result or a visible failure consequence based on builders, defence/soldiers, or food stockpile respectively.
- **AC-08 (D4, FR-23–FR-26):** Costs increase multiplicatively, at least one upgrade applies a multiplicative output bonus, and combined progression across prestige cycles can produce values displayed with K, M, and B abbreviations.
- **AC-09 (M3, FR-39–FR-43):** Prestige is unavailable below its displayed population threshold. Once eligible, its control previews fertility, gathering, and defence gains; confirmation resets run progress, preserves stronger permanent multipliers, animates the reset, and starts a faster playable run.
- **AC-10 (V1, FR-05–FR-43):** In normal play, the player can complete the connected idle loop: assign workers, generate and manually gather food, spend it on colony growth and upgrades, unlock special ants, expand population, prestige, and observe stronger post-reset rates. Every step visibly changes game state.
- **AC-11 (V2, FR-02–FR-43):** In one application session, the player can traverse title screen, colony management, resource production, upgrades, challenges, prestige, and enhanced restart without a broken control or forced application restart.
- **AC-12 (A2–A3, FR-44–FR-47):** All visible game elements use the coherent earthy illustrated style; tunnels have surface detail, chambers are distinct, ants are recognizable sprites, and primary interface widgets are themed rather than raw Godot defaults.
- **AC-13 (A4, FR-03, FR-06, FR-08, FR-12, FR-14, FR-38, FR-43, FR-48):** Observation of title-to-game transition, ant travel, food-counter updates, manual collection, chamber construction, challenge activity/resolution, and prestige confirms each uses a smooth multi-frame animation or tween and no required moment changes in a single-frame snap.
