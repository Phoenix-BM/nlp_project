# Overview

This specification defines a complete, shippable 2D open-world time-travel micro-game built with Godot 4 at `/workspace/game/`. The game takes place in one continuous geographical region shown in three eras: Ancient, Industrial, and Future. The implementation must emphasize exploration, cross-era problem solving, persistent cause and effect, paradox management, and visible progression rather than functioning as a mechanics-only prototype.

The same terminology is used throughout this document:

- **Era**: one of Ancient, Industrial, or Future.
- **Time device**: the player-controlled mechanism used to travel between eras.
- **Causal action**: an interaction in an earlier era that changes gameplay in a later era.
- **Causal chain**: a causal action and its observable downstream consequences.
- **Paradox**: an attempted historical change that contradicts a dependency already established by the player's later-era actions or progress.
- **Stable item**: an inventory item that survives an era jump.
- **Unstable item**: an inventory item that decays or transforms as a result of an era jump.

## Game Purpose

The game must make the player feel that they are exploring a single interconnected world whose history can be deliberately rewritten. The player reads recurring landmarks and inhabitants, changes conditions in an earlier era, travels forward at the corresponding location, and experiences consequences that alter traversal, quests, or access. The complete playable loop is: title screen, exploration, NPC or object interaction, time jump, observation of a butterfly effect, completion of a cross-era quest, and a visible progression unlock. The loop must be completable in one uninterrupted application session.

# Functional Requirements

## 1. Application, Title Screen, and Game Flow

- **FR-1.1 [A1, V3]** The application must open on a dedicated title screen rather than directly in gameplay.
- **FR-1.2 [A1]** The title screen must show the game name in a custom or themed font and an interactive button labeled **Begin Journey** or **Play**.
- **FR-1.3 [A1, A4]** Activating the start button must transition into the playable world through a brief animated fade, dissolve, or temporal warp; it must not use an instant cut.
- **FR-1.4 [A1, A2]** The title screen must use authored illustrated or pixel-art imagery depicting overlapping eras, clock imagery, a temporal aurora, or an equivalent temporal composition. It must not consist of Godot's default grey, a solid-color background, default widgets, or programmatic shapes alone.
- **FR-1.5 [V3]** After starting, the player must be able to experience the entire core loop and visit all required content without restarting the application.
- **FR-1.6 [BUILD]** The project must be a valid Godot 4 project at `/workspace/game/` and must launch, run for at least five seconds, and exit without fatal errors when invoked with `godot --headless --path /workspace/game --quit-after 5`.

## 2. Shared World and Player Exploration

- **FR-2.1 [D1]** The game must contain exactly the three required eras—Ancient, Industrial, and Future—as versions of the same geographical region.
- **FR-2.2 [D1]** Each era must be a freely walkable 2D play space. Normal movement must permit exploration of all currently unlocked, traversable portions of that era and must prevent passage through solid terrain, closed routes, and other blocking objects.
- **FR-2.3 [D1]** Multiple major landmarks, such as a hill, river, bridge/dam site, settlement, or monumental structure, must retain recognisable position and silhouette across all three eras while showing historically appropriate changes.
- **FR-2.4 [D1, A2, A3]** Ancient must use authored verdant wilderness art with warm saturated greens and golds; Industrial must use authored factories or cityscape art with muted greys and oranges; Future must use authored high-technology ruins with cold blues and purples. Differences must include terrain and architecture assets, not only palette swaps or era labels.
- **FR-2.5 [A2, A3]** Terrain, props, characters, the time device, and UI must share one coherent illustrated or pixel-art visual language. No era may be a uniform fill, and the player, NPCs, device, or key interactables may be represented by plain primitives or placeholder rectangles.
- **FR-2.6 [A3]** Environment art must contain readable surface detail at a 1280x720 viewport. The player and NPCs must have recognisable sprites, the time device must have a distinct sprite, and primary UI panels and buttons must use themed assets and styling.

## 3. Time Travel

- **FR-3.1 [M1]** The player must be able to activate the time device during play and select or cycle to either of the other two eras. Travel must be repeatable and bidirectional; no era may be reachable only through one-way travel.
- **FR-3.2 [M1]** An era jump must place the player at the destination-era position corresponding to their source map coordinates, adjusted only to the nearest valid walkable point if the exact coordinate is obstructed. It must never use an unrelated fixed spawn point.
- **FR-3.3 [M1, A4]** Every era jump must show a clearly visible, smooth multi-frame transition such as a warp tunnel, rotating clock hands, temporal dissolve, or equivalent effect before revealing the destination. Era changes must not be instant hard cuts.
- **FR-3.4 [M1, A2, A3]** The time device and transition must appear in a visually authored context using sprites or illustrated assets rather than only untextured geometry, solid fills, or default widgets.
- **FR-3.5 [V1]** When travel completes, the environment treatment and HUD must immediately and unambiguously identify the destination era.

## 4. Persistent Causality and Butterfly Effects

- **FR-4.1 [M2]** The game must implement at least three distinct persistent causal chains initiated in an earlier era and manifested in one or more later eras.
- **FR-4.2 [M2]** Each causal chain must change traversal, quest availability, or access to a destination; a cosmetic-only change does not qualify.
- **FR-4.3 [M2, V2]** Each affected landmark or route must have clearly different authored visual states before and after its cause is established, so that the consequence is apparent when the player arrives in a later era.
- **FR-4.4 [M2]** Causal state must persist through subsequent era jumps for the duration of the play session and must be applied consistently in every era later than the initiating action.
- **FR-4.5 [M2, A4]** When the player witnesses a changed landmark, its change must be introduced with a smooth multi-frame animation or tween, such as growth, collapse, flooding, construction, or materialization; it must not snap between states in one frame.
- **FR-4.6 [M2, D4]** The three chains must use distinct actions and consequences. Collectively they must demonstrate landscape change, route or infrastructure change, and an NPC/community legacy. Suitable concrete implementations include planting in Ancient to create later growth, altering Industrial infrastructure to change a Future route, and helping an earlier NPC so descendants provide later access or an item.

## 5. Paradoxes

- **FR-5.1 [M3]** The game must track at least one key object or historical condition upon which a later-era player action, unlocked route, quest result, or acquired capability depends.
- **FR-5.2 [M3]** If the player attempts to destroy or invalidate that dependency in an earlier era, the game must detect the contradiction at the attempted interaction rather than silently accepting it.
- **FR-5.3 [M3]** A detected paradox must block the causal action or impose a temporary instability penalty until the player performs a clearly defined resolution action. The dependent progression state must not be silently erased.
- **FR-5.4 [M3, V2]** Paradox onset, persistence, and resolution must each produce visible feedback. The warning must combine a themed warning message with unmistakable effects such as flashing temporal geometry, a strong color shift, screen shake, an alarm effect, or temporary reversed controls.
- **FR-5.5 [V2]** Paradox feedback must use visual language distinct from ordinary interactions, quests, time travel, and butterfly effects, and must explain what dependency is threatened and whether the attempted action was blocked or how instability can be resolved.
- **FR-5.6 [M3, A4]** The paradox effect must animate smoothly over multiple frames and visibly clear when resolved; neither onset nor resolution may be a single-frame state change.

## 6. NPCs and Cross-Era Quests

- **FR-6.1 [D2]** Every era must contain at least one unique, visually distinct NPC with era-appropriate authored sprite art and dialogue or interaction content.
- **FR-6.2 [D2]** The game must provide at least two completable cross-era quests. Each must begin through interaction with an NPC in one era and require the player to retrieve, alter, or deliver something in a different era.
- **FR-6.3 [D2]** Quest state must persist across time travel. Returning to a quest giver or reaching a designated consequence must recognize completed objectives without requiring an application restart.
- **FR-6.4 [D2, D5]** Completing each cross-era quest must produce an observable reward that expands play, such as opening a blocked path, unlocking a previously inaccessible destination, or upgrading the time device. A text-only completion notice is insufficient.
- **FR-6.5 [V1]** At all times during play, the HUD must display the current active quest objective or explicitly indicate that no objective is active.
- **FR-6.6 [A4]** NPCs must use a smooth looping idle or movement animation; they must not remain completely static sprites during gameplay.

## 7. Era-Specific Interactions

- **FR-7.1 [D4]** Each era must contain at least two interactable objects or environmental features unique to that era, for a total of at least six unique era-specific interactables.
- **FR-7.2 [D4]** Every required interactable must participate in a causal chain or cross-era quest and must produce an immediately observable state change, feedback animation, inventory change, quest update, or route change when used.
- **FR-7.3 [D4]** Ancient interactions must be appropriate to the wilderness period, Industrial interactions to the mechanical/city period, and Future interactions to the ruined high-technology period. Examples include planting or tending in Ancient, operating machinery in Industrial, and hacking or repairing technology in Future.
- **FR-7.4 [D4]** An interaction prompt must appear when the player is within usable range, identify the target or action, disappear when out of range, and prevent activation through walls or from outside that range.

## 8. Temporal Inventory and Item Rules

- **FR-8.1 [D3]** The game must provide an inventory that records items acquired through exploration, causal actions, and quests.
- **FR-8.2 [D3]** Every inventory item must display an era-compatibility status. The game must include both stable items, such as metal tools or stone artefacts, and unstable items, such as food or paper.
- **FR-8.3 [D3, V1]** Before a jump, the inventory UI must clearly distinguish items that will survive from items that will decay or transform on that jump, using styled icons or badges plus readable text or a legend; color alone must not be the sole distinction.
- **FR-8.4 [D3]** Stable items must remain available after an era jump. Applicable unstable items must be removed or replaced by their defined decayed/transformed version when the jump completes.
- **FR-8.5 [D3, A4]** Item decay or transformation must be shown through a smooth multi-frame inventory animation and a readable notification naming the affected item and result; it must not happen invisibly or as a one-frame replacement.
- **FR-8.6 [D3]** Quest-critical inventory handling must be deterministic: the quest objective and pre-jump compatibility indicator must disclose if a jump would decay an item needed for the current objective, and the game must retain a reachable way to reacquire or replace that item.

## 9. Progression and Unlocks

- **FR-9.1 [D5]** Completing butterfly-effect chains or cross-era quests must advance a progression layer that visibly expands the player's capabilities or accessible world.
- **FR-9.2 [D5]** The game must include at least one time-device upgrade or destination unlock and at least one newly opened path or area within an era.
- **FR-9.3 [D5]** Before an unlock, its destination or route must be visibly identifiable but inaccessible. After completion, both the world state and UI must visibly communicate that it is accessible.
- **FR-9.4 [D5, V3]** Required progression must not create an unwinnable dependency cycle. All actions, items, eras, and routes needed for the two cross-era quests and three causal chains must remain reachable in a valid order.

## 10. HUD, Feedback, and Presentation

- **FR-10.1 [V1]** During gameplay, the HUD must continuously show the current era, active quest objective, and inventory status in fixed, non-overlapping screen regions at 1280x720.
- **FR-10.2 [V1, A2, A3]** HUD and inventory panels must use themed frames, icons, typography, and buttons consistent with the game's art style; raw default Godot controls, unstyled labels, and plain geometric panels are not acceptable as the primary presentation.
- **FR-10.3 [V1]** Era-specific color grading, a themed border, or both must reinforce the current era while preserving text and gameplay readability.
- **FR-10.4 [V2]** Interaction results, quest updates, causal consequences, progression unlocks, item changes, and blocked paradox actions must each provide immediate visual feedback appropriate to their type.
- **FR-10.5 [A4]** Title-to-game transitions, era jumps, butterfly-effect reveals, paradox effects, NPC idle/movement, inventory decay, and major environmental changes must all use smooth multi-frame animation or tweening. None of these required moments may change instantaneously.

# Acceptance Criteria

## AC-1: Build and Start Flow [BUILD, A1]

- Running `godot --headless --path /workspace/game --quit-after 5` exits with code 0 and reports no fatal error.
- A normal launch displays a styled title screen with authored temporal imagery, the game name, and a functional **Begin Journey** or **Play** button.
- Activating the button plays an animated transition and enters the playable world.

## AC-2: Three-Era World [D1, A2, A3]

- A tester can freely walk in Ancient, Industrial, and Future.
- The same major landmarks occupy corresponding locations and remain recognisable in all three eras.
- Each era uses different authored terrain and architecture: warm green/gold wilderness, grey/orange industry, and blue/purple high-tech ruins respectively.
- The world, sprites, device, and UI are finished art assets in a coherent style rather than placeholder primitives or default UI.

## AC-3: Time-Travel Mechanic [M1, A4]

- From every era, a tester can travel to both an earlier and a later available era and can repeat travel in both directions.
- Each jump plays a visible multi-frame temporal effect.
- The tester arrives at the corresponding map coordinate, or the nearest valid walkable coordinate when obstructed, rather than at a fixed spawn.
- The destination environment and HUD clearly identify the new era.

## AC-4: Butterfly Effects [M2, V2]

- A tester can perform at least three distinct earlier-era causal actions.
- Traveling forward after each action reveals an obviously altered authored landmark or world object.
- Every chain changes a route, destination, or quest availability; none of the three is cosmetic-only.
- The consequence is persistent across additional jumps and is revealed with animation rather than a one-frame swap.

## AC-5: Paradox Handling [M3, V2]

- After establishing a later-era dependency, attempting to invalidate its key earlier-era object triggers paradox detection.
- The attempted action is blocked or instability remains active until a communicated resolution is performed.
- The game identifies the threatened dependency and presents animated warning effects visually distinct from normal play.
- Resolving the paradox visibly clears the warning and restores normal state.

## AC-6: NPCs and Cross-Era Quests [D2]

- Each of the three eras contains at least one era-unique animated NPC.
- A tester can accept and complete at least two quests that require an action, retrieval, or delivery in a different era from the quest's origin.
- Quest objectives update across jumps, and each completion visibly opens a path/destination or upgrades the device.

## AC-7: Interactable Content [D4]

- Inspection finds at least two unique, usable interactables in each era and at least six total.
- Each displays an in-range prompt and causes visible feedback or state change when used.
- Each contributes to a cross-era quest or causal chain.

## AC-8: Temporal Inventory [D3]

- The inventory contains both stable and unstable item types and displays their compatibility before travel.
- After a jump, stable items remain while applicable unstable items visibly decay or transform as predicted.
- The change uses an animation and names the affected item; it does not occur invisibly.

## AC-9: Progression [D5]

- Completing required quests or causal chains visibly unlocks at least one device capability/destination and at least one previously blocked world path or area.
- Locked content is identifiable before completion and usable afterward.
- The required content can be completed in a valid order without becoming permanently inaccessible.

## AC-10: HUD and End-to-End Loop [V1, V3, A4]

- At 1280x720, the current era, active objective, and inventory status remain readable in stable, non-overlapping HUD regions.
- A tester can complete, without restarting: Title -> Explore Era -> Interact with Object/NPC -> Time Jump -> Observe Butterfly Effect -> Complete Cross-Era Quest -> Unlock Progression.
- All required transitions and state reveals are animated, and no link in the loop crashes, stalls, or produces only a text response with no corresponding gameplay result.
