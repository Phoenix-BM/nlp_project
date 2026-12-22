# Overview

Ant Colony is a complete, playable top-down management strategy micro-game for Godot 4. Gameplay is presented as a side-on cross-section: the surface occupies the top of the world and the colony is built through the soil below. The player acts as the colony's directing intelligence, planning tunnels and chambers, assigning ants to specialized work, gathering and preserving food, raising brood, and defending the queen through changing days, seasons, and hazards.

The central decision is workforce and layout allocation. An ant committed to one role is unavailable for other work; expanding the nest improves capacity but consumes labor, lengthens transport routes, and creates territory that may flood or require defense. Colony growth must therefore remain supportable by food income and reserves.

## Game Purpose

The game shall deliver a self-contained survival arc that begins at a themed title screen, develops from a queen and initial workers into a functioning colony, and ends when either the queen dies or the player reaches a defined survival milestone. The player's success shall be determined by their actions and the resulting colony simulation, not by a scripted showcase. A styled result screen shall summarize at least the outcome, population, and days survived and provide navigation to start another colony or return to the title screen.

# Functional Requirements

## 1. Application Flow and Game States

- The game shall launch into a themed title screen identifying the game as **Ant Colony** and offering a control that starts a new colony. [M5, A1, A4]
- Starting a new colony shall initialize a playable cross-section containing a visible surface, solid soil, a starting chamber, a visible queen, and an initial workforce. [M4, M5, V2]
- The active game shall advance time in days and seasons while colony systems continue to simulate. Threats and seasonal conditions shall alter gameplay during this state. [M5, D3, D4]
- The active game shall end when the queen dies or when the defined survival milestone is reached. These outcomes shall be caused by simulated game state and player decisions. [M5]
- The result screen shall clearly distinguish victory from colony loss, show colony statistics including population and days survived, and offer both restart and title-screen navigation. [M5, A4]

## 2. World View and Colony Layout

- The playable world shall visually and spatially distinguish the above-ground surface from layered soil, excavated tunnels, chambers, depth, food sources, ants, and active threats. These elements shall be represented with authored, textured environment art rather than a flat labeled grid or debug geometry. [V2, A1, A3]
- The queen shall occupy a visually distinct throne room/starting chamber. The queen's position and safety shall remain legible during play. [M4, D2, V1, A2]
- The player shall be able to mark valid solid-soil locations or regions for excavation. Invalid targets, including locations outside the playable soil or already-open space, shall not create duplicate work and shall receive clear visual rejection or disabled feedback. [M1, V3]
- Assigned diggers shall travel to reachable excavation targets and excavate them progressively over time. Excavation shall visibly transition soil into traversable tunnel or chamber space; it shall not be an instantaneous cosmetic tile toggle. [M1, M2, V3, A5]
- Ant movement and task access shall use the connected excavated layout. Disconnected marked areas shall remain unavailable until a route is opened. [M1]
- Route length and tunnel width shall have an observable movement effect: shorter and wider routes shall support faster delivery or traversal than longer and narrower routes. [D5]
- Tunnel depth shall affect flood exposure: shallow tunnels shall be more vulnerable to rain flooding than deeper tunnels. Chamber placement and routes shall therefore create meaningful transport, safety, defense, storage, or brood-efficiency tradeoffs. [D5]

## 3. Ant Selection, Assignment, and Roles

- The player shall assign available ants to work by dragging an ant to a valid task zone or role destination. Valid destinations shall visibly acknowledge the drag; invalid drops shall leave the ant's prior assignment unchanged. [M2, V3]
- Reassignment shall remove the ant from its previous job before it begins the new one. The number assigned across roles shall never exceed the living, assignable population. [M2, D1]
- The game shall support at least these four player-assigned roles, each with a distinct illustrated silhouette and distinct behavior rather than names or recolors alone: [M2, D1, A2]
  - **Forager:** travels through an entrance to visible surface food, collects a discrete load, visibly carries it back through the tunnel network, and deposits it in colony storage. [M2, M3, V3, A5]
  - **Digger:** travels to a reachable marked soil boundary and performs progressive excavation. [M1, M2, V3, A5]
  - **Nurse:** attends visible eggs or larvae in a nursery and measurably shortens or advances their hatching process. [M2, M4, V3, A5]
  - **Soldier:** patrols or guards entrances and engages invading insects, reducing the threat to workers and the queen. [M2, D3, V3, A5]
- Assigning more ants to one role shall reduce the workforce available to other roles, making food, excavation, brood care, and defense competing priorities. [D1]
- Ants shall visibly move to and perform their jobs; changing only role counters, labels, icons, or colors is insufficient. [M2, V3]

## 4. Chambers and Designations

- The player shall be able to designate eligible excavated chamber areas as a nursery, food store, barracks, or throne room. A designation shall be applied only to a valid excavated chamber and shall visibly change its environment art and props. [D2, A3]
- Chamber types shall have the following distinct functional effects: [D2]
  - **Nursery:** provides a brood-tending destination and increases egg/larva hatching efficiency when staffed by nurses.
  - **Food store:** accepts returned food and reduces stored-food spoilage compared with food kept without its protection.
  - **Barracks:** provides the soldier-training/assignment function and supports colony defense.
  - **Throne room:** houses the queen and brood production; loss of the queen ends the colony.
- Chamber roles shall remain identifiable from their visual construction and props without relying solely on text labels. [D2, A3]

## 5. Food Economy and Foraging

- Multiple visible food sources shall appear at varied surface locations. Sources shall vary by type, placement, or yield so that choosing where to forage affects travel and return. [M3, D4, V2]
- Each source shall have a finite visible supply. Collection shall visibly deplete or remove the source rather than increasing a counter remotely. [M3, D4, V3]
- A foraging cycle shall require outward travel, collection, visible carrying, return through a connected entrance and tunnel route, and deposit into storage before the colony's stored-food total increases. [M3, V3, A5]
- Stored food shall be consumed over time by living ants. A larger population shall impose a larger food demand, and colony growth shall be limited by the food the colony can gather and preserve. [M3, M4]
- Food that is not protected by functional food-store capacity shall spoil faster than protected food. [D2]
- When stored food cannot meet consumption, the colony shall enter a clearly visible starvation state. Starvation shall have simulated consequences, including deterioration and eventual ant deaths if the shortage continues, and shall provide feedback beyond a changing number or text-only notice. [M3, V3]
- Surface food availability shall change through depletion and the passage of days or seasons. Summer shall provide more abundant surface food; winter shall freeze or suppress surface food and interrupt normal supply lines, forcing reliance on reserves. [D4, D3]

## 6. Queen, Brood, and Population

- The queen shall be a visible, authored character with a silhouette distinct from workers and shall periodically produce visible eggs in or near the throne room. [M4, A2]
- Eggs shall visibly progress into larvae and then hatch into new ants. Brood shall exist as world objects or illustrated states, not solely as a timer or numeric counter. [M4, V3, A2, A5]
- Nurses working in a functional nursery shall measurably improve hatch progress relative to unattended brood. [M2, M4, D2]
- On hatching, a new ant shall visibly join the colony and increase the living population. It shall then contribute to ongoing food consumption and become available for assignment under the game's assignment rules. [M4, V3]
- Population growth shall stop or reverse when food shortage causes starvation; population shall not grow independently of the food economy. [M3, M4]
- Harm reaching the queen shall reduce her safety/health state. If it reaches the death threshold, gameplay shall end immediately in colony loss and transition to results. [M4, M5]

## 7. Days, Seasons, Threats, and Counterplay

- The HUD shall show the current day and season, and transitions between seasons shall receive a deliberate visual presentation. [V1, A5]
- Summer shall combine relatively abundant food with increased predator or invader pressure. Winter shall reduce or freeze surface food, making stored reserves and food preservation more important. These effects shall be mechanically different. [D3, D4]
- Rival insects shall periodically enter through colony entrances, visibly move through accessible routes, and attack ants or threaten the queen. Soldiers assigned to entrance patrol or defense shall engage them; adequate defense shall reduce or prevent damage. [D3, V3, A2, A5]
- Rain shall periodically threaten shallow colony areas with visible flooding. Flooding shall affect routes or occupants rather than serving as warning text only. Building deeper routes/chambers shall reduce exposure and provide counterplay. [D3, D5, V3, A5]
- The implementation shall include at least two mechanically distinct threat systems from rival insects, rain flooding, and winter supply loss. Each included system shall affect a different colony concern and expose a corresponding player response such as soldier allocation, depth planning, route planning, or reserve building. [D3]
- Threat warnings shall identify the affected area or system early enough for the player to react, and active threats shall be visible in the game world. [V2, V3, A4]

## 8. HUD, Controls, and Feedback

- During gameplay, a cohesive themed HUD shall continuously and legibly show population, stored food, current day and season, queen safety/health, and the workforce distribution among foragers, diggers, nurses, and soldiers. HUD elements shall not overlap the playable view or one another at the target window size. [V1, A1, A4]
- Controls or contextual prompts shall communicate how to mark excavation, drag ants to tasks, and designate chambers. Prompts shall use themed frames, icons, and typography consistent with the title and result screens. [A4]
- Selection and drag state, valid and invalid assignment destinations, queued excavation, excavation progress, chamber designation, food pickup/carry/deposit, brood progress/hatching, attacks, flooding, seasonal changes, starvation, damage, and death shall each produce visible world or UI feedback. [V3]
- Moving, digging, carrying food, hatching, combat, flooding, and screen/state transitions shall use deliberate animation, particles, or both; they shall not be conveyed only through static single-frame swaps, primitive flashes, or text messages. [A5]
- Ants, queen, eggs/larvae, and threats shall use authored illustrated or pixel-art forms with readable silhouettes; dots, letters, generic icons, and recolored copies shall not serve as character representations. [A2]
- Menus, gameplay, HUD, warnings, and results shall share a cohesive underground-colony art direction, including themed UI chrome, icons, fonts, frames, and a consistent palette. Default Godot controls or plain rectangle-and-text presentation shall not be the final appearance. [A1, A4]

## 9. Boundary and Consistency Rules

- Only living ants may be selected or assigned. Dead ants shall stop working, moving, consuming food, and contributing to population and role totals.
- Ants shall not traverse solid soil, disconnected chambers, or unavailable surface routes. Tasks that lose connectivity shall pause or become unavailable until a route is restored.
- A depleted food source shall not provide additional loads. Foragers shall choose another available reachable source or become idle.
- Resource, health, population, brood, and role counts shall never display impossible negative values.
- Restarting shall discard the completed colony state and initialize a fresh colony, including time, threats, food sources, excavation, chambers, brood, population, and assignments.

# Acceptance Criteria

1. **Build and launch:** Running `godot --headless --path /workspace/game --quit-after 5` exits successfully without fatal errors. The normal launch begins at the themed title screen. [BUILD, M5]
2. **Playable loop:** A player can start a colony, make consequential excavation and workforce decisions, experience time/season progression and at least two distinct hazards, reach queen death or the survival milestone, view statistics, and restart or return to title. [M5, D3]
3. **Excavation:** Marking reachable solid soil creates queued work; visible diggers travel to it and excavate over time; the resulting open route changes where ants can move and work. [M1]
4. **Roles:** Forager, digger, nurse, and soldier assignments can be made through drag interaction. Each has a distinct silhouette, travels to its work, and changes food, excavation, brood, or defense respectively. Reallocating labor creates an observable tradeoff. [M2, D1]
5. **Food simulation:** Visible finite surface sources are visited and depleted; foragers visibly carry loads through connected routes and deposit them; food is stored, can spoil, and is consumed. Sustained shortage visibly causes starvation and ant loss. [M3, D4]
6. **Brood simulation:** The visible queen produces visible eggs/larvae; attended nursery brood hatches faster than unattended brood; hatch animation produces a new assignable ant whose food demand is included. [M4]
7. **Chambers:** Nursery, food store, barracks, and throne room are visually distinguishable and respectively affect brood care, spoilage/storage, soldiers/defense, and queen/brood operation. [D2]
8. **Layout strategy:** A demonstration comparing different layouts shows that route length or width changes travel/delivery and that depth changes flood exposure; chamber placement produces at least one additional efficiency, storage, brood, or defense consequence. [D5]
9. **Threat differentiation:** At least two included threats act on different systems and accept different counterplay. Insects can be opposed by soldiers, shallow flooding can be mitigated through depth planning, and/or winter food loss can be mitigated by reserves. [D3]
10. **HUD:** At a glance, the player can read population, food, day/season, queen safety, and all four role totals from non-overlapping themed HUD components. [V1]
11. **Spatial readability:** Without relying on debug labels, the gameplay view distinguishes surface, soil, open routes, chamber types, depth, food, ant types, brood, queen, and active threats. [V2, A2, A3]
12. **Action feedback:** Digging, dragging/assignment, foraging and carrying, hatching, starvation, and each included threat produce persistent or animated visible feedback in addition to counters or messages. [V3, A5]
13. **Presentation:** Title, game, warnings, HUD, and result screen use one cohesive authored visual language. Characters and terrain are illustrated/textured, and the final presentation contains no default-control, flat-grid, letter/dot-character, or debug-placeholder art. [A1, A2, A3, A4]
