# Overview

“Vessel of Hallownest” shall be a complete, playable 2D atmospheric metroidvania platform-action micro-game built with Godot 4 and runnable as a project at `/workspace/game/`. The game shall present a polished vertical slice in which a silent bug knight descends through a ruined underground kingdom, fights infected creatures with a nail, earns soul and geo through combat, unlocks traversal abilities, clears sequential stages, and ultimately defeats a boss.

The playable experience shall include a title screen, persistent save/continue flow, a kingdom stage map, at least two multi-room non-boss stages, and a final dedicated boss stage. The game shall be designed and presented for a 1280×720 viewport. All required gameplay and navigation shall be accessible through visible, readable controls and shall not depend on debug commands.

## Game Purpose

The player’s goal is to survive the descent, master increasingly demanding movement and combat challenges, clear stages in order, and defeat the final boss. The central survival loop shall make aggression and recovery interdependent: landing attacks or killing enemies earns soul, while healing requires the player to stop, remain vulnerable, and spend that soul. Progress shall come primarily through acquiring and using traversal abilities rather than through numerical stat increases.

The intended mood is somber, desolate, and tragic. Cold underground ruins, high-contrast silhouettes, drifting particles, restrained glow and fog, and quiet environmental details shall communicate the remains of a fallen kingdom.

# Functional Requirements

## 1. Application, Screens, and Navigation

- **FR-1.1 — Launch:** The Godot 4 project shall launch without fatal errors and enter a usable title screen.
- **FR-1.2 — Title screen:** The title screen shall display the game name, a lone knight silhouette, and clearly distinguished actions to start a new journey and continue an existing saved journey.
- **FR-1.3 — New journey:** Starting a new journey shall initialize default health, zero or defined starting geo, the first stage unlocked, later stages locked, and no completed stages, then open the Kingdom Map.
- **FR-1.4 — Continue availability:** Continue shall load saved progress. If no valid save exists, the interface shall disable Continue or communicate that no journey is available rather than failing or loading invalid state.
- **FR-1.5 — Kingdom Map:** The map shall show a downward network of at least three named stage nodes in a linear sequence. Each node shall visibly indicate locked, unlocked, or completed state.
- **FR-1.6 — Stage preview:** Selecting an unlocked stage shall show preview information before entry, including at minimum its name and whether it is incomplete or completed; the final stage shall be identifiable as the culminating encounter without exposing inaccessible gameplay.
- **FR-1.7 — Lock enforcement:** Only the first stage shall be available initially. Clearing stage N shall unlock stage N+1. A locked stage shall reject entry, not merely display a decorative lock.
- **FR-1.8 — Pause and retry:** During gameplay, the player shall be able to pause and resume. The pause flow shall also offer a clear retry or return-to-map route with readable consequences.
- **FR-1.9 — Result flows:** Stage clear, player defeat, and final victory shall each present a themed result state with a clear next action. Stage clear shall return to the map after saving; defeat shall return to the map after applying the geo penalty; final victory shall visibly crown the run and permit a deliberate return to the title or map.

## 2. Player Movement and Collision

- **FR-2.1 — Horizontal movement:** The knight shall move left and right with controlled acceleration and deceleration, face the current movement direction, and stop predictably when input is released.
- **FR-2.2 — Jump:** Jumping shall follow a smooth gravity-driven arc. Releasing jump early shall shorten the jump, or an equivalent variable-height control shall be provided.
- **FR-2.3 — Collision:** The knight shall land reliably on authored platforms and collide consistently with floors and walls without jittering, tunneling through them, or using placeholder pass-through collision.
- **FR-2.4 — Wall cling:** When the wall-cling ability is available, holding toward an eligible wall while airborne shall slow or halt the knight’s descent for a limited, clearly observable duration.
- **FR-2.5 — Wall jump:** While clinging to a wall, jump input shall propel the knight away from that wall. Its direction and timing shall be distinct from a normal ground jump.
- **FR-2.6 — Dash:** When the dash ability is available, a distinct dash input shall propel the knight rapidly in the intended horizontal direction. A cooldown, one-use-per-airtime rule, or another visible limit shall prevent continuous unrestricted dashing.
- **FR-2.7 — Ability acquisition and gating:** Wall traversal and dash shall be unavailable until earned in earlier progression. Later rooms shall include mandatory wall-cling/wall-jump climbs and dash-width gaps or hazards that cannot be passed with a normal jump alone.
- **FR-2.8 — Hazard response:** Touching thorns or falling into a lethal pit shall inflict clearly defined damage or defeat, then place the surviving knight at the current checkpoint where applicable. Hazards shall not be mistaken for safe terrain.

## 3. Stage and Room Structure

- **FR-3.1 — Stage count:** The game shall contain at least three named stages, with the final stage serving as the boss stage.
- **FR-3.2 — Connected rooms:** Every non-boss stage shall contain multiple connected side-scrolling rooms rather than one flat screen. Room transitions shall preserve the player’s relevant health, soul, geo, abilities, and stage state.
- **FR-3.3 — Layout variety:** Rooms within a stage shall differ in platform arrangement and shall collectively include horizontal and vertical traversal, pits or thorn hazards, enemy encounters, and ability-gated traversal.
- **FR-3.4 — Combat locks:** At least one room shall seal its exit with a soul-barrier while required husks remain alive. The barrier shall visibly lift and cease blocking the exit only after every required enemy in that chamber is dead.
- **FR-3.5 — Checkpoint/start:** Entering a stage shall place the knight at that stage’s active checkpoint. Reaching a checkpoint shall provide visible save feedback and update the safe return position used within the stage.
- **FR-3.6 — Endpoint:** Reaching a non-boss stage endpoint shall clear that stage, persist its completion, unlock the next stage, and return the player to the Kingdom Map.
- **FR-3.7 — Metroidvania context:** At least three visible non-combat progression systems shall be implemented from the following required experience: geo economy, checkpoints, traversal-ability gates, stage previews, collectibles, and environmental storytelling. Geo, checkpoints, ability gates, and stage previews already specified above shall be functional rather than decorative.
- **FR-3.8 — Environmental storytelling:** Rooms shall contain authored ruin details that imply a fallen kingdom without requiring dialogue, such as damaged architecture, abandoned structures, monuments, remains, or similarly legible scene elements.

## 4. Combat, Enemies, and Rewards

- **FR-4.1 — Nail slash:** A combat input shall initiate a frontal nail slash oriented to the knight’s facing direction. The slash shall have an active hitbox followed by a recovery interval during which another slash cannot immediately start.
- **FR-4.2 — Enemy damage:** A valid slash collision shall reduce enemy health and produce visible hit feedback, such as stagger, knockback, flash, impact particles, or a combination. Enemy death shall be visually communicated and shall remove the dead enemy from damaging and blocking collision.
- **FR-4.3 — Player damage:** Enemy bodies or attacks shall damage the knight according to their behavior. Each successful hit shall remove at least one mask and trigger a visible hit reaction.
- **FR-4.4 — Invincibility frames:** After taking damage, the knight shall enter a brief invulnerable state indicated by flashing or equivalent visual feedback. Further enemy contact during this interval shall not remove additional masks.
- **FR-4.5 — Geo and soul awards:** Successful combat shall fill soul, and enemy kills shall award geo and soul. Geo shall visibly spray or drop from the defeated enemy and then be collected or credited with observable pickup feedback.
- **FR-4.6 — Enemy variety:** At least three regular enemy types shall have distinct finished silhouettes and materially different behavior or attributes. Across the set, differences shall include movement or positioning, attack style, health, speed, range, or role in locking a room; enemies shall not be simple recolors with identical logic.
- **FR-4.7 — Enemy activity:** Regular enemies shall patrol, pursue, guard, attack at range, fly, or otherwise actively threaten the player. No required enemy may be an inert target.

## 5. Health, Soul, Healing, Geo, and Death

- **FR-5.1 — Health:** Player health shall be represented as a finite number of mask icons visible during play. Damage shall remove masks, and health shall never fall below zero or exceed its defined maximum.
- **FR-5.2 — Soul:** A visible soul meter shall represent a bounded resource. Combat shall add soul up to its maximum; healing shall consume a fixed, nonzero amount.
- **FR-5.3 — Focus healing:** Holding a dedicated focus input while the knight has sufficient soul and is missing health shall begin a timed channel. Completing the channel shall consume soul and restore exactly one mask. Healing shall not occur instantly or for free.
- **FR-5.4 — Vulnerability while focusing:** The knight shall remain stationary or significantly movement-limited during focus and shall remain vulnerable to enemy and hazard damage. Releasing focus early, moving beyond the allowed limit, or taking damage shall interrupt the channel without granting the mask.
- **FR-5.5 — Healing feedback:** Focus progress shall be observable through a pose, glow, particles, meter treatment, or equivalent effect; completion and interruption shall be distinguishable.
- **FR-5.6 — Geo display and persistence:** The current carried geo total shall remain visible during gameplay and shall be retained across successful room transitions and stage clears in saved data.
- **FR-5.7 — Death:** Reaching zero masks shall trigger a visible death sequence, drop or forfeit all carried geo at the point of failure, and return the player to the Kingdom Map. The resulting carried geo total shall be zero; completed stages and unlocked stages shall remain saved.

## 6. Boss Encounter and Final Resolution

- **FR-6.1 — Dedicated chamber:** The final unlocked stage shall place the player in a dedicated boss chamber whose exits prevent bypassing the active encounter.
- **FR-6.2 — Boss readability:** The boss shall be substantially larger than regular enemies, use a unique finished silhouette, and display a large, continuously readable boss health indicator during the fight.
- **FR-6.3 — Attack variety:** The boss shall use at least three distinct attack patterns. The patterns shall differ in trajectory, affected space, timing, or required response and shall test movement, jumping or wall traversal, dashing, and combat mastery across the encounter.
- **FR-6.4 — Telegraphs:** Every boss pattern shall provide a readable visual wind-up before its damaging phase. Telegraphs shall be distinguishable from active hit states and provide enough time for a player who recognizes the pattern to respond.
- **FR-6.5 — Boss damage and defeat:** Nail hits during valid openings shall reduce boss health and provide hit feedback. At zero boss health, the boss shall stop attacking, play a defeat sequence, and grant a visible victory reward or ceremonial completion effect.
- **FR-6.6 — Player defeat in boss room:** If the knight reaches zero health during the boss encounter, the standard death and geo-loss rules shall apply and the final stage shall remain incomplete.
- **FR-6.7 — Final victory:** Boss defeat shall mark the final stage complete in save data and present an unmistakable run-victory state rather than returning silently to normal gameplay.

## 7. HUD, Feedback, and Readability

- **FR-7.1 — Persistent HUD:** During ordinary gameplay the HUD shall simultaneously show mask health, soul, and carried geo without opening a panel. During the boss encounter it shall also show boss health.
- **FR-7.2 — Combat state visibility:** Enemy damage, enemy death, player damage, invincibility, slash activation, soul gain, and geo gain shall each produce observable visual feedback beyond a debug label or counter change.
- **FR-7.3 — Progress feedback:** Focus healing, death, checkpoint activation/save, barrier opening, stage completion, and boss telegraphs shall each produce an observable animation, effect, or themed state change.
- **FR-7.4 — Terrain readability:** Safe ground, solid walls, thorn hazards, lethal pits, wall-cling surfaces, dash gaps, checkpoints, barriers, and stage endpoints shall be visually distinguishable at 1280×720. Collision edges shall match the visible platform edges closely enough that jumps can be planned without guessing.
- **FR-7.5 — Interface layout:** Title, Kingdom Map, HUD, pause menu, stage preview, and result panels shall use readable hierarchy, spacing, and contrast and shall not clip, overlap one another, or obscure necessary play space at 1280×720.

## 8. Art, Animation, and Atmosphere

- **FR-8.1 — Unified direction:** The title, map, stages, knight, enemies, boss, HUD, and effects shall share a melancholic underground visual language based on cold blue and/or deep purple tones, high-contrast silhouettes, and ruined-kingdom motifs. Bright off-theme placeholder colors shall not dominate any screen.
- **FR-8.2 — Authored assets:** Visible gameplay shall use illustrated or pixel-art assets for characters, terrain, hazards, props, UI chrome, and major effects. Programmatic primitive shapes, untextured rectangles, generic icons, and default Godot widgets shall not serve as final presentation for required objects.
- **FR-8.3 — Environment depth:** Stage environments shall use textured or illustrated cavern/ruin tiles, readable platform edges, and at least two perceived depth layers, such as foreground terrain plus parallax background architecture or cavern silhouettes.
- **FR-8.4 — Stage identity:** Each named stage shall have a visibly distinct environment identity through different authored tiles, structures, props, or background illustrations while remaining part of the same underground kingdom. A label or palette swap alone shall not constitute a distinct identity.
- **FR-8.5 — Character identity:** The knight, each regular enemy type, and the boss shall have recognizable, distinct silhouettes, scale, palette details, and action poses; regular enemy variants shall not be recolors of one sprite.
- **FR-8.6 — Player animation:** The knight shall visibly animate or transition through idle, run, jump, fall, wall-cling, slash, hit, focus, and death states. Movement shall not appear as an entirely static sprite sliding across the screen.
- **FR-8.7 — Enemy animation:** Regular enemies shall visibly animate patrol or movement, attacks, hit reactions, and death. The boss shall visibly animate its telegraphs, each of its three or more attacks, hit reaction, and defeat.
- **FR-8.8 — Atmospheric polish:** Gameplay scenes shall include visible drifting particles and atmospheric depth effects such as restrained glow, fog, dust, or light shafts. Room transitions shall be visually treated rather than instantaneous unexplained cuts.
- **FR-8.9 — Themed UI:** The title logo, map nodes and locks, mask icons, soul meter, geo counter, boss health bar, menus, and result panels shall use themed frames, icons, typography, or illustrated elements rather than naked default controls.

## 9. Persistence and State Integrity

- **FR-9.1 — Saved state:** Save data shall include, at minimum, completed stages, unlocked stages, acquired traversal abilities, active stage checkpoints when applicable, and persistent geo.
- **FR-9.2 — Save moments:** Save data shall be updated after checkpoint activation, stage completion/unlock, final victory, and any death-related geo penalty before control returns to the map.
- **FR-9.3 — Continue restoration:** Continuing a saved journey shall restore the same stage lock/completion state, acquired abilities, relevant checkpoints, and geo shown when the game was last saved.
- **FR-9.4 — Valid progression:** Loading, retrying, dying, or returning to the map shall not unlock a stage without completion of its prerequisite and shall not remove already completed stages or earned abilities.

# Acceptance Criteria

- **AC-BUILD (BUILD):** Running `godot --headless --path /workspace/game --quit-after 5` exits with code 0 and produces no fatal errors.
- **AC-M1:** In an authored platforming room, the knight accelerates and decelerates under left/right input, flips facing direction, performs a controllable gravity-based jump with shortened height on early release or equivalent control, and repeatedly lands against visible floors and walls without passing through or jittering.
- **AC-M2:** A playthrough demonstrates distinct wall-cling, wall-jump, and dash inputs and limits. At least one later route cannot be completed without wall traversal and at least one gap or hazard cannot be crossed without dash; neither route can be bypassed with an ordinary jump.
- **AC-M3:** A frontal nail slash damages only within its active hit area and respects recovery. An enemy visibly reacts, can retaliate and damage the player, cannot repeatedly damage during player invincibility frames, awards geo and soul on death, and no longer collides after dying.
- **AC-M4:** Enemy or hazard damage removes a visible mask; combat raises the soul meter; holding focus while hurt spends nonzero soul only after a vulnerable channel and heals one mask; interruption prevents the heal; reaching zero masks visibly defeats the player, zeroes carried geo, and returns to the map.
- **AC-M5:** A new journey enters the first unlocked stage at its checkpoint. Reaching its endpoint marks it complete, unlocks the next named node, saves, and returns to the map. After relaunch, Continue restores the same completion, unlock, abilities, checkpoint data, and geo.
- **AC-D1:** The Kingdom Map displays at least three named stages in a downward linear network. Only the first is initially enterable; attempting to enter either later locked stage fails until its immediate predecessor is cleared.
- **AC-D2:** Each non-boss stage contains multiple connected rooms with visibly different authored layouts. Across those rooms, the evaluator encounters platforming verticality, pits or thorns, enemies, a room barrier tied to enemy defeat, and required wall traversal.
- **AC-D3:** The evaluator encounters at least three regular enemy types that are visually distinct through separate authored designs and differ in at least one functional dimension such as movement, attack, health, speed, range, or lock role.
- **AC-D4:** The final stage opens a dedicated boss chamber with a large boss health indicator. During one encounter the boss visibly telegraphs and executes at least three functionally distinct attacks; reducing its health to zero ends its attacks and produces a visible reward and victory state.
- **AC-D5:** At least three visible metroidvania systems beyond direct combat operate during a normal playthrough. The implementation shall include functional geo, checkpoints, traversal-ability gates, and stage preview information; environmental storytelling and collectibles may add further depth.
- **AC-V1:** At 1280×720, a player can identify safe platforms, walls, thorns, pits, wall-cling routes, dash gaps, checkpoints, barriers, and endpoints from their visual treatment without relying on explanatory debug labels, and visible edges correspond to collision boundaries.
- **AC-V2:** At all times during play, health masks, soul, and geo are readable and do not overlap gameplay-critical content. Enemy hit state is visible; focus state is visible; and boss health is continuously readable during the boss fight.
- **AC-V3:** Direct observation confirms distinct feedback for slash, enemy hit, player hit, invincibility flash, geo pickup, soul gain, focus heal, death, checkpoint save, barrier lift, and each boss telegraph; none relies solely on debug text.
- **AC-V4:** A complete navigation pass through title start/continue, Kingdom Map and lock states, stage preview, pause/resume/retry, stage clear, defeat, and victory shows readable hierarchy and contrast with no clipping, overlap, dead-end navigation, or raw development labels at 1280×720.
- **AC-A1:** Title, map, gameplay rooms, knight, enemies, boss, HUD, and effects consistently present cold blue/deep-purple underground ruins with high-contrast silhouettes and no screen dominated by default UI or off-theme placeholder graphics.
- **AC-A2:** Every stage uses textured or illustrated cavern/ruin terrain, layered background depth, and readable platform edges. The three stages are distinguishable by genuinely different authored environment art, not only text or color swaps.
- **AC-A3:** The knight, each of at least three regular enemy types, and the boss use finished sprite art with recognizable and distinct silhouettes, scales, palette details, and poses; none is represented by a box, circle, generic icon, or recolored clone.
- **AC-A4:** Observation during play shows motion or state animation for player idle, run, jump, fall, wall-cling, slash, hit, focus, and death; regular enemy movement, attack, hit, and death; and boss telegraph, attack, hit, and defeat. Major interactions do not resolve as static single-frame snaps.
- **AC-A5:** All principal screens use themed UI chrome, including the title logo, map nodes and locks, masks, soul, geo, boss health, menus, and result panels. Rooms include particles plus glow, fog, dust, light, or equivalent atmospheric depth, and room transitions receive visible treatment.
