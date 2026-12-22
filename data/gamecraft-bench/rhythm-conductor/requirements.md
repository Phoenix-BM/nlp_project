# Overview

Rhythm Conductor is a complete, polished Godot 4 micro-game in which the player acts as a battlefield conductor. The player enters timed rhythm patterns to order a squad, chooses commands in response to enemy formations, survives missions and boss disruptions, earns resources, and improves the squad between missions. The game shall present a cohesive war-drum and military visual identity using authored illustrated or pixel-art assets rather than default Godot controls, plain solid fills, or primitive shapes as its primary presentation.

## Game Purpose

The game shall test rhythm accuracy and tactical command selection together. The player must learn distinct command patterns, perform them in time with a visible and audible pulse, and select the command that counters the current battlefield threat. Accurate performance shall make the squad more effective, while inaccurate performance shall visibly weaken or cancel the order. Progression shall reward completed missions with resources that improve squad capabilities or unlock more complex commands.

# Functional Requirements

## 1. Application and Game Flow

- **FR-1.1:** The project shall run in Godot 4 from `/workspace/game/` and shall launch without fatal errors using `godot --headless --path /workspace/game --quit-after 5`.
- **FR-1.2:** Launching the game shall open a title screen rather than entering combat directly.
- **FR-1.3:** The playable loop shall connect, without requiring an application restart: **Title Screen → Mission Selection → Battle → Mission Victory or Defeat → Upgrade Screen → Mission Selection or next mission**.
- **FR-1.4:** A defeated player shall receive a clear defeat result and a working route to retry or return to mission selection.
- **FR-1.5:** A victorious player shall receive a clear victory result, earned resources, and access to the between-mission upgrade screen.
- **FR-1.6:** Screen changes shall use a visible fade, slide, or equivalent multi-frame transition; screens shall not change by an unexplained single-frame hard cut.

## 2. Title Screen and Mission Selection

- **FR-2.1:** The title screen shall display the name **Rhythm Conductor** in bold, military-themed lettering.
- **FR-2.2:** The title screen shall include a war-drum or battlefield-themed illustrated background with marching troop silhouettes and shall not use the default Godot grey background or a plain solid-colour background.
- **FR-2.3:** The title screen shall provide an interactive Campaign/Play button that visibly responds to focus, hover, or activation and transitions to mission selection.
- **FR-2.4:** Mission selection shall show available missions, distinguish locked and unlocked missions, and allow the player to start an unlocked mission.
- **FR-2.5:** Mission selection shall communicate when a mission contains a boss and shall retain the player's purchased upgrades and unlocked commands during the current play session.

## 3. Battlefield Presentation

- **FR-3.1:** Combat shall use a side-view battlefield with the player's squad positioned on the left and enemy formations entering and advancing from the right.
- **FR-3.2:** The battlefield shall use detailed authored terrain and background art with a bold military palette and textured surfaces, not a plain fill.
- **FR-3.3:** Squad members and every enemy type shall be recognizable illustrated or pixel-art characters. Their silhouettes, equipment, and animations shall identify their roles without relying only on colour or text labels.
- **FR-3.4:** A health bar shall float above or remain visually associated with each active unit group. Boss health shall use a separate prominent multi-phase health bar.
- **FR-3.5:** From a single combat frame, the player shall be able to identify the squad, each enemy type, their side of the battlefield, approximate remaining health, and the currently relevant threat.
- **FR-3.6:** Squad actions, enemy advance, attacks, impacts, stumbling, Fever activation, and defeat shall use smooth multi-frame sprite animation or tweened motion. State changes shall not visually snap in one frame.

## 4. Rhythm Input System

- **FR-4.1:** The lower portion of the battle screen shall contain a continuously visible, war-drum-themed rhythm bar during command entry.
- **FR-4.2:** The rhythm bar shall display the current metronome pulse and exact input windows using a moving indicator, pulsing beat markers, or both. An audible metronome cue shall correspond to the displayed beat.
- **FR-4.3:** The player shall enter commands with timed key presses. A command shall require its complete rhythm pattern; no core command may be issued by one untimed selection press.
- **FR-4.4:** Each entered beat shall be graded **Perfect**, **Good**, or **Miss** according to defined timing windows around its target beat. The rhythm bar shall show the grade immediately at the corresponding beat position using consistent labels, icons, and distinct colours.
- **FR-4.5:** Hold beats shall require a press near the target beat and continued input for the displayed duration. Releasing too early shall lower that beat's grade or count it as a Miss.
- **FR-4.6:** After the final beat, the game shall calculate a command accuracy value from the per-beat grades and resolve the command as Fever, normal/weak, or failed.
- **FR-4.7:** The selected command and its full upcoming pattern shall be visible before input begins so that the player can learn and memorize it.
- **FR-4.8:** The game shall accept a new command after the preceding pattern resolves, unless the battle is in a result transition or a boss disruption explicitly modifies the input cycle.

## 5. Commands and Accuracy Scaling

- **FR-5.1:** The base game shall provide at least four commands: **March**, **Attack**, **Defend**, and **Charge**.
- **FR-5.2:** March, Attack, Defend, and Charge shall each use a distinct four-beat pattern. Patterns shall differ in beat placement and/or tap-versus-hold input; Attack shall support the example form tap–tap–hold–tap.
- **FR-5.3:** The four base commands shall have different battlefield effects:
  - **March:** advances the squad or improves its forward movement.
  - **Attack:** performs area damage effective against swarms.
  - **Defend:** raises protection that blocks or reduces ranged volleys.
  - **Charge:** performs an impact attack that breaks shielded defences.
- **FR-5.4:** Each command shall have its own recognizable execution animation and sound cue; commands shall not differ only by labels or colour swaps.
- **FR-5.5:** Command strength shall scale with overall rhythm accuracy. Better input shall yield observably greater damage, protection, or movement, while poor input shall produce a weaker execution or fail.
- **FR-5.6:** A command whose beats all meet the highest defined accuracy condition shall trigger **Fever**. Fever shall be clearly announced through themed audiovisual effects and an enthusiastic squad animation.
- **FR-5.7:** Fever shall enhance the selected command's normal function: Attack deals bonus damage, Defend creates a wider or stronger shield, March moves faster or farther, and Charge deals a stronger shield-breaking impact.
- **FR-5.8:** A low-accuracy or failed command shall cause a visibly different response, such as stumbling or falling out of formation, and shall not receive Fever bonuses.
- **FR-5.9:** Successfully executed squad actions shall occur in synchronization with the rhythm pulse.

## 6. Enemies and Waves

- **FR-6.1:** Each mission shall present one or more waves. Enemies shall visibly enter or advance from the right toward the squad while alive.
- **FR-6.2:** The game shall include at least four visually distinct regular enemy types with different sprites, animations, and behaviours. These shall include:
  - **Shielded enemies**, whose guard substantially reduces ordinary damage and is broken efficiently by Charge.
  - **Ranged enemies/archers**, who fire visible volleys that are blocked or substantially reduced by Defend.
  - **Swarms**, consisting of numerous low-health targets that are efficiently cleared by Attack's area damage.
  - **A fourth tactical type**, with its own recognizable behaviour and a counter-strategy that is not identical to every other type.
- **FR-6.3:** Using a threat's correct counter-command shall provide a clearly observable advantage over an incorrect command. No single command shall be equally effective against all enemy types.
- **FR-6.4:** At least one wave shall combine multiple enemy types simultaneously so the player must prioritize the immediate threat and choose among commands.
- **FR-6.5:** Later waves shall introduce elite or armoured variants with visibly distinct authored details, increased combat capability, and corresponding gameplay impact; they shall not be represented solely by a colour swap or text label.
- **FR-6.6:** Enemy attacks and squad health loss shall be visibly communicated through attack animation, hit feedback, and health-bar reduction.
- **FR-6.7:** A wave is won when all required enemies are defeated. The mission is lost when the squad's health reaches zero or an explicitly displayed mission-failure condition is met.

## 7. Progression and Upgrades

- **FR-7.1:** Completing a mission shall award a clearly displayed resource that can be spent between missions.
- **FR-7.2:** The upgrade screen shall offer at least six purchasable upgrades across unit statistics and command unlocks.
- **FR-7.3:** The available set shall include improvements to **attack strength**, **defence strength**, and **movement speed**, plus enough additional upgrades to reach six total choices.
- **FR-7.4:** The upgrade set shall include unlockable complex commands:
  - **Rally:** a six-beat pattern that restores squad health when executed.
  - **Ambush:** a syncopated pattern that produces critical-hit damage when executed.
- **FR-7.5:** Rally and Ambush shall have patterns, battlefield effects, execution animations, sound cues, and themed icons distinct from the four base commands.
- **FR-7.6:** Each upgrade shall display its name, cost, current status or level, and concrete effect before purchase. Unaffordable purchases shall be disabled and shall not spend resources.
- **FR-7.7:** A successful purchase shall immediately deduct the stated cost, persist for subsequent missions in the session, and produce an observable combat change. Stat upgrades shall visibly change damage, shield effectiveness, or travel speed; command unlocks shall become selectable and usable in battle.
- **FR-7.8:** Upgrade choices and icons shall use authored, military-themed UI art and shall not be presented solely as unstyled default controls.

## 8. Boss Encounter

- **FR-8.1:** The campaign shall contain at least one boss encounter that is reachable through the normal mission flow.
- **FR-8.2:** The boss shall use a large, unique authored sprite and animations that make it visually and behaviourally distinct from regular enemies.
- **FR-8.3:** The boss shall have at least two combat phases shown on a prominent multi-phase health bar. Crossing a displayed phase boundary shall change its behaviour and presentation.
- **FR-8.4:** The boss shall disrupt rhythm input using interfering beats, a tempo change, pattern-breaking attacks, or a combination of these. Disruption cues shall be visible and audible early enough for the player to respond rather than being indistinguishable from input failure.
- **FR-8.5:** Boss disruption shall modify the player's rhythm challenge while preserving a beat the player can follow; the player must maintain or deliberately adapt their tempo to complete commands.
- **FR-8.6:** The later boss phase shall intensify or alter the disruption mechanic and shall include distinctive transition, attack, and hit effects so the encounter feels climactic relative to regular waves.
- **FR-8.7:** Defeating the boss shall produce a clear victory sequence and return the player to the connected progression flow.

## 9. Audio, Feedback, and Visual Cohesion

- **FR-9.1:** The audible metronome, pattern sounds, command cues, impacts, and animations shall remain temporally aligned closely enough that the displayed input window and heard beat indicate the same intended press time.
- **FR-9.2:** Fever, Perfect, Good, Miss, damage, blocked volleys, broken shields, healing, critical hits, resource awards, purchases, victory, and defeat shall each provide immediate and distinguishable feedback.
- **FR-9.3:** All visible elements—squad, enemies, terrain, rhythm bar, icons, panels, typography, and effects—shall follow one coherent illustrated or pixel-art visual language with a bold military/war-drum palette.
- **FR-9.4:** Styled UI frames, textured panels, themed icons, custom/themed typography, and authored character and environment art shall be used throughout. Default Godot widgets and raw geometric primitives shall not be the primary visible representation.
- **FR-9.5:** Effects shall preserve battlefield and rhythm-bar readability; flashes, particles, and boss disruption indicators shall not obscure required timing markers, health information, or enemy identification for their full duration.

# Acceptance Criteria

- **AC-1 (Build; FR-1.1):** Running `godot --headless --path /workspace/game --quit-after 5` exits with code 0 and reports no fatal error.
- **AC-2 (Complete loop; FR-1.2–FR-1.6, FR-2.3–FR-2.5, FR-7.1):** In one application session, a tester can start at the styled title screen, activate Campaign/Play, select a mission, fight using rhythm commands, reach victory or defeat, and after victory enter the upgrade flow and continue to mission selection or the next mission. Screen transitions are animated.
- **AC-3 (Title presentation; FR-2.1–FR-2.3):** The title screen visibly contains the game name, a functional Campaign/Play button, military-themed lettering, and authored war-drum/battlefield imagery with marching silhouettes; it is neither default Godot grey nor a plain fill.
- **AC-4 (Rhythm input; FR-4.1–FR-4.8):** During battle, the bottom rhythm bar and metronome clearly indicate four target beats. Completing a command requires timed presses, including hold handling where specified, and every beat visibly receives Perfect, Good, or Miss feedback at its beat marker.
- **AC-5 (Distinct commands; FR-5.1–FR-5.4):** A tester can inspect and perform March, Attack, Defend, and Charge; all four have different four-beat patterns, gameplay effects, authored execution animations, and sound cues.
- **AC-6 (Accuracy and Fever; FR-5.5–FR-5.9):** Repeating the same command with high and low accuracy produces observably different power and squad animation. An all-highest-accuracy input activates Fever and visibly boosts the relevant damage, shield, or movement effect; poor input is weak or fails and shows a stumble/disarray response.
- **AC-7 (Enemy strategy; FR-6.1–FR-6.5):** At least four enemy types with different authored designs and behaviours advance from the right. Charge efficiently breaks shielded foes, Defend counters archer volleys, Attack efficiently clears swarms, and the fourth type has its own counter-strategy. A mixed wave and a later elite/armoured variant are playable.
- **AC-8 (Battle readability; FR-3.1–FR-3.6, FR-6.6–FR-6.7):** In a captured combat frame, the player's squad is identifiable on the left, enemies and their types are identifiable on the right, group health is readable, and the current command action and immediate tactical threat can be understood. Movement, actions, impacts, Fever, and transitions animate over multiple frames.
- **AC-9 (Upgrades; FR-7.1–FR-7.8):** The between-mission screen contains at least six upgrades, including attack, defence, speed, six-beat Rally healing, and syncopated Ambush critical hits. Costs and effects are shown, purchasing correctly changes resources, purchases persist into later missions, and each purchased effect is observable in combat.
- **AC-10 (Boss; FR-8.1–FR-8.7):** A reachable boss fight presents a unique large authored boss, a clearly segmented health bar with at least two phases, and a rhythm disruption that changes or interferes with the player's beat pattern or tempo. The disruption changes in a later phase, is telegraphed audiovisually, and does not behave like a regular wave.
- **AC-11 (Art direction; FR-3.2–FR-3.3, FR-7.8, FR-9.3–FR-9.5):** Across title, mission, battle, results, and upgrade screens, the visible art uses a consistent military-themed illustrated or pixel-art style. Characters, enemy variants, terrain, rhythm UI, panels, and icons contain authored detail and are not primarily solid shapes, colour-only variants, text-only identifiers, or unstyled default widgets.
- **AC-12 (Feedback and audio; FR-4.2, FR-5.4, FR-9.1–FR-9.2):** Audible beats agree with the visible timing indicators, and a tester can distinguish the feedback for beat grades, Fever, damage, blocked volleys, shield breaks, healing, critical hits, purchases, victory, and defeat.
