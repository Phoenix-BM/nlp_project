# Overview

Idle Dungeon Guild is a complete, polished Godot 4 micro-game in which the player acts as guild master. The player recruits class-based heroes, forms parties, dispatches them on timed automated dungeon quests, reviews the resulting loot and experience, equips and develops the roster, unlocks harder content through guild reputation, and eventually begins a stronger generation through prestige.

The game must present a connected vertical slice rather than a disconnected feature demo. In one application session, the player must be able to move from the title screen through recruitment, questing, equipment, levelling, reputation progression, and prestige into a new generation.

## Game Purpose

The game must deliver the fantasy of managing an adventurer's guild while heroes perform combat automatically. Player agency comes from selecting recruits, composing parties, allocating equipment, choosing dungeon difficulty, purchasing guild upgrades, and deciding when to prestige. The visible rewards of those decisions are stronger heroes, faster or more successful expeditions, rarer loot, new dungeon tiers, and permanent generation bonuses.

# Functional Requirements

## 1. Application Flow and Title Screen

- The application must launch to a title screen, not directly into gameplay. [A1, V2]
- The title screen must show the name **Idle Dungeon Guild** in a fantasy serif typeface, an illustrated or textured guild-hall setting incorporating a quest board and hero silhouettes, and an interactive Play button styled as a wax-sealed letter. [A1]
- Activating Play must use a brief multi-frame fade transition into the Guild Hall and must not require an application restart. [A1, A4, V2]
- All major game views and overlays must remain reachable during the same session, including recruitment, quest selection and party assignment, quest results, equipment management, guild upgrades, and prestige. [V2]

## 2. Guild Hall and Persistent HUD

- The Guild Hall must be the primary management view and visibly contain or provide access to the hero roster, quest board, equipment rack, guild upgrades, and prestige controls. [V2]
- The hall must use illustrated or textured surfaces and a coherent fantasy-tavern presentation with warm wood, parchment, leather, and gold-accent tones. It must not be a uniform fill or use unthemed placeholder geometry. [A2, A3]
- The current guild reputation and the progress required to reach its maximum must be visible at all times during Guild Hall gameplay, including while management panels are open. [D4]
- Recruited heroes who are not assigned to an active quest must appear in the hall and perform a looping idle or milling animation. Heroes on quests must be visibly identified as unavailable. [Core Vision, A4]
- UI panels, buttons, progress bars, quest cards, tooltips, and meters must use a consistent fantasy visual treatment rather than raw Godot default styling. [A2, A3]

## 3. Hero Recruitment and Roster

- The player must be able to open a recruitment pool, inspect available candidates, and recruit candidates into the hero roster. [M2, V2]
- Every candidate and recruited hero must display a name, class, level, level/experience progress, and gameplay-relevant stats. [M2, D3]
- The available classes must include warrior, mage, rogue, and healer. Each class must have a recognisably distinct sprite or silhouette and a distinct stat profile. [M2]
- Recruitment quality must improve at higher reputation: newly offered candidates must have an observable advantage such as a higher starting level or stronger starting stats, and the interface must communicate that benefit. [D4]
- A hero cannot simultaneously occupy more than one active party and cannot be assigned while already questing. Retired heroes must no longer appear in the active roster. [M1, M3]

## 4. Dungeons, Quest Board, and Party Assignment

- The quest board must show at least four distinct dungeons spanning different difficulty tiers. Each dungeon entry must show its name, difficulty rating, estimated duration, reward preview, and any level or reputation requirement. [D1]
- Dungeon difficulty must have gameplay consequences. Harder dungeons must require stronger or higher-level parties and must offer better rewards, including an increased chance of rarer gear; rewards must not be identical across difficulty tiers. [D1, D2]
- Reputation and hero-level progression must unlock access to harder dungeons. A locked dungeon must remain visible with its unmet requirements clearly shown and must not be dispatchable. [D3, D4]
- Selecting an available dungeon must open party assignment. The player must be able to assign between one and four available heroes, subject to the currently unlocked party-size capacity. [M1, M2, D4]
- The assignment interface must show a preview of the selected party's estimated success rate and completion duration before dispatch. [M2]
- Party composition must affect both success rate and completion speed. Changing the selected heroes, their classes, levels, or equipment must be able to produce a visible change in at least one previewed value. Class mix must be part of this calculation rather than all classes being interchangeable. [M2]
- Dispatch must be disabled when no hero is selected, when the dungeon is locked, or when the selected party exceeds the unlocked capacity. The interface must state why dispatch is unavailable. [M1, D4]

## 5. Automated Quest Resolution

- Once dispatched, a quest must advance to completion over time without further player input or combat commands. [M1]
- Every active quest must display its dungeon, assigned heroes, and a progress bar that fills continuously over the quest duration. [M1]
- Higher hero levels, stronger relevant equipment, effective class composition, permanent generation bonuses, and applicable guild upgrades must improve the calculated quest performance; higher-level parties must be able to finish the same dungeon faster than lower-level parties. [M2, D2, D3, M3, D4]
- Quest dispatch and the start of progress must be shown with a smooth multi-frame animation. Progress must visibly interpolate rather than jump directly from start to completion. [A4]
- At quest completion, the game must present a results screen or overlay showing the outcome, loot found, experience gained, reputation gained, and any hero injuries. A completed quest must not silently resolve. [M1]
- Injuries, when produced by the resolution rules, must be associated with the affected hero and visibly described. They must not prevent the player from seeing or collecting the other quest results. [Core Vision]
- The results reveal, experience changes, reputation gain, and return to the Guild Hall must be animated over multiple frames. Closing the results must preserve all awarded state. [A4, V1]

## 6. Experience, Levels, and Hero Growth

- Quest experience must be applied automatically to participating heroes when results are resolved. [M1, D3]
- Each hero's current level and progress toward the next level must be visible in the roster and hero details. [D3]
- Reaching the experience threshold must automatically increase the hero's level and improve one or more displayed stats. [D3]
- A level-up must play a visible multi-frame effect and the updated level, experience progress, and stats must persist after the results screen is closed. [A4, V1]
- Higher levels must contribute to faster quest completion and access to higher dungeon tiers. [D3]

## 7. Loot and Equipment

- Completed quests must be capable of awarding gear in three categories: weapons, armour, and accessories. Each category must use distinct, recognisable icons. [D2, A3]
- Every hero must have at least one weapon slot, one armour slot, and one accessory slot. A slot may hold only its matching gear category. [D2]
- Awarded gear must enter the persistent equipment rack/inventory and be assignable to an eligible hero from the Guild Hall. [D2, V1]
- Each gear item must display its category, rarity, and stat modifiers. Harder dungeons must offer higher rarity or stronger modifiers than easier dungeons. [D1, D2]
- Before the player confirms an equipment change, a comparison tooltip must show the currently equipped item, the candidate item, and the resulting per-stat increases and decreases. [D2]
- Equipping an item must immediately update the hero's displayed stats and must affect subsequent quest success or duration calculations. Replaced equipment must return to the equipment rack rather than disappear. [D2, V1]
- Equipment changes must play a smooth multi-frame equip/highlight animation rather than snapping without feedback. [A4]
- Gear in the equipment rack and gear equipped by heroes must persist through prestige. [M3]

## 8. Reputation, Unlocks, and Guild Upgrades

- Completing quests must award guild reputation and animate the always-visible reputation meter from its prior value to its new value. [D4, A4]
- Reputation thresholds must unlock new dungeons, better recruitment candidates, and guild upgrades. Newly unlocked content must be visibly announced or highlighted. [D4]
- The game must provide guild upgrades that include increased party-size capacity and faster quest completion. Each upgrade must show its current state and gameplay effect. [D4]
- Party capacity upgrades must increase the number of heroes that can be assigned, up to the four-hero maximum. Quest-speed upgrades must reduce displayed and actual quest duration. [M2, D4]
- Purchased or otherwise unlocked guild upgrades must persist through prestige. [M3]
- Reputation must have a clearly displayed maximum. Reaching it must enable prestige; prestige must remain unavailable beforehand with the missing reputation requirement shown. [M3, D4]

## 9. Prestige: New Generation

- When reputation reaches its maximum, the player must be able to open a prestige confirmation view. [M3]
- Before confirmation, the view must explicitly state that prestige retires all current heroes and resets hero progression, while retaining equipment and guild upgrades. [M3]
- The same view must show the permanent bonuses the new generation will gain. These must include faster hero levelling and improved loot rarity rates. [M3]
- Confirming prestige must retire every current hero, clear active hero/party progression, start a new recruitable generation, and advance the displayed generation count. [M3, V2]
- Prestige must retain all collected equipment and guild upgrades and apply the advertised permanent bonuses to the new generation's experience gain and loot calculations. [M3]
- The stronger generation must support progression toward higher dungeon tiers through its faster growth and improved rewards. [Core Vision]
- Prestige must play a visible multi-frame transition or ceremony followed by a fade into the new generation's Guild Hall; it must not be an instantaneous reset or require restarting the application. [A4, V2]

## 10. Visual and Animation Requirements

- All visible environments, class sprites, gear icons, UI panels, and effects must share one illustrated fantasy visual language. Neon, unrelated photorealistic imagery, raw primitives, and conspicuous placeholder assets must not appear. [A2]
- Warrior, mage, rogue, and healer characters must be visually distinguishable at normal gameplay scale through class-specific silhouettes, clothing, colour accents, or equipment. They must not be represented only by solid-colour primitive shapes. [M2, A3]
- Quest dispatch, quest progress, result reveals, equipment changes, level-ups, reputation gains, prestige, and scene changes must each include continuous multi-frame tween or sprite animation. Scene changes must use brief fades instead of hard cuts. [A4]
- Animations must not block the underlying state change: after each animation completes, the interface must display the authoritative updated party, inventory, level, reputation, unlock, or generation state. [V1, V2]

## 11. State Continuity and Boundary Conditions

- The complete quest loop must remain connected: assign a valid party, dispatch it, observe automatic progress, receive results, add loot to inventory, apply experience, equip gear, and use the stronger party to attempt a harder dungeon. Each step must create a visible state change consumed by the next step. [V1]
- The complete game loop must remain connected: title screen, Guild Hall, recruitment, dispatch, results, equipment and levelling, reputation growth, prestige, and a playable new generation. [V2]
- A hero's displayed stats, level progress, equipment, availability, and quest calculations must agree with the same underlying state. UI navigation must not duplicate rewards or discard confirmed changes. [V1]
- A quest may award no injury, but its results must always state the injury outcome. Loot, experience, and reputation fields must always be present in results, including when any awarded amount is zero. [M1]
- Repeated activation of dispatch or prestige controls during their transition must not create duplicate quests, rewards, or generation resets. [M1, M3]

# Acceptance Criteria

1. **Launch and title [BUILD, A1]:** Running `godot --headless --path /workspace/game --quit-after 5` exits successfully without fatal errors. A normal launch first shows the styled Idle Dungeon Guild title screen, and the wax-sealed Play control fades into the Guild Hall.
2. **Recruitment and classes [M2]:** From the Guild Hall, the player can inspect and recruit heroes representing warrior, mage, rogue, and healer. Their sprites and stat profiles are observably distinct, and each hero exposes level and experience progress.
3. **Dungeon content [D1]:** The quest board contains at least four named dungeons with differing difficulty, duration, reward previews, and unlock requirements. A harder dungeon previews better loot than an easier one and rejects dispatch while its requirements are unmet.
4. **Party decisions [M2]:** The player can assign a valid party of one to four available heroes. Changing its classes, levels, or equipment visibly changes predicted success rate or duration, demonstrating that composition affects resolution.
5. **Automated quest loop [M1, V1]:** After one dispatch action, the quest progresses without combat input; an interpolating progress bar remains visible; completion opens animated results listing loot, experience, reputation, and injuries; the resulting inventory and hero progress remain changed after closing results.
6. **Equipment [D2, V1]:** Quest loot includes recognisable weapons, armour, and accessories. Each hero has matching slots, comparison tooltips preview per-stat changes, and equipping gear visibly updates stats and subsequent quest performance.
7. **Levelling [D3]:** Quest experience automatically fills visible hero progress. Crossing a threshold plays a level-up effect, increases displayed stats, and makes the hero faster on the same quest or eligible for a harder dungeon.
8. **Reputation and upgrades [D4]:** The reputation meter remains visible, animates after quest completion, and unlocks a dungeon, improved recruits, and upgrades. Increasing party capacity changes assignment capacity up to four; purchasing quest speed reduces both previewed and actual duration.
9. **Prestige [M3]:** At maximum reputation, prestige becomes available and previews faster levelling and better loot-rate bonuses. Confirmation retires all heroes, starts and labels a new generation, retains equipment and guild upgrades, and measurably applies the advertised bonuses without an application restart.
10. **End-to-end continuity [V2]:** In one running session the player can proceed from title to Guild Hall, recruit, quest, collect and equip loot, level heroes, gain reputation, prestige, recruit a new generation, and resume questing.
11. **Presentation [A2, A3]:** The title, Guild Hall, heroes, equipment icons, quest board, panels, progress bars, and controls use a coherent warm fantasy-tavern style with textured or illustrated surfaces and gold accents; no major component appears as an unstyled Godot default or placeholder primitive.
12. **Animation polish [A4]:** Dispatch, progress filling, results reveal, equipping, level-up, reputation gain, prestige, and scene transitions can each be observed across multiple frames, and navigation transitions use fades rather than hard cuts.
