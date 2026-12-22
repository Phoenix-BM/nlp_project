# Overview

Open-World Bounty is a complete 2D western-fantasy bounty-hunting micro-game built in Godot 4. The game shall provide one uninterrupted, replayable loop: enter from the title screen, explore a frontier town, choose a contract, track its target through an open world, defeat the target, return to town for payment, and spend the proceeds to prepare for more difficult hunts.

The experience shall emphasize pursuit under uncertainty. Leaving the safety of town commits the player to travel through hostile, visually changing terrain while managing health and combat resources. Targets shall present escalating risk, and the player shall be able to decide whether to engage or retreat. Failed hunts shall not award the selected bounty's payout; the player must return without that reward or recover and try again.

## Game Purpose

The game shall make the player feel like a lone hunter operating in a lawless frontier. Contract information must support an informed risk-versus-reward choice, tracking must make the journey readable without revealing it as a trivial menu action, and combat must demand different tactics against different marks. Successful hunts shall produce an unmistakable reward and visible progression toward stronger equipment or harder contracts.

# Functional Requirements

## Application, Title, and Game Flow

- The deliverable shall be a Godot 4 project located at `/workspace/game/` and shall launch without fatal errors using `godot --headless --path /workspace/game --quit-after 5`.
- Launching the game shall display a gritty western-fantasy title screen with a clearly identifiable start action.
- Activating start shall transition the player into the frontier-town hub.
- The complete flow—Title, Pick Bounty, Track Target, Defeat Target, and Claim Reward—shall be reachable in one application session without restarting.
- Transitions between major screens or states shall use an authored fade, slide, wipe, or equivalent visible transition rather than an instantaneous hard cut.

## Player and Open World

- The player shall control a recognizable hunter sprite and move freely in eight directions through a connected 2D world.
- The traversable world shall contain at least three clearly bounded, freely connected regions: the frontier town and at least two wilderness locations such as a forest hideout, bandit camp, or rocky canyon.
- Each region shall have its own authored ground texture and region-specific illustrated props. Region identity shall not depend only on a flat color change or text label.
- The town shall visually read as a place of safety and contain a tavern, an interactive quest board, and NPCs or counters that support at least one additional hub service.
- Wilderness travel shall convey increasing distance from town through changing terrain and environmental composition. Active targets shall occupy a wilderness location and patrol, wait, or ambush there.

## Quest Board and Contracts

- Interacting with the quest board shall display at least three simultaneously available bounty cards.
- Every card shall show a distinct target portrait, target name or identifying description, difficulty rating or tier, descriptive contract text, and gold reward.
- The available contracts shall use different difficulty tiers, different reward values, and distinct descriptions. Challenge and reward shall escalate across the set.
- Selecting a card shall commit that bounty as the active hunt and place it in a persistent active-bounty HUD slot.
- Selection shall produce visible feedback, such as a card highlight, checkmark, or animated panel movement, so the chosen contract cannot be mistaken for an unselected one.
- Only the selected target shall be treated as the active bounty for tracking, completion, and payment.
- After payment, the completed bounty's card shall be removed from the available board or visibly and persistently marked complete.
- The board shall continue to support the loop after a payout by exposing remaining or newly unlocked contracts, including harder contracts where progression permits.

## Tracking and Navigation

- Accepting a bounty shall activate a compass arrow or minimap marker that indicates the live direction or location of the selected target.
- The navigation indicator shall update in real time as either the player or target changes position and shall remain visible during the hunt.
- Following the indicator shall lead the player from town through the traversable world to the target; it shall not be decorative or point to a fixed unrelated location.
- The selected target shall be visible and visually distinguishable from terrain, ordinary NPCs, ambient threats, and other targets.

## Combat

- Entering engagement range or attacking the selected target shall begin a combat encounter in the world.
- The hunter shall have at least two mechanically and visually distinct attack options: one may be a close-range weapon strike and another a ranged shot.
- Each player attack shall have a visible authored action, such as a multi-frame or tweened weapon swing, projectile travel, and impact effect. The attack shall apply damage only when its corresponding hit conditions are met.
- Player and target health shall be represented by visible health bars that deplete when damage is received. Damage may additionally be shown with floating values or hit effects.
- Active targets shall detect and retaliate against the player with visible attacks. Enemy attacks shall be visually distinguishable from player attacks.
- At least two bounty targets shall use distinct character sprites and observably different combat behavior. For example, one may be fast and evasive while another is slow and armored, or they may use different attack ranges and patterns.
- Target difficulty shall be reflected in observable combat properties such as health, damage, armor, mobility, evasion, attack range, or attack pattern; higher-tier contracts shall not merely change their label and reward.
- Reducing the active target's health to zero shall visibly communicate victory and change the contract to a defeated, awaiting-claim state.
- Reducing the player's health to zero shall visibly communicate defeat. Defeat shall not grant bounty gold or mark the contract complete, and the player shall have a route back to playable state without restarting the application.
- Retreat shall remain possible while the player is alive: the player can move away from the encounter and return toward town, subject to the target's combat behavior.

## Reward and Contract Completion

- Killing a target alone shall not immediately pay the contract. The player shall return to the quest giver, quest board, or tavern in town to claim it.
- Interacting with the designated claim point after defeating the active target shall run a payout sequence.
- The payout sequence shall display a styled “Bounty Complete” banner or popup, animate or otherwise visibly update the purse counter, and add exactly the selected contract's advertised gold reward.
- The same defeated target shall be payable only once. Claiming it shall clear the active hunt and remove or mark its card complete on the quest board.
- After the payout presentation, the player shall be able to select another available contract and repeat the loop without restarting.

## Town Services and Progression

- In addition to the quest board, the town shall provide at least one interactive service: a shop selling gear or healing items, an NPC providing dialogue or tips, or a tavern counter that restores health.
- Using the service shall produce an immediate visible state change, such as reduced gold and an inventory or equipment update, restored health on the health bar, or an opened dialogue panel containing the NPC's text.
- Earned gold shall be spendable on at least one persistent capability upgrade, new piece of gear, consumable resource, or harder-contract unlock.
- Purchases shall be prevented when the purse contains less than the displayed cost, and a visible message shall explain the insufficient-funds result.
- Successful progression shall visibly expand or improve the player's capabilities or choices—for example, increased damage or survivability, an added usable item, or access to a harder contract. Gold shall not exist solely as an accumulating score.
- Costs, deductions, upgrade ownership, and resulting effects shall be visible and consistent; a purchase shall deduct its stated cost exactly once.

## HUD, Feedback, and Presentation

- During play, the HUD shall simultaneously display the player's health bar, current gold purse, active bounty identity or an explicit no-active-bounty state, and the live compass or minimap when a hunt is active.
- HUD elements shall occupy stable, non-overlapping screen regions and remain legible over every world region.
- Victory, defeat, contract selection, damage, purchases, healing, and payout shall each have distinct visible feedback.
- Health-bar changes, card selection, reward presentation, combat actions, and other major state changes shall be animated over multiple frames or tweened; critical elements shall not simply snap between states in a single frame.
- The title, town, wilderness, character art, combat effects, quest board, cards, and HUD shall share a coherent gritty western-fantasy palette and visual language.
- Terrain shall use textured or illustrated surface detail; characters and NPCs shall use recognizable sprites with readable, distinct silhouettes; quest cards shall use illustrated portraits and styled frames.
- Core visuals shall not rely on raw geometric primitives, flat untextured region fills, naked default Godot controls, placeholder colors, or mismatched asset styles. Authored sprite, pixel-art, or illustrated assets shall carry the presentation.

# Acceptance Criteria

1. **Build and entry:** The project passes the specified headless launch command with exit code 0 and no fatal errors. A themed title screen appears, start enters the town, and major transitions are animated.
2. **Quest selection:** In town, the tester can open an authored quest board containing at least three cards. Every card has a distinct illustrated portrait, description, difficulty, and reward. Selecting any card visibly marks it and populates the active-bounty HUD slot.
3. **World traversal:** The tester can move the hunter in all eight directions between at least three connected, visibly distinct regions. Each region uses different textured terrain and unique illustrated props with readable environmental boundaries.
4. **Live tracking:** After selection, the compass or minimap continuously changes to point toward the selected target as the tester moves. Following it reaches a visible, recognizable target in the wilderness.
5. **Functional combat:** The tester can demonstrate two different attacks, including their distinct swing/projectile and impact feedback. Both attacks can reduce the target health bar, the target visibly retaliates and can reduce the player's health bar, and player and enemy attacks are readily distinguishable.
6. **Target variety:** Across at least two contracts, targets have different authored sprites and visibly different behavior or tactics. Contract challenge and payout escalate, and the differences affect play rather than only labels.
7. **Victory and defeat:** Depleting the target's health creates an unmistakable victory and awaiting-claim state. Depleting player health creates an unmistakable defeat, grants no payout, and permits continued play or retry without an application restart.
8. **Closed reward loop:** After a victory, returning to and interacting with the town claim point shows an animated, styled “Bounty Complete” presentation, increases the visible gold counter by the advertised amount, clears the active bounty, and removes or marks the corresponding board card complete. It cannot be claimed twice.
9. **Hub interaction:** The town contains at least one working interaction besides the quest board. Using it visibly changes health, inventory/equipment, dialogue state, or another declared game state.
10. **Progression:** Gold earned from a bounty can be spent. A successful purchase deducts the stated amount once and visibly improves capabilities, adds an option, or unlocks a harder contract; insufficient gold produces feedback and no state change.
11. **Loop continuity:** Without restarting, the tester can proceed from title to contract selection, track and defeat a target, claim the reward, use progression, and select a subsequent available or unlocked bounty.
12. **Shippable presentation:** Screenshots of the title, board, town, wilderness, and combat show one coherent western-fantasy art direction. No required character, portrait, environment, or primary UI element is represented only by a primitive, flat fill, default widget, or placeholder; key interactions and state transitions include authored motion.
