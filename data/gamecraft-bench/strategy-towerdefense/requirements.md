# Overview

This specification defines a complete 2D tower-defense micro-game implemented in Godot 4. The game shall present a polished, cold-industrial campaign in which the player spends regenerating Deployment Points (DP) to place defenders on a grid, counters increasingly varied enemy waves moving along authored routes, and protects a vulnerable base endpoint. It shall run as a cohesive vertical slice rather than as a mechanics prototype, with finished menus, battlefield art, combat feedback, progression, persistence, and replay flow.

The required user flow is: title screen → new or loaded campaign → stage select → deployment and combat → victory or defeat → retry, stage select, or title. Every transition shall occur in-game without requiring the application to be relaunched.

## Game Purpose

The game shall create a spatial puzzle under escalating time and resource pressure. Players must read the selected mission's enemy composition, choose among tactically distinct defenders, commit limited DP to legal positions, and adapt their defense as later waves introduce greater or different threats. Placement timing and location shall matter: saving for a powerful defender must carry the risk that enemies arrive before enough DP is available, while early low-cost deployment must reduce the player's resources for later responses.

# Functional Requirements

## 1. Runtime and Game Structure

- **FR-1.1** The deliverable shall be a Godot 4 project that starts successfully at `/workspace/game/` with `godot --headless --path /workspace/game --quit-after 5`, exits with code 0, and emits no fatal errors.
- **FR-1.2** The game shall target a 1280×720 presentation and keep all required controls, counters, paths, combatants, and messages legible and non-overlapping at that resolution.
- **FR-1.3** The game shall include distinct title, stage-select, battle, pause, and battle-result states connected by functional navigation.
- **FR-1.4** Scene changes shall not require a process restart and shall preserve campaign state unless the player explicitly starts a new campaign.

## 2. Title, Save, and Campaign Entry

- **FR-2.1** The title screen shall use a cold industrial visual theme and provide controls to start a fresh campaign, load saved campaign progress when a save exists, and quit the game.
- **FR-2.2** Starting a fresh campaign shall initialize completed-stage and unlocked-stage state. The first stage shall be unlocked initially; later stages shall follow the progression rules in Section 10.
- **FR-2.3** Loading shall restore, at minimum, which stages have been completed and which stages are unlocked.
- **FR-2.4** If no valid save exists, the interface shall prevent or clearly reject loading rather than enter an undefined state.
- **FR-2.5** Starting a fresh campaign when saved progress exists shall clearly communicate that campaign progression is being reset before replacement, or otherwise use a separate new-campaign state that does not silently masquerade as the loaded campaign.

## 3. Stage Selection and Mission Content

- **FR-3.1** The stage-select screen shall present at least two selectable stages or maps.
- **FR-3.2** Each stage entry shall visibly identify its availability state, mission difficulty, and a preview or concise hint of the enemy composition.
- **FR-3.3** Locked stages shall not start when selected and shall provide a clear locked-state response.
- **FR-3.4** Entering different stages shall change the battle experience. At least two stages shall differ tactically in path geometry, legal deployment zones, terrain effects or layout constraints, and/or enemy composition; they shall not be the same layout with only a recolor.
- **FR-3.5** The two required maps shall also have visibly distinct environmental identities, using different authored terrain, structure, or route artwork consistent with the shared industrial setting.

## 4. Battlefield Layout and Readability

- **FR-4.1** Each battlefield shall be a visible grid containing an authored enemy spawn point, one or more fixed path corridors, a base endpoint, legal deployable tiles, and blocked/non-deployable terrain.
- **FR-4.2** Spawn points, routes, base endpoints, legal deployment tiles, and blocked tiles shall be distinguishable by themed visual treatment without requiring explanatory source code or text labels alone.
- **FR-4.3** Route artwork shall read as physical roads, tracks, pipes, or another setting-appropriate corridor rather than as an untextured line or rectangle.
- **FR-4.4** Battlefield surfaces shall include authored texture or environmental detail. Deployable zones shall look integrated into the environment while remaining immediately recognizable.
- **FR-4.5** The battlefield shall keep active defenders, enemies, HP indicators, projectiles or attack effects, and route direction readable at gameplay scale.

## 5. Deployment Points and Defender Placement

- **FR-5.1** Every battle shall begin with a defined DP value, and DP shall increase automatically over time at a stable, observable tick or rate up to any explicitly displayed cap.
- **FR-5.2** The battle HUD shall display the current DP continuously.
- **FR-5.3** A persistent card hand shall show every currently available defender type. Each card shall show authored icon art, the defender's DP cost, and a concise visual or textual cue to its tactical role.
- **FR-5.4** The player shall deploy a defender by dragging its card to a tile or by selecting the card and then selecting a tile.
- **FR-5.5** While placement is active, the game shall visibly show the selected card, a placement ghost or equivalent tile preview, valid versus invalid placement status, and the prospective defender's attack range when relevant.
- **FR-5.6** A placement is legal only when the destination is a designated deployable tile, is not occupied, and the player has at least the card's DP cost. Any defender-specific terrain restriction shall also be satisfied and visibly communicated.
- **FR-5.7** A legal placement shall create exactly one defender at the selected tile, subtract exactly its displayed DP cost, and produce an immediate visible placement confirmation.
- **FR-5.8** An illegal placement, occupied-tile placement, or placement attempted with insufficient DP shall create no defender and subtract no DP. It shall produce an unmistakable failure cue that distinguishes insufficient funds from an invalid tile through text, iconography, color, animation, or a combination of these.
- **FR-5.9** Once placed, a defender shall remain committed to its tile until defeated or until changed by an explicitly implemented strategic-layer action. Defenders shall not be freely repositionable by accidental dragging.

## 6. Defender Roster and Roles

- **FR-6.1** The playable roster shall include at least three defender types available through the card hand.
- **FR-6.2** Each defender type shall use distinct authored card art and an in-world sprite with a distinct silhouette; defender types shall not be represented solely by labels, primitive shapes, or recolors.
- **FR-6.3** Defender types shall have meaningfully different gameplay behavior or statistics that support at least three distinct tactical roles, such as blocking, ranged single-target damage, area damage, slowing/support, anti-air coverage, or a high-cost elite role.
- **FR-6.4** The roster differences shall affect placement and purchase decisions. Differences shall include relevant combinations of cost, HP, blocking capacity, attack damage, attack interval, range, target rules, damage area, or status effects.
- **FR-6.5** A blocker shall be capable of halting or engaging eligible ground enemies on the route according to a defined block capacity. Blocked enemies shall stop advancing until they can proceed, while flying enemies shall bypass blocking.
- **FR-6.6** Each defender capable of attacking shall automatically acquire eligible enemies within its defined range and apply damage according to its attack interval and targeting rules.
- **FR-6.7** Defender HP shall decrease when it receives enemy attacks. A defender at zero HP shall play visible death feedback and be removed from the battlefield, freeing its tile after removal.

## 7. Enemy Roster, Movement, and Leaks

- **FR-7.1** At least three functionally and visually distinct enemy types shall appear across the campaign's waves.
- **FR-7.2** Each enemy type shall have authored sprite art and a readable silhouette or animation at gameplay scale. Types shall not differ only by name or tint.
- **FR-7.3** Enemy types shall differ in gameplay-relevant ways such as maximum HP, movement speed, armor or damage resistance, attack strength, swarm quantity, flying behavior, and/or base leak damage.
- **FR-7.4** The enemy roster shall include threat combinations that reward different responses. At minimum, the campaign shall communicate and realize fast scouts, durable or armored brutes, and flying threats that bypass blockers; defenders must have rules that allow these differences to influence targeting or placement priorities.
- **FR-7.5** Each enemy shall spawn at the authored spawn point and follow the stage's fixed route in order toward the base. Enemies shall not wander or select random off-route movement.
- **FR-7.6** An eligible ground enemy encountering an available blocker shall stop, engage it, and damage its HP according to the enemy's combat rules. An enemy shall resume movement after the blocker is removed or can no longer block it.
- **FR-7.7** Enemy HP shall decrease from defender attacks, with its current state shown by a readable HP bar or equivalent meter. An enemy at zero HP shall play visible death feedback and be removed from play.
- **FR-7.8** An enemy that reaches the base endpoint shall be removed as a leak and reduce base life by that enemy type's defined leak value. The loss shall be reflected immediately in the HUD and accompanied by a visible base-hit or leak effect.

## 8. Combat and Feedback

- **FR-8.1** Defender targeting, attack cadence, damage, enemy defense/armor behavior, blocking, and enemy counterattacks shall be simulation rules that change HP and outcomes; combat shall not be decorative.
- **FR-8.2** Defenders shall attack only targets allowed by their targeting rules. If flying enemies are included, at least one deployable defender shall be clearly capable of attacking them.
- **FR-8.3** Ranged and area attacks shall show a projectile, beam, muzzle action, impact effect, or equivalent styled visual that connects the attacker to the affected target or area.
- **FR-8.4** Melee/contact engagements shall show attack motion or impact feedback. Damage shall cause visible HP change on both defenders and enemies as applicable.
- **FR-8.5** Placement, attack, impact, death, and leak feedback shall share the game's authored visual style and shall remain distinguishable during simultaneous action.

## 9. Waves and Escalation

- **FR-9.1** Each stage shall contain at least two discrete waves. Waves shall have an identifiable beginning, finite spawn schedule, and completion condition.
- **FR-9.2** The HUD shall continuously show the current wave number and total wave count or equivalent wave progress.
- **FR-9.3** There shall be a readable pacing interval, countdown, or other transition between waves rather than spawning the entire stage population at once.
- **FR-9.4** Later waves shall increase or alter pressure through enemy quantity, composition, speed, HP, armor, flying behavior, spawn cadence, or multiple simultaneous pressure points. A wave-number label change without a gameplay change is insufficient.
- **FR-9.5** The stage shall not declare victory merely because the final spawn occurred. Victory requires the final wave's entire spawn schedule to finish and every remaining enemy from that wave to be defeated before reaching the base or resolved as a leak while base life remains above zero.
- **FR-9.6** The combination of pre-stage enemy hints and in-battle wave composition shall give the player enough information to make defender investment decisions rather than relying entirely on surprise.

## 10. Base Life, Victory, Defeat, and Progression

- **FR-10.1** Every battle shall start with a defined positive base-life value, shown continuously in a stable HUD region.
- **FR-10.2** Base life shall never display below zero. When it reaches zero, active spawning and combat resolution shall stop and the battle shall enter defeat exactly once.
- **FR-10.3** Defeat shall display a clearly styled result overlay and offer at least Retry and Return to Stage Select actions.
- **FR-10.4** Clearing the final wave under the conditions of FR-9.5 shall enter victory exactly once and display a clearly styled result overlay.
- **FR-10.5** First-time victory shall mark the current stage complete and unlock the next stage in campaign order when one exists. Replaying an already completed stage shall not revoke or corrupt progress.
- **FR-10.6** Completion and unlock changes shall be saved persistently and restored by Load after the application is closed and reopened.
- **FR-10.7** The victory result shall offer at least Retry and Return to Stage Select; it may additionally offer Next Stage when an unlocked next stage exists.
- **FR-10.8** Retry shall reset the selected stage to its initial DP, base life, defenders, enemies, wave schedule, and strategic-layer state without resetting campaign completion data.
- **FR-10.9** The player shall be able to return from battle to stage select and return from stage select to the title screen without relaunching. Battle exit shall use a pause or confirmation flow so an ordinary click cannot silently discard the active run.

## 11. Additional Strategic Layer

- **FR-11.1** The game shall include at least one usable strategic system beyond initial card placement, such as in-battle defender upgrades, cooldown abilities, directional facing, terrain bonuses, explicit economy tradeoffs, or defender/content unlocks earned through stage completion.
- **FR-11.2** The chosen system shall be available through visible, styled controls or map cues and shall alter live gameplay rules, available choices, or future campaign choices. Static explanatory text or a disconnected control with no effect does not satisfy this requirement.
- **FR-11.3** The system shall impose a meaningful constraint such as a DP cost, cooldown, mutually exclusive choice, positioning condition, or progression prerequisite.
- **FR-11.4** Using the system shall produce immediate visual confirmation and make its resulting state inspectable, for example through changed card/unit art, a level marker, a cooldown meter, a range or facing overlay, a terrain-effect indicator, or an unlock presentation.
- **FR-11.5** If upgrades are used, each upgrade shall define its cost and gameplay effect, reject activation when its conditions are unmet without charging the player, and persist for the remainder of the current battle unless explicitly stated otherwise.

## 12. HUD, Pause, and Interface Behavior

- **FR-12.1** The battle HUD shall place DP, wave progress, base life, and the card hand in stable framed regions that do not cover the route, base, spawn, or main combat area.
- **FR-12.2** Unit costs and availability shall remain readable before and during placement. Unaffordable cards shall be visibly differentiated without hiding their cost or role.
- **FR-12.3** The pause control shall halt enemy movement, wave timing, DP generation, attack timing, and cooldown timing, and shall expose Resume, Retry, Stage Select, and Title navigation as appropriate.
- **FR-12.4** Buttons, cards, and interactive map states shall have clear idle, hover/focus, pressed/selected, disabled, and invalid states where applicable.
- **FR-12.5** Title, stage-select, pause, and result controls shall be legible, consistently styled, and operable without clipping or overlap at 1280×720.
- **FR-12.6** Result messages shall remain visible until the player chooses an action; they shall not appear only as transient text.

## 13. Art Direction and Presentation Polish

- **FR-13.1** Title, stage select, maps, defenders, enemies, effects, cards, HUD chrome, pause, and result overlays shall share a coherent cold-industrial palette, typography treatment, rendering style, and level of finish.
- **FR-13.2** Primary units, enemies, terrain, route elements, card icons, and effects shall use authored illustrated, pixel-art, or otherwise production-ready visual assets. Plain boxes, circles, flat ColorRect placeholders, default Godot controls, and text-only identity shall not represent final game content.
- **FR-13.3** Each primary defender and enemy type shall have a distinct final-art silhouette. Recoloring one identical sprite is insufficient to communicate a separate type.
- **FR-13.4** The interface shall use custom panels, frames, icons, typography, and states rather than naked default Godot widgets or debug labels scattered over gameplay.
- **FR-13.5** Card hover/selection and drag, defender attacks, projectiles or contact impacts, enemy and defender deaths, base leaks, result presentation, and major scene transitions shall use authored animation, multi-frame sprite motion, tweening, or an equivalent visible motion treatment.
- **FR-13.6** Scene transitions and overlays shall not create an interval in which required controls can be accidentally activated, duplicated, or left visually overlapping.

## 14. Boundary and Consistency Rules

- **FR-14.1** DP spending, enemy death, defender death, leak damage, victory, defeat, wave advancement, and save updates shall each be applied exactly once per triggering event.
- **FR-14.2** Removing a defender or enemy shall also remove or invalidate its targeting, blocking, collision, and pending attack participation so a dead entity cannot deal further damage.
- **FR-14.3** If defeat and final-wave clearance could occur in the same update, base life reaching zero shall resolve as defeat; victory requires positive base life.
- **FR-14.4** During pause, results, and scene transitions, battlefield placement and strategic actions shall be disabled unless the displayed overlay explicitly supports them.
- **FR-14.5** All player-facing terminology shall consistently use “Deployment Points” or “DP,” “base life,” “wave,” “defender,” “enemy,” “stage,” and “deployable tile” for the concepts defined in this specification.

# Acceptance Criteria

## AC-1 — Build and Complete Navigation (FR-1, FR-2, FR-3, FR-10, FR-12)

Given the project is launched with the specified Godot headless command, it exits successfully without fatal errors. In an interactive run, the player can reach the title screen, begin a new campaign, open stage select, enter an unlocked stage, pause and resume, finish in victory or defeat, retry, and navigate back through stage select to title without relaunching. Load is disabled or rejected clearly before a save exists.

## AC-2 — Deployment Loop (FR-4, FR-5, FR-6, FR-12)

During one battle, DP visibly increases over time and at least three distinct defender cards show icon art, role cues, and costs. The player selects or drags a card, sees placement and range feedback, places it on a legal unoccupied tile, observes one defender appear and the exact cost deducted, then attempts both an invalid-tile placement and an unaffordable placement. Each failed attempt places nothing, deducts nothing, and produces an unmistakable reason-appropriate cue.

## AC-3 — Integrated Pathing, Combat, Death, and Leak (FR-6, FR-7, FR-8, FR-14)

An enemy visibly travels from its authored spawn along the fixed path, stops to fight an eligible blocker, and both combatants lose HP according to their rules. Defender attacks show attack and impact feedback. Reducing an entity to zero HP removes it with a death effect. In the same or another observable run, an enemy reaches the base, disappears as a leak, and causes an immediate visible base-life reduction and base-hit cue.

## AC-4 — Meaningful Waves and Resolution (FR-9, FR-10)

A stage presents at least two discrete waves separated by observable pacing. A later wave differs materially in quantity, type, speed, HP, armor, flying behavior, or cadence and increases or changes pressure. The displayed wave progress updates correctly. Victory does not occur until the final spawn schedule and all surviving final-wave enemies are resolved, and zero base life produces defeat rather than victory.

## AC-5 — Defender and Enemy Depth (FR-6, FR-7, FR-13)

The playable content includes at least three defenders with distinct final-art silhouettes, costs, stats or behavior, and tactical roles, plus at least three enemies with distinct final-art silhouettes and gameplay behavior. Fast scouts, durable/armored brutes, and blocking-immune flying threats are observable across campaign waves, and the roster provides choices that make their counters meaningfully different.

## AC-6 — Multiple Tactical Stages (FR-3, FR-4, FR-13)

Stage select exposes at least two stages through campaign progression. Playing each demonstrates a different tactical layout or composition and visibly different authored environmental identity; the stages do not reuse one board with only names or palette changes. Each battlefield clearly distinguishes spawn, route, base, deployable tiles, blocked terrain, defenders, and enemies at 1280×720.

## AC-7 — Strategic Layer (FR-11)

During play, the player can activate the implemented secondary strategic system through visible controls or map cues. The action checks and consumes its stated cost, cooldown, positioning rule, or prerequisite; changes gameplay or available choices; and displays a persistent or immediate visual indication of the result. Attempting it without satisfying its condition fails without incorrectly consuming resources.

## AC-8 — Persistent Campaign Progress (FR-2, FR-3, FR-10)

On a fresh campaign only the intended starting stage is available. Winning it marks it completed and unlocks the next stage on stage select. After returning to title or closing and reopening the game, Load restores both completion and unlock state. Retry resets only the current battle state, and replaying a completed stage neither relocks content nor duplicates/corrupts progression.

## AC-9 — Stable, Complete Game-State UI (FR-5, FR-9, FR-10, FR-12)

At all times during battle, DP, current/total wave progress, base life, defender cards, and card costs occupy stable, framed, non-overlapping regions. Pause/retry/navigation controls remain legible, and victory or defeat appears in a styled persistent result overlay. None of these elements obscures critical route action or clips at 1280×720.

## AC-10 — Authored Presentation and Feedback (FR-4, FR-5, FR-7, FR-8, FR-13)

Screenshots of title, stage select, both battlefields, and results show one coherent cold-industrial art direction with finished environment art, custom UI chrome, illustrated defender/enemy/card assets, and no primary gameplay object represented by a primitive placeholder. Interactive observation confirms styled hover/selection/disabled states, animated card placement, attack/projectile or contact motion, impacts, deaths, leaks, result presentation, and authored scene transitions.
