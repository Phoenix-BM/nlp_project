# Overview

Cardgame Spire Descent is a complete, polished Godot 4 deckbuilding roguelike micro-game. A run begins with class selection and proceeds through a branching spire map across three acts. The player fights turn-based card battles, drafts cards, acquires relics, and uses shops, rest sites, and events to improve the run before facing each act boss. Player health and the evolving deck persist between encounters. The run ends in victory after the third-act boss or in defeat when the player's health reaches zero.

The implementation shall present a coherent dark-fantasy vertical slice suitable for release rather than a prototype. Illustrated or pixel-art assets, styled controls, custom or themed typography, animation, and transitions shall be used throughout; default Godot styling, plain solid-color screens, raw geometric placeholders, and text-only representations are not sufficient.

## Game Purpose

The game shall provide tactical battles in which the player uses advance knowledge of enemy actions, a limited energy budget, and a class-specific deck to balance offense, defense, and engine-building. Between battles, meaningful route and drafting choices shall let the player pursue combinations of cards and relics powerful enough to defeat increasingly difficult encounters and the final boss.

# Functional Requirements

## Run Flow and Persistent State

- The connected game flow shall be: Title Screen -> Class Select -> Act Map -> selected node experience -> post-combat reward when applicable -> Act Map, continuing through an act boss and subsequent acts until Victory or Death.
- A player shall be able to reach and complete combat, elite, shop, rest, event, and boss nodes within one run without restarting the application.
- Run state shall retain at minimum the selected class, current and maximum health, current deck, owned relics, current act, current map position, and statistics needed by the victory screen.
- Current health shall persist between fights; starting a new encounter shall not automatically restore the player to full health.
- Defeating the boss of Acts 1 and 2 shall advance the player to the next act. Defeating the Act 3 boss shall end the run in victory.
- If player health reaches zero during combat, card play shall stop and the game shall transition to a death/game-over state. That state shall provide a working route to begin another run or return to the title screen.
- A New Run action shall initialize fresh run state and proceed to class selection.
- If a valid saved run exists, Continue shall restore that run. If no saved run exists, Continue shall be visibly disabled or otherwise clearly unavailable.

## Title Screen

- The initial interactive screen shall show the title “Cardgame Spire Descent,” a working New Run button, and a Continue button.
- The title shall use ornate, custom, or otherwise fantasy-themed typography.
- The background shall be authored dark-fantasy artwork depicting a dark tower silhouette against a stormy sky, or an equivalently specific fantasy landscape/card illustration; it shall not be the default Godot background or a flat color.
- Activating New Run shall transition to Class Select. Screen changes shall use a multi-frame fade or slide rather than a hard cut.

## Class Select

- The player shall choose exactly one of three playable classes before entering the first act: Warrior, Rogue, or Mage.
- Each class option shall display its name, a unique authored portrait, a description of its starting deck, and its signature mechanic.
- Warrior gameplay shall support strength scaling, in which strength increases the effectiveness of applicable attacks.
- Rogue gameplay shall support shiv generation, in which cards can create playable shiv cards or equivalent temporary attacks.
- Mage gameplay shall support orb channelling, in which cards can create/channel orbs that produce class-specific effects.
- The three classes shall have different starting decks and distinct class card pools, not merely renamed or recolored copies of the same cards.
- Selecting and confirming a class shall initialize that class's starting deck and signature-mechanic state, then transition to the Act 1 map.

## Map Navigation

- Each act shall display a themed branching route map with connected nodes and the player's current position.
- The map shall contain visually distinguishable node types for normal combat, elite combat, shop, rest site, event, and boss encounters. Node distinctions shall use themed icons, not text labels or color changes alone.
- At one or more progression points in each act, at least two reachable next nodes shall be available so the route is not linear.
- Only nodes connected to the current position and valid as the next step shall be selectable. Selecting one shall commit the route and open its associated experience.
- Completed, current, reachable, and unavailable nodes shall have visibly different states.
- The boss shall occur at the end of each act's route.
- Entering or leaving the map shall use a smooth multi-frame transition.

## Turn-Based Card Combat

- Combat shall alternate between a player turn and an enemy turn; the player shall not play cards during enemy resolution.
- At the start of each normal player turn, the player shall gain 3 energy and draw until 5 cards have been drawn for that turn, subject to explicit card or relic modifiers.
- Cards shall show a readable name, energy cost, rules description, rarity, type, and illustrated art while in the player's hand.
- The player shall be able to play cards by clicking them or dragging them to a valid target/play area.
- A card may be played only when its targeting and other conditions are valid and the player has at least its displayed energy cost.
- Playing a card shall deduct its cost immediately and resolve its described effects once. An unaffordable or otherwise invalid card shall not resolve or consume energy and shall provide clear disabled/invalid feedback.
- Attack cards shall deal their stated damage to the target, modified by applicable strength, statuses, relics, and conditions.
- Skill cards shall be able to grant block and may provide other described effects.
- Power cards shall apply lasting buffs for the combat rather than acting as ordinary one-time attacks.
- The combat card set shall also support draw, buffs, debuffs, multi-hit attacks, and conditional effects.
- A prominent End Turn button shall end the player's turn. Remaining hand cards shall be handled consistently by the game's draw/discard model, and the next player turn shall produce a newly drawn hand.
- During enemy resolution, each living enemy shall execute the intent shown during the preceding player turn. The combat shall then clear/reset the player's block and begin the next player turn; block shall not carry across turns unless an explicit named card or relic effect says otherwise.
- Block shall absorb incoming attack damage before health. Damage up to the current block value shall reduce block only; excess damage shall reduce health by the remaining amount.
- Reducing all enemies' health to zero shall end the encounter and prevent further enemy actions.

## Combat Information and Enemy Intent

- At 1280x720, the combat screen shall simultaneously and legibly show player current/max health, enemy current/max health, current/max energy, player block, the hand with readable card text, enemy intent, and the relic bar without overlap or clipping.
- Before the player acts, every living enemy shall visibly announce its next action as attack, buff, or debuff using a themed icon and/or explicit text.
- An attack intent shall show its damage amount; multi-hit intent shall communicate both damage per hit and hit count. Buff and debuff intents shall identify their nature sufficiently for the player to distinguish and plan around them.
- Enemy intent shall remain visible throughout the player's decision phase and shall update only after the announced enemy action resolves.
- Status effects on the player or enemies shall have visible themed icons and readable stack/value information where applicable.
- Every attack card shall create a multi-frame card-play motion, hit response, and visible floating damage number on the target.
- Enemy attacks shall use a multi-frame attack animation and visible player hit response.
- Gaining block shall animate the appearance or strengthening of a shield icon at the player and update the visible block value.
- Applying buffs or debuffs shall animate the associated status icon appearing or changing.
- Card draw, card play, damage numbers, enemy attacks, block changes, and status application shall use smooth tweens or sprite animation; their visible state changes shall not occur as a single-frame snap.

## Cards, Decks, and Rewards

- The complete game shall contain at least 20 mechanically distinct collectible cards across the three class pools.
- Every collectible card definition shall include a unique name, energy cost, explicit effect description, card type, rarity, class/card-pool membership, and distinct authored illustration.
- The card set as a whole shall include meaningful examples of direct damage, block, card draw, buffs, debuffs, multi-hit attacks, and conditional effects. Cards shall not satisfy the count through functionally identical copies with changed names or values alone.
- Each card shall be classified as Common, Uncommon, or Rare. These rarities shall use three consistent, visibly distinct border colors or border treatments across the hand, rewards, shops, and other card views.
- After winning a normal or elite combat, the player shall see exactly three card choices sampled from the selected class's eligible card pool and a Skip action.
- Selecting one offered card shall add exactly that card to the persistent deck and close the reward screen. The other two cards shall not be added.
- Selecting Skip shall close the reward screen without changing the deck.
- Reward cards shall expose all information needed to compare them before the choice, including name, cost, description, rarity, and art.

## Relics

- The game shall contain at least five distinct collectible relics with unique passive rule-modifying effects.
- Supported relic effects shall include rule changes comparable to gaining 1 additional energy each turn and drawing 2 additional cards on turn 1; every relic shall have a specific implemented effect rather than being cosmetic.
- Every relic shall have a unique authored icon, name, and tooltip description that states its effect.
- Owned relic icons shall remain visible in a relic bar at the top of the map, combat, and other run screens where run status is displayed.
- Hovering or focusing a relic icon shall display its tooltip; moving focus away shall dismiss it.
- Winning an elite encounter shall always award a relic. The relic shall be added to the owned relic bar and its passive effect shall apply at all specified times thereafter.

## Shops, Rest Sites, and Events

- A shop node shall open an interactive shop experience that offers run improvements such as cards or relics and allows the player to leave and return to the map. Any displayed purchase price and affordability state shall be enforced consistently.
- A rest node shall open an interactive rest-site experience with at least one meaningful run-state action, such as restoring a clearly stated amount of persistent health, then return the player to the map.
- An event node shall present a themed scenario with at least one explicit choice and shall apply the selected choice's stated consequence to run state before returning to the map.
- Shop, rest, and event screens shall use authored dark-fantasy imagery and styled controls consistent with the rest of the game.

## Acts, Enemies, and Bosses

- A complete run shall contain three distinct acts, each ending in its own boss combat.
- Regular and elite encounters shall use visually distinct, detailed enemy sprites. Elite encounters shall be identifiable as higher-risk encounters on both map and combat screens.
- Each act boss shall use a unique, larger authored sprite, a unique combat mechanic, and a multi-phase action pattern.
- A boss phase change shall be driven by a defined combat condition, visibly communicated, and alter the boss's intent sequence, available actions, or rules. Bosses shall not behave as enlarged regular enemies.
- Boss special attacks and phase transitions shall use bespoke multi-frame visual feedback.
- The three bosses shall be mechanically and visually distinct from one another.

## Victory and Run Completion

- Defeating the final boss shall transition to a dedicated victory screen and mark the run complete.
- The victory screen shall identify the successful class and show run statistics, including at minimum acts completed, encounters won, cards acquired or final deck size, and relics collected.
- The victory screen shall provide a working action to start a new run or return to the title screen.

## Visual and Presentation Requirements

- All screens shall share one coherent dark-fantasy visual language, including palette, typography, card frames, portraits, enemies, map icons, panels, buttons, relics, and effects.
- Cards shall use illustrated art and styled rarity-aware borders; enemies and class portraits shall use detailed authored sprites or illustrations; map nodes and relics shall use unique themed icons.
- Buttons, panels, meters, and tooltips shall use custom styling and themed fonts. Default Godot widgets shall not remain visibly unstyled.
- Distinct content shall have materially distinct art. Character classes, card illustrations, enemies, bosses, relic icons, and map node icons shall not be represented solely by labels, programmatic primitives, or palette swaps.
- All screen changes shall use multi-frame fades or slides. Interactive animations shall preserve legibility and shall finish in a stable state that accurately communicates the current board and run state.

# Acceptance Criteria

- **BUILD:** Running `godot --headless --path /workspace/game --quit-after 5` exits with code 0 and produces no fatal errors.
- **M1 — Card combat:** In a playable combat, a player turn displays a five-card draw and 3 energy; card costs are visible; an attack can be clicked or dragged to damage an enemy; a skill can be played to gain block; energy decreases by the played card's cost; and End Turn starts enemy resolution. The mechanic is shown with authored card and combat artwork.
- **M2 — Intent and block:** Before player input, every enemy displays an attack-with-number, buff, or debuff intent. The announced action executes after End Turn. Visible block absorbs attack damage, excess damage reduces health, and block resets each turn unless an explicit effect overrides it. Intent, shield, and status visuals use themed assets.
- **M3 — Rewards and route choice:** Winning combat opens a reward with exactly three readable cards and Skip. Choosing one adds only that card; Skip adds none. Common, Uncommon, and Rare rewards have distinct border treatments. The act map includes all six node types and at least one genuine branch with two selectable routes, represented by themed icons.
- **D1 — Classes:** Class Select offers Warrior, Rogue, and Mage before the run. Each has a unique portrait, starting-deck description, different starting deck and class card pool, and working strength, shiv, or orb signature mechanic respectively.
- **D2 — Card depth:** Inspection and play demonstrate at least 20 distinct card definitions. Every card has a name, cost, description, rarity, type, and authored illustration, and the pool includes damage, block, draw, buff, debuff, multi-hit, and conditional behaviors.
- **D3 — Relics:** At least five uniquely illustrated relics have different implemented passive effects. Owned relics appear in the top relic bar and reveal effect tooltips on hover/focus. Every completed elite combat awards a relic.
- **D4 — Three acts:** A run can progress through three acts. Each act ends with a visually larger, distinct boss whose condition-driven second phase changes its behavior. Defeating Act 3's boss opens the statistics-bearing victory screen.
- **V1 — Combat readability:** At 1280x720, player health, enemy health, energy, hand/card text, enemy intents, block, statuses, and relic bar are simultaneously readable and do not overlap or clip.
- **V2 — Action feedback:** Playing an attack produces card motion, a target hit animation, and a damage number; gaining block animates a shield; applying a status animates its icon; and enemy attacks visibly animate. After each sequence, health, block, energy, statuses, and intent are discernible from a single frame.
- **V3 — Connected loop:** Without restarting, the player can traverse Title -> Class Select -> branching Map -> Combat -> Card Reward -> Map and visit shop, rest, and event nodes, defeat each act boss, and reach Victory; reaching zero health instead reaches Death.
- **A1 — Title presentation:** The game launches to a styled title screen with the game name, functional New Run and Continue controls, themed typography, and authored stormy-spire or equivalent fantasy background artwork. New Run reaches Class Select.
- **A2 — Art coherence:** Cards, characters, enemies, bosses, map nodes, relics, effects, panels, and controls consistently use a dark-fantasy palette and compatible authored-art style, with no visible default widgets or unrelated placeholder art.
- **A3 — Asset specificity:** Cards have illustrations, readable text, and styled borders; classes and enemies have distinct detailed portraits/sprites; bosses have larger unique sprites; map types have themed icons; relics have unique icons; and UI uses styled widgets and themed fonts rather than plain text boxes or primitives.
- **A4 — Motion and transitions:** Card draw and play, damage numbers, enemy attacks, block appearance, status application, boss phase changes, map transitions, and screen changes all visibly progress over multiple frames using tweens or sprite animation. Screen changes fade or slide and do not hard-cut.
