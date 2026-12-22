# Overview

Gladiator Arena is a complete, playable management tycoon micro-game built in Godot 4. The player owns a gladiatorial arena in a fantasy-Roman setting and manages a season by recruiting gladiators, assigning training, scheduling matchups, betting, watching automatic fights, and balancing spectacle against fighter survival and operating costs.

The game shall present a polished vertical slice rather than a prototype. Management and combat shall share a coherent sand-and-steel visual identity, with authored illustrated or pixel-art assets, themed Roman UI, animation, and visible feedback for player actions.

## Game Purpose

The player's goal is to finish an arena season with strong results by earning gold, increasing arena prestige, winning bouts, and developing notable gladiators. Success requires balancing combat effectiveness, crowd appeal, training investment, operating expenses, betting risk, and the possibility that gladiators will be injured or killed.

# Functional Requirements

## 1. Game Flow and Season Structure

- The game shall open on a styled title screen from which the player can start a new arena season.
- Starting a new season shall initialize the roster, recruitment market, gold, arena prestige, season wins, calendar, and upcoming opponent progression, then open the main arena compound view.
- Time shall be represented as days grouped into weeks and shall advance toward scheduled fight nights. Advancing time shall progress active training and reach scheduled bouts.
- The playable loop shall support this complete sequence: title screen, new season, recruitment and training, matchup scheduling, fight night, post-fight results, return to management for the next week, and final season results.
- Gold, arena prestige, and season wins shall persist across management and fight-result transitions during the active season.
- The season shall have a defined ending. At that point, the game shall show a styled result screen containing final season statistics and champion-gladiator highlights.

## 2. Main Arena Compound and Navigation

- The main management view shall depict the training grounds, barracks, arena floor, and management office as visually distinct, recognizable parts of one arena compound.
- The player shall be able to reach roster/recruitment, training, scheduling, and arena-management functions from the compound view.
- Management views and fight-night views shall be visually distinct: management shall emphasize the compound and planning UI, while combat shall emphasize the arena floor, fighters, and crowd.
- A non-overlapping management HUD shall keep the current gold and arena prestige permanently visible and shall also present a roster summary and calendar or fight schedule.

## 3. Gladiators, Recruitment, and Roster

- The recruitment interface shall offer gladiators from a slave market or free-fighter pool. Each offer shall display its gold cost before purchase.
- Every gladiator shall have, at minimum, a name or identifier, strength, speed, defense, weapon preference/fighting style, crowd appeal, health/status, and recruitment cost.
- Recruiting shall be allowed only when the player has enough gold. A successful recruitment shall deduct the displayed cost, remove or update the market offer, add the gladiator to the player's roster, and visibly confirm that the gladiator joined.
- If the player lacks sufficient gold, recruitment shall not change gold or roster state and shall show an insufficient-funds response.
- The roster shall distinguish fighters who are available, training, injured, scheduled, or dead. Dead gladiators shall no longer be selectable for training or future matchups; injured gladiators shall be unavailable until the implemented recovery condition is met.
- At least four visually and mechanically distinct weapon styles shall exist:
  - sword and shield;
  - trident and net;
  - dual blades;
  - heavy mace.
- Weapon styles shall affect automatic combat behavior or performance and crowd response; they shall not differ only by their text labels. Each style shall use distinct authored warrior artwork, armor/weapon details, and silhouette.
- Gladiators may differ in personality or audience role. In particular, the roster shall permit high-appeal crowd favorites and lower-appeal efficient combatants so that combat strength and spectacle are not always the same choice.

## 4. Training and Time Progression

- Between fights, the player shall be able to assign an eligible roster gladiator one of at least three regimens: strength drills, sparring, or showmanship practice.
- The regimens shall have different stat priorities: strength drills shall improve strength, sparring shall improve combat-oriented capability through a different stat effect, and showmanship shall improve crowd appeal. The three choices shall not produce identical changes.
- Assigning or completing training shall cost gold, representing trainer fees and related upkeep. Training shall never provide its stat benefit for free.
- Training benefits shall be applied over advancing in-game days rather than instantaneously at no time cost.
- The interface shall show the selected regimen, its cost, duration/progress, and affected statistic before confirmation.
- On training progress or completion, the game shall visibly show movement in the training area and clearly report the resulting stat changes.
- The player shall be prevented from starting a regimen when the fighter is ineligible or the player cannot pay its cost, with the reason shown and no unintended state change.

## 5. Scheduling, Matchups, and Opponents

- A calendar shall display available or upcoming fight nights and any scheduled matchup.
- Before a fight night, the player shall select an eligible owned gladiator and an available opponent, then confirm the matchup for a calendar slot.
- The same gladiator shall not be placed in conflicting matchups, and dead or otherwise unavailable gladiators shall not be selectable.
- Opponents shall include both visiting challengers and rival-arena fighters.
- Opponents shall vary in strength, speed, defense, weapon style, crowd appeal or fighting approach, and overall difficulty. They shall use visually distinct authored variants rather than identical presentation with text-only differences.
- Opponent difficulty shall escalate later in the season while retaining variation in style; later opponents shall, overall, pose a greater combat challenge than early opponents.

## 6. Betting

- Before combat begins, the player shall be able to wager an affordable amount of gold on a fight outcome, including backing the player's selected fighter.
- The betting interface shall show the wager, selected outcome, and potential return before confirmation.
- Confirming a wager shall reserve or deduct the wager from available gold. A correct prediction shall pay a return greater than the stake; an incorrect prediction shall lose the stake.
- A wager greater than available gold or otherwise invalid shall be rejected without changing game state.
- Fight outcomes shall not be predetermined solely by the player's selection or higher displayed rating. Stats and styles shall influence the result, but controlled randomness shall permit credible upsets, making betting a genuine risk/reward choice.

## 7. Automatic Fight Night

- When the scheduled date is reached, the game shall transition to a dedicated fight-night scene showing the textured arena floor, both gladiators, surrounding colosseum architecture, visible spectators, and fight HUD.
- Once a fight begins, both gladiators shall battle automatically. The player may watch but shall have no direct control over attacks, defense, movement, or the outcome.
- Combat resolution shall use fighter stats and weapon style, together with bounded randomness, to determine attack timing/effectiveness, damage, and the winner.
- The fight HUD shall show each gladiator's identity and current health and shall show a visible crowd-excitement meter throughout the fight.
- Dramatic events—including near-death states, comebacks, strong exchanges, and finishing moves—shall visibly increase or otherwise affect crowd excitement and trigger crowd reactions.
- Combat shall include visible hit feedback, attack animation, health loss, fighter reactions, and blood or spark effects. The fight shall end when its resolution condition is met and shall not leave the game in an unresolved state.
- The winner shall earn prize gold for the player's arena when applicable, and a player-owned winner shall increment season wins.
- A losing player-owned gladiator shall face a resolved consequence: survival without injury, injury requiring medical treatment/recovery, or death. The outcome shall not be purely cosmetic.
- Injury shall generate a visible status and medical bill; paying or applying that bill shall reduce gold as part of post-fight accounting. Death shall visibly identify the deceased fighter and permanently remove that fighter from future availability.
- The post-fight results view shall show the winner, prize and betting result, crowd response/excitement, injuries or death, gold changes, prestige changes, and updated season wins before allowing the player to proceed.

## 8. Economy, Prestige, and Arena Progression

- Gold shall be the spendable currency and its current value shall remain visible throughout management play.
- Revenue shall include ticket sales based on crowd size, sponsor income based on arena prestige, fight prize gold, and successful betting returns.
- Expenses shall include recruitment, training, gladiator upkeep, arena maintenance, and medical bills for injured fighters.
- At each accounting event, the game shall visibly itemize or summarize income, expenses, and the resulting gold balance so changes are traceable.
- The game shall not permit a purchase, training assignment, or wager whose required upfront cost exceeds available gold.
- Arena prestige shall be a tracked value that can grow through exciting fights and famous/high-appeal gladiators.
- Higher prestige shall produce an observable economic benefit by attracting larger crowds and/or richer sponsor deals; prestige therefore shall affect ticket or sponsor revenue rather than acting only as a score display.
- Crowd size and ticket revenue shall reflect relevant spectacle factors such as prestige, gladiator appeal, and fight excitement.
- Arena upgrades shall be purchasable with gold and shall improve an arena-related capacity or economic effect, supporting the goal of attracting larger crowds or richer sponsors. Upgrade state and benefit shall persist for the remainder of the season.
- Regular progression shall account for gladiator upkeep and arena maintenance, preventing income from being disconnected from operating costs.

## 9. Visual, Audio, and Feedback Requirements

- All screens shall use a consistent Roman-fantasy sand-and-steel art direction. Primary gameplay presentation shall use authored illustrated or pixel-art assets rather than plain programmatic shapes, flat untextured areas, or default Godot controls.
- The arena floor shall use textured sand with visible blood stains and weapon marks. Illustrated colosseum architecture and crowd seating shall surround it.
- Themed UI shall use Roman chrome: scroll/tablet-styled gladiator cards, coin motifs for gold, and stone-and-iron menu and panel backgrounds.
- Recruitment, training, scheduling, betting, combat, and results controls shall remain readable and non-overlapping at the game's supported window size. Enabled, disabled, selected, and unaffordable states shall be visually distinguishable.
- The compound and fight scenes shall include ambient motion, including torch flicker or dust motes. Training shall show movement; fighters shall animate attacks and reactions; spectators shall cheer or react during dramatic moments.
- Audio shall reinforce the arena setting with crowd ambience/reactions and combat impact feedback for weapon clashes and hits.
- Every confirmed player action shall produce immediate visible feedback. Actions that cannot be completed shall explain why and shall not silently consume resources or alter state.

## 10. Reliability and State Integrity

- The Godot 4 project shall launch successfully from `/workspace/game/` using the required headless build command and shall produce no fatal startup errors.
- Scene transitions shall preserve all active-season state needed by the next scene, including roster statuses and stats, finances, prestige, wins, schedule, training, bets, and upgrades.
- Repeated confirmation input shall not charge a cost, recruit a fighter, place a wager, schedule a matchup, or award a result more than once.
- If no eligible fighter, opponent, or affordable action is available, the interface shall remain operable and communicate the blocking condition rather than entering an invalid or unwinnable UI state.

# Acceptance Criteria

- **AC-01 — Build gate:** Running `godot --headless --path /workspace/game --quit-after 5` exits with code 0 and no fatal errors. (BUILD)
- **AC-02 — Recruitment:** From a new season, the player can inspect a market candidate with strength, speed, defense, weapon preference, crowd appeal, and price; purchasing deducts gold and adds that candidate to the roster. An unaffordable purchase is rejected. The interaction uses authored themed visuals. (M1, V3, A2, A4)
- **AC-03 — Training:** The player can assign strength drills, sparring, and showmanship to eligible gladiators. Each costs gold and time, produces a different stat effect, and visibly reports progress and stat changes. (M2, D2, V3, A5)
- **AC-04 — Scheduling and combat:** The player can schedule an eligible roster gladiator against an available opponent. On the scheduled fight night, combat resolves automatically from stats, style, and randomness; health, hits, crowd excitement, and reactions are visible. (M3, V1, V2, V3)
- **AC-05 — Fight consequences:** A completed fight declares a winner, awards applicable prize gold, resolves the bet, and can injure or kill the losing owned gladiator. Injury produces a medical cost and unavailable status; death permanently prevents later selection. (M3, M4, D5, V3)
- **AC-06 — Economy:** Gold is always visible in management play. At least one completed management/fight cycle demonstrates revenue from tickets and sponsors and expenses from recruitment, training, upkeep, maintenance, or medical treatment, with changes presented to the player. (M4, V1)
- **AC-07 — Full season loop:** A playthrough can move from title to a new season, through recruit/train/schedule and fight results, into a subsequent week, and eventually to a season-end screen showing statistics and champion highlights. Prestige and season wins update and persist. (M5)
- **AC-08 — Weapon-style depth:** The game contains sword-and-shield, trident-and-net, dual-blade, and heavy-mace gladiators. Their authored sprites have different silhouettes and equipment, and their combat behavior/performance or crowd response differs in play. (D1, A2)
- **AC-09 — Opponent depth:** Visiting challengers and rival-arena fighters have differing stats and approaches, use visually distinct authored variants, and later-season opposition is demonstrably stronger overall than early-season opposition. (D3)
- **AC-10 — Prestige:** Exciting fights and high-appeal/famous gladiators can raise prestige; a higher prestige value produces a larger crowd, richer sponsor income, or otherwise visibly increased revenue. (D4, M4)
- **AC-11 — Betting risk:** The player can place an affordable pre-fight wager, see its potential return, win extra gold on a correct result, and lose the stake on an incorrect result. Repeated fights permit stat-driven but non-guaranteed outcomes, including upsets. (D5)
- **AC-12 — Information layout:** The management HUD has clear, non-overlapping regions for gold, prestige, roster summary, and calendar/schedule. The fight HUD clearly shows both fighters' health and crowd excitement. (V1, A4)
- **AC-13 — Distinct environments:** The compound visibly separates training grounds, barracks, arena floor, and management office. Combat occurs in a separate visual presentation containing both gladiators and a visible crowd. (V2)
- **AC-14 — Authored arena art:** The playable arena uses textured sand, blood stains, weapon marks, illustrated colosseum architecture, and crowd seating; it is not a flat colored field. (A1, A3)
- **AC-15 — Themed UI:** Menus and HUD use coherent stone, iron, scroll/tablet, and coin artwork and styled controls, with no reliance on unstyled default Godot widgets as the primary presentation. (A1, A4)
- **AC-16 — Animation and atmosphere:** A fight visibly includes attack and reaction animation, crowd reactions, blood or sparks, and ambient torch flicker or dust; training includes visible movement. (A5)
- **AC-17 — State safety:** Invalid or repeated inputs cannot create duplicate transactions or selections, and season state remains consistent across management, combat, results, and next-week transitions.
