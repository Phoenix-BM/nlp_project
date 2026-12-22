# Overview

Idle Spell Tower is a polished, self-contained Godot 4 idle-defense micro-game. The player accumulates mana, expands a visible wizard tower floor by floor, researches and casts spells, and defends the tower from approaching monsters. Reaching the current height limit unlocks prestige: the tower collapses to its starting state, while permanent bonuses make the next cycle faster and allow greater progression.

The game must present one uninterrupted, playable loop: title screen → mana generation → tower construction → spell research → automated monster defense → crystal rewards → maximum tower height → prestige → stronger rebuild. All systems must be accessible in one application session without restarting the game.

## Game Purpose

The intended fantasy is arcane accumulation. The player should be able to watch mana and power build continuously, see magical energy travel through the tower, make meaningful choices about spending mana on growth, offense, defense, or storage, and observe the tower become physically taller. Active interactions—clicking the mana crystal, choosing floors, researching and manually casting spells, and assigning spells to casters—supplement an idle loop that continues to progress without constant input.

# Functional Requirements

## 1. Application and Game States

- The project shall be a Godot 4 project located at `/workspace/game/` and shall launch without fatal errors using `godot --headless --path /workspace/game --quit-after 5`.
- The application shall contain, at minimum, a Title state and a Tower Management state.
- Selecting the title screen's Play button shall transition to Tower Management through a brief animated fade; it shall not use an instantaneous cut.
- All gameplay panels and actions required for the complete loop shall be reachable from Tower Management without restarting the application.
- The game shall maintain current mana, mana generation rate, mana gained per manual burst, floors and their types, current/max tower height, research progress, unlocked spells, caster assignments, monster state, crystal rewards, and permanent prestige bonuses as explicit gameplay state.

## 2. Title Screen

- On launch, the game shall show a title screen before gameplay begins.
- The title screen shall show the name “Idle Spell Tower” in an arcane or magical display style and an interactive Play button with a visible mana glow.
- Its background shall depict a tall wizard tower against a starry sky, with magical particles visibly flowing upward. A plain solid-color or default Godot background is not acceptable.
- The Play button shall provide hover/press feedback and shall reliably start the game.

## 3. Tower Management Interface

- The primary game view shall show a vertical cross-section of the tower, the surrounding approach area at its base, and individually readable tower floors.
- A prominent mana counter and the current passive mana-per-second rate shall remain visible throughout Tower Management. Large values shall use consistent readable abbreviations such as K, M, B, and T while calculations retain their underlying numeric values.
- The interface shall expose controls for manual mana generation, floor construction, spell research, manual spell casting, auto-caster assignment, and prestige when available.
- Controls that cannot currently be used shall visibly communicate their state and reason, such as insufficient mana, incomplete research, missing caster floor, or unmet height requirement.
- UI panels, counters, buttons, tooltips, and research nodes shall use a consistent custom arcane style rather than raw default Godot styling.

## 4. Mana Generation

- Mana shall accumulate automatically over time whenever Tower Management is active; the passive rate shall never be zero during normal play because the initial floor provides base generation.
- Passive income shall be computed from base generation, contributions from relevant floors and crystal rewards, multiplicative upgrades, and permanent prestige bonuses.
- The displayed mana amount shall visibly update as passive mana is earned, and ambient mana particles shall flow between or upward through tower crystals continuously.
- The player shall be able to click a prominent mana crystal or equivalent crystal-themed button to gain an immediate mana burst.
- Each manual burst shall display multi-frame feedback at the clicked crystal, including a glow/pulse or particle burst and a floating mana-gain value; mana shall not change without visible confirmation.

## 5. Tower Floors and Growth

- The game shall support constructing at least five total visible floors before the first prestige and shall expose a finite current-cycle maximum height.
- The player shall spend mana to construct a floor and choose its function from at least these distinct floor types:
  - **Mana Generator:** increases passive mana generation.
  - **Spell Lab:** supports spell research and/or improves research speed.
  - **Crystal Storage:** improves stored-mana capacity, crystal value, or another clearly displayed growth benefit.
  - **Auto-Caster:** accepts an unlocked spell assignment and casts it automatically at monsters.
- Every floor type shall have a distinct silhouette, interior equipment, color accents, or texture that makes its function identifiable in the cross-section.
- A completed construction shall add exactly one individually visible section to the tower and update the numerical floor count.
- Floor construction shall play a smooth multi-frame build animation. Existing floors shall reposition smoothly as needed; a new floor shall not appear in a single-frame snap.
- The camera/view shall scroll or scale smoothly as floors are added so that the tower remains usable while its displayed height accurately represents the current floor count.
- Floor construction costs shall grow exponentially by floor index (a base cost multiplied by a factor greater than 1 for each successive floor), and the next cost shall be visible before purchase.
- Generation-oriented upgrades shall apply multiplicative, visibly stated bonuses rather than only fixed linear additions, allowing income to accelerate to abbreviated large-number ranges.
- If the player lacks the displayed cost or is at the current height limit, construction shall be rejected without deducting mana and the interface shall show why.

## 6. Spell Research and Manual Casting

- The game shall provide a visible research tree with prerequisite links and at least four researchable spells.
- Every research node shall show its spell name, mana cost, research duration, prerequisite/locked state, and research completion state.
- Starting research shall deduct the displayed mana cost once and begin a visible timed progress indicator. A spell shall not unlock until its research timer completes.
- Research shall continue over time without further clicks while gameplay remains active. An unaffordable, prerequisite-locked, or already researched node shall not incorrectly deduct mana or start duplicate research.
- At least four spells shall have distinguishable gameplay effects and distinguishable visuals. The set shall collectively support the intended offense, defense, and growth decisions—for example direct damage, area damage, slowing/protection, and mana/growth enhancement. Exact names and tuning may vary, but the effect of each spell shall be stated in the interface.
- An unlocked active spell shall be manually castable for an immediate effect when its target and any displayed cost/cooldown requirements are valid.
- Manual casting shall provide a themed multi-frame effect such as a projectile, beam, impact, aura, or tower pulse. Different spells shall not reuse an indistinguishable visual.
- Higher-tier spells shall be gated by research prerequisites and/or prestige level so that prestige provides access to better spells.

## 7. Monsters, Auto-Casting, and Crystal Rewards

- Recognizable magical-fantasy monsters shall spawn in the approach area and visibly move toward the tower base over time.
- Monsters shall have readable remaining health and shall be valid targets for damaging spells.
- Each Auto-Caster floor shall expose its casting rate and a control for assigning one currently researched, assignable spell. Assignment changes shall be reflected visibly on that floor or in its status panel.
- An assigned Auto-Caster shall acquire a valid monster and cast without player input according to its displayed rate. An unassigned caster or one with no valid target shall not fabricate hits or rewards.
- Every automatic cast shall play a visible spell-specific projectile or comparable traveling cast animation from its caster toward its target, followed by impact feedback.
- Damage/effects shall be applied consistently with the assigned spell's description. When a monster's health reaches zero, it shall play a multi-frame defeat animation before being removed.
- Defeated monsters shall yield mana crystals. The reward shall be communicated through visible crystal drops or crystal particles traveling toward the tower, and shall increase mana and/or a clearly displayed crystal-derived income bonus.
- Monster movement, casting, impacts, and defeat/reward collection shall be animated continuously rather than resolving only as instantaneous state changes.

## 8. Prestige and Permanent Progression

- Prestige shall become available only when the tower reaches its current maximum height. Before that point, its requirement shall be visible and the action shall be disabled.
- The prestige interface shall state the exact permanent benefits that the player will gain before confirmation, including faster mana generation, a higher maximum floor count for later cycles, and access to higher-tier/better spells.
- Confirming prestige shall play a smooth tower-collapse sequence and transition/fade into the rebuilt tower; floors shall not simply disappear in one frame.
- After prestige, the tower shall contain exactly one starting floor. Cycle-bound resources and progression, including ordinary mana, constructed floors, and other clearly identified temporary upgrades, shall reset.
- Earned prestige bonuses shall persist after the reset and immediately affect the new cycle. At minimum they shall multiply mana generation, raise the reachable maximum height, and advance the spell-tier access gate.
- The post-prestige state shall visibly identify the active permanent bonuses. With comparable actions, the rebuilt tower shall generate mana and reach prior milestones faster than in the preceding cycle, while supporting a higher eventual tower height and larger-number progression.
- Prestige shall not leave the player in a non-progressing state: the initial floor shall resume passive generation immediately after rebuilding.

## 9. Visual Direction and Feedback

- The entire game shall use one coherent illustrated magical/arcane visual language: mystical purples and blues, dark starry backgrounds, and luminous mana highlights.
- Tower floors shall use illustrated or textured surfaces and function-specific props; the tower shall not be a stack of uniform untextured color blocks.
- Monsters shall be recognizable as creatures rather than unthemed placeholder geometry. Crystals, spell effects, tower equipment, and UI ornaments shall share the same stylized rendering approach.
- The game shall avoid unrelated photorealistic assets, clashing palette choices, obvious debug art, and primary UI made from unstyled default controls.
- Continuous or recurring animated feedback shall cover magical title particles, mana flow, manual crystal clicks, floor construction and tower growth, spell casting and impact, monster approach and defeat, crystal collection, prestige collapse, and scene transitions.
- Animations shall use tweened multi-frame motion, opacity, scale, sprite frames, or particles of perceptible duration; none of the listed milestone events shall rely solely on an instantaneous state swap.

## 10. Connected Progression and Boundary Behavior

- The starting state shall provide enough passive and manual mana generation to make the first meaningful purchase achievable without any prior unlock.
- The economy shall be tuned so a player can demonstrate the connected loop—including building at least five floors, completing spell research, operating an Auto-Caster, defeating monsters, and prestiging—during a practical micro-game play session.
- Mana expenditures shall be atomic: a successful purchase deducts its displayed cost exactly once; a failed action deducts nothing.
- Resource displays, floor counts, research state, caster assignments, monster rewards, and prestige bonuses shall update to agree with the underlying state after every action.
- The player shall never be required to restart the application to move from the title screen through prestige and into an enhanced rebuilding cycle.

# Acceptance Criteria

1. **BUILD — Launchability:** Running `godot --headless --path /workspace/game --quit-after 5` exits successfully with no fatal project or script errors.
2. **M1 — Mana loop:** After entering Tower Management and providing no input, the always-visible mana counter increases from a nonzero passive rate. Clicking the mana crystal adds a burst and produces a visible animated click effect.
3. **M2 — Floor construction:** The player can spend mana to add floors. At least Mana Generator, Spell Lab, and Auto-Caster options exist, have visibly distinct appearances, and each purchase adds a visible tower section. Crystal Storage is also represented as a functional floor in accordance with the tower vision.
4. **M3 — Prestige:** At maximum height, the prestige action shows its benefits and can be confirmed. A collapse animation occurs, the tower resets to one floor, and permanent generation, maximum-height, and spell-access bonuses are retained and displayed.
5. **D1 — Research depth:** A linked research tree contains at least four spells. Each requires mana and elapsed research time, has a distinct stated effect and visual, and researched assignable spells appear in Auto-Caster assignment controls.
6. **D2 — Automated defense:** Monsters visibly approach the tower. An assigned Auto-Caster independently launches visible spell effects at them; defeated monsters animate out and award visible mana crystals that improve mana or income.
7. **D3 — Scaling:** Sampling successive floor costs demonstrates a multiplicative/exponential increase; generation upgrades multiply income; displayed resources reach abbreviated large-number units; and a prestige-enhanced cycle reaches equivalent milestones faster than the prior cycle.
8. **D4 — Physical growth:** At least five floors can be present before the first prestige. Every floor is individually visible, the tower becomes taller for each addition, and scrolling or scaling keeps the expanded cross-section viewable.
9. **V1 — Idle-loop integration:** In a single run, the player can generate mana, build functional floors, research a spell, assign it to an Auto-Caster, defeat a monster, collect its crystal reward, reach maximum height, prestige, and rebuild with stronger permanent bonuses. Every step visibly changes state.
10. **V2 — Full-flow integration:** The player can transition from the title screen into management and experience mana generation, construction, research, defense, prestige, and enhanced restart without relaunching the application or entering a dead end.
11. **A1 — Title presentation:** Launching shows a starry wizard-tower title scene with upward magical particles, the arcane-styled game name, and a glowing interactive Play button that fades into gameplay.
12. **A2 — Cohesive art:** Tower floors, spells, monsters, crystals, and UI consistently use the purple/blue arcane palette and illustrated magical style, with no conflicting photorealistic or plainly placeholder elements.
13. **A3 — Asset and UI finish:** Floor types have function-specific illustrated/ textured treatment, every spell has recognizable visual feedback, monsters read as creatures, and core controls and panels are custom styled rather than default Godot widgets.
14. **A4 — Animation polish:** Title mana particles, passive mana flow, manual bursts, construction, tower repositioning/growth, casting, monster travel and defeat, crystal collection, prestige collapse, and title/game transitions can each be observed across multiple rendered frames with smooth interpolation or animation.

These acceptance criteria are traceable to the rubric identifiers shown in bold; requirements without a rubric identifier refine behavior explicitly described by `instruction.md` and support the same end-to-end loop.
