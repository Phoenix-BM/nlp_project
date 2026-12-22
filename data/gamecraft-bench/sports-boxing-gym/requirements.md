# Overview

Sports Boxing Gym is a polished, self-contained Godot 4 boxing micro-game. The player advances through a career by training before bouts, studying increasingly difficult opponents, and winning multi-round fights through timing, pattern recognition, defensive choices, counters, combo execution, and stamina management.

The game shall provide one uninterrupted application flow: title screen → career menu → training → fight → win or loss result → career progression or retry. Every screen and gameplay system shall be reachable without restarting the application.

## Game Purpose

The game shall deliver the fantasy of a boxer rising through the ranks by mastering “the sweet science.” Success shall depend on recognizing visible attack tells and choosing the correct response rather than relying only on repeated attacks. Stamina shall create pacing pressure because punches and dodges consume energy, while low energy makes offense slower and defense less effective. Training shall provide meaningful preparation by improving the boxer’s power, speed, or stamina.

# Functional Requirements

## 1. Application and Screen Flow

- **FR-1.1 — Launch:** The deliverable shall be a Godot 4 project located at `/workspace/game/` and shall launch without fatal errors using `godot --headless --path /workspace/game --quit-after 5`.
- **FR-1.2 — Title screen:** Launching the game shall show a title screen before any gameplay. It shall display the name “Sports Boxing Gym” in bold block-style lettering, a boxing ring under spotlights or a comparably illustrated boxing/gym background, and an interactive Play control styled as a boxing bell.
- **FR-1.3 — Start transition:** Activating Play shall use a brief visible fade and open the career menu.
- **FR-1.4 — Career loop:** The player shall be able to move from the career menu into training, from training into the scheduled fight, from the fight into a win or loss result, and from the result back into the appropriate career state without restarting the application.
- **FR-1.5 — Result handling:** A win shall advance the player’s career rank and schedule the next, harder opponent. A loss shall not advance rank and shall offer a functional route to retry or return to the career menu.
- **FR-1.6 — Championship:** Defeating the final scheduled opponent shall present a championship victory outcome and a functional route back to the career menu or title screen.
- **FR-1.7 — Scene presentation:** All screen changes shall use brief fades rather than hard cuts. Controls shall give visible feedback when hovered, focused, or activated.

## 2. Career Menu and Progression

- **FR-2.1 — Career information:** The career menu shall display the player boxer’s current rank and current power, speed, and stamina stats.
- **FR-2.2 — Fight card:** The career menu shall show the next bout in a fight-card presentation containing the opponent’s name, unique silhouette or portrait, and win–loss record.
- **FR-2.3 — Opponent roster:** Career mode shall contain at least four opponents encountered in a fixed or clearly communicated progression of increasing difficulty.
- **FR-2.4 — Opponent identity:** Every opponent shall have a unique name, record, recognizable sprite or illustrated appearance, and a distinct set of attack behavior. A palette swap alone shall not be treated as a unique sprite.
- **FR-2.5 — Increasing difficulty:** Later opponents shall be harder through faster telegraphs, shorter response time, and/or more varied attack sequences and combos. Opponents shall not all share identical patterns.
- **FR-2.6 — Defensive mastery:** The progression through the final championship bout shall require use of all three defensive responses: dodge high, dodge low, and block.
- **FR-2.7 — Persistence:** Rank advancement and stat gains earned from training shall persist across screen transitions and subsequent bouts during the active career session.

## 3. Training

- **FR-3.1 — Availability:** Before each scheduled fight, the career menu shall provide access to training activities and identify which boxer stat each activity can improve.
- **FR-3.2 — Activity set:** The game shall implement three mechanically distinct activities: heavy bag, speed bag, and jump rope. At minimum, two shall be playable before any given fight; all implemented activities shall be reachable during the career.
- **FR-3.3 — Heavy bag:** Heavy-bag training shall present timed punch or combo prompts. Correct inputs inside their timing windows shall build a score and improve the boxer’s power stat on completion.
- **FR-3.4 — Speed bag:** Speed-bag training shall require rhythmic repeated inputs aligned with visible timing cues. Accurate inputs shall build a score and improve the boxer’s speed stat on completion.
- **FR-3.5 — Jump rope:** Jump-rope training shall present a visible input pattern to match in sequence. Correctly matched patterns shall build a score and improve the boxer’s stamina stat on completion.
- **FR-3.6 — Training feedback:** Each activity shall show its controls, current prompt or timing cue, performance feedback for successful and missed inputs, and a completion result stating the affected stat and amount gained.
- **FR-3.7 — Stat effect:** Completing a training activity shall cause a nonzero, visible increase to its associated stat, and that increase shall affect the subsequent fight: power increases punch damage, speed reduces punch execution/recovery time, and stamina increases maximum stamina and/or stamina recovery capacity.
- **FR-3.8 — Completion flow:** Training shall have a defined completion condition and shall return the player to the pre-fight flow with the earned improvement retained. Training animation and feedback shall use multi-frame animation or tweening rather than single-frame state changes.

## 4. Fight Presentation and HUD

- **FR-4.1 — View:** Fights shall use a side view with the player boxer and opponent simultaneously visible in a recognizable boxing ring.
- **FR-4.2 — Environment:** The ring, ropes, floor, gym or crowd backdrop, and spotlighting shall use illustrated or textured surfaces in a coherent warm gym palette with spotlight highlights. The environment shall not be a plain solid fill.
- **FR-4.3 — Fighters:** Both fighters shall be recognizable illustrated sprites with distinct stances and poses for idle, punches, defense, being hit, and knockdown. Fighters shall not be represented by unadorned geometric primitives.
- **FR-4.4 — HUD:** The fight HUD shall continuously show player health, opponent health, player stamina, the current round, and combo/counter information when active. These elements shall use boxing-themed frames, typography, colors, and icons rather than default Godot widget styling.
- **FR-4.5 — Readability:** Health, stamina, active telegraphs, timing outcomes, and round state shall remain legible against the fight background and shall not obscure the fighters’ key poses.

## 5. Opponent Attacks and Defense

- **FR-5.1 — Telegraph phase:** Every opponent attack shall enter a visible telegraph phase before its damaging strike. Opponents shall use recognizable tells including shoulder dips, foot shifts, and glove pull-backs; different attack patterns shall vary the tell and timing.
- **FR-5.2 — Response mapping:** Each telegraphed attack shall have a defined correct defensive response chosen from dodge high, dodge low, or block. The game shall provide separate player inputs for these responses and make the available controls discoverable.
- **FR-5.3 — Correct response:** A correctly timed and correctly selected defense shall visibly animate the player’s dodge or block and shall prevent the normal attack damage. A successful block may reduce rather than fully negate damage where specified by the attack and stamina rules.
- **FR-5.4 — Incorrect response:** A wrong response, missed timing window, or no response shall cause the attack to hit. The hit shall reduce player health and produce visible impact feedback such as recoil, flash, particles, or camera motion.
- **FR-5.5 — Defensive distinction:** High and low dodges shall have visibly different movement or poses. Blocking shall have its own guard pose and impact response.
- **FR-5.6 — No untelegraphed damage:** An opponent’s normal attacks shall not damage the player before their telegraph and response opportunity have occurred.

## 6. Player Punches and Combos

- **FR-6.1 — Punch inputs:** The player shall have separate documented inputs for jab, hook, and uppercut.
- **FR-6.2 — Punch roles:** The jab shall be the fastest and weakest punch with the lowest stamina cost; the hook shall have medium speed, damage, and cost; the uppercut shall be the slowest and most powerful punch with the highest stamina cost.
- **FR-6.3 — Punch distinction:** Jab, hook, and uppercut shall each use a visibly distinct multi-frame sprite animation or tweened motion with distinct wind-up, strike path, and recovery timing.
- **FR-6.4 — Hit resolution:** A punch that connects shall reduce opponent health according to punch power and the player’s power stat and shall produce visible hit feedback. A punch outside valid range/timing or avoided by the opponent shall not deal damage.
- **FR-6.5 — Combos:** The game shall recognize defined sequences containing multiple punch types when entered within a limited continuation window.
- **FR-6.6 — Combo reward:** Completing a recognized combo shall apply bonus damage beyond the sum of equivalent isolated punches and shall display a visible combo name, count, or multiplier. Breaking the sequence or exceeding its continuation window shall reset the combo state.

## 7. Stamina and Health

- **FR-7.1 — Stamina costs:** Every jab, hook, uppercut, dodge-high action, and dodge-low action shall consume stamina. Costs shall reflect the relative punch roles in FR-6.2.
- **FR-7.2 — Visible updates:** The always-visible stamina bar shall animate as stamina changes. It shall change to a clearly different warning color when stamina enters its low range.
- **FR-7.3 — Bounds:** Stamina and health shall be clamped between zero and their current maximum values. An action shall never increase stamina unless it is part of an explicitly presented recovery effect.
- **FR-7.4 — Low-stamina offense:** While stamina is in the displayed low range, player punch wind-up and/or recovery shall become visibly slower than at normal stamina.
- **FR-7.5 — Low-stamina defense:** While stamina is in the displayed low range, blocks shall absorb less damage, causing more health loss than the same blocked attack at normal stamina.
- **FR-7.6 — Exhaustion:** If the player lacks the stamina required for an action, the game shall either reject the action with visible exhausted feedback or execute a clearly weakened version; it shall not allow unlimited full-strength actions at zero stamina.
- **FR-7.7 — Health consequence:** Reaching zero health shall end the bout in a visible knockdown/defeat sequence. The opponent reaching zero health shall end the bout in a visible knockdown/victory sequence.

## 8. Counter-Attack System

- **FR-8.1 — Precision dodge:** A dodge shall qualify as a precision dodge only when the correct high/low dodge begins during a short interval immediately before the opponent strike connects. Dodging earlier within the broader defense window may avoid damage but shall not grant a counter.
- **FR-8.2 — Counter window:** A precision dodge shall open a brief, visibly indicated counter window for exactly the player’s next punch. The window shall expire if the player does not punch in time.
- **FR-8.3 — Counter reward:** A punch landed during the counter window shall deal bonus damage compared with the same normal punch and consume the counter opportunity.
- **FR-8.4 — Counter feedback:** Opening the counter window and landing the counter shall produce distinctive visual feedback separate from ordinary dodge and hit effects, such as a brief highlight, time accent, “COUNTER” callout, or unique impact effect.
- **FR-8.5 — Skill requirement:** Ordinary early dodges, blocks, incorrect dodges, and late inputs shall never open the counter window; therefore, not every successful defense shall qualify as a counter.

## 9. Rounds and Bout Resolution

- **FR-9.1 — Bout length:** Every scheduled bout shall support at least three rounds and shall display the current round throughout active fighting.
- **FR-9.2 — Round transition:** The start and end of each round shall be signaled by a bell and a visible animated round announcement.
- **FR-9.3 — Rest period:** Non-final rounds shall be separated by a timed rest period during which attacks are disabled and the player can see the transition to the next round.
- **FR-9.4 — Carryover:** Player and opponent health shall carry forward unchanged except for explicitly shown recovery effects; health shall never fully reset between rounds. Stamina shall also carry forward, then partially recover during the rest period without automatically returning to full.
- **FR-9.5 — Decision:** A knockout ends the bout immediately. If both fighters remain standing after the final round, the game shall resolve a winner from their remaining health and/or clearly displayed fight performance, using the same rule for every bout.
- **FR-9.6 — Control lock:** Punch and defense input shall not cause combat actions during round announcements, rest periods, knockdown sequences, or result screens.

## 10. Animation, Audio, and Visual Feedback

- **FR-10.1 — Animation continuity:** Punches, dodges, blocks, hit reactions, stamina changes, round transitions, training actions, and knockdowns shall each animate over multiple frames or through smooth tweening; none shall snap from start to finish in one frame.
- **FR-10.2 — Combat cues:** Telegraphs shall be visually distinguishable from idle motion, and successful defense, failed defense, combo completion, and counter hits shall each have distinguishable feedback.
- **FR-10.3 — Bell cues:** A boxing bell sound shall accompany round starts and endings. Punch impacts, blocks, misses, and training successes or errors shall use corresponding audible and/or strongly visible feedback.
- **FR-10.4 — Art coherence:** Title, career, training, fight, and results presentation shall share a consistent illustrated visual language, warm gym tones, spotlight highlights, block-style headings, and boxing-themed panels. Unrelated photorealistic assets, clashing neon styles, and obvious placeholder art shall not appear.

# Acceptance Criteria

- **AC-1 (BUILD; FR-1.1):** Running `godot --headless --path /workspace/game --quit-after 5` exits with code 0 and reports no fatal errors.
- **AC-2 (A1; FR-1.2–FR-1.3):** The initial screen is a styled title screen with the game name, a non-default boxing/gym scene, and a functional bell-styled Play control that fades to the career menu.
- **AC-3 (V2; FR-1.4–FR-1.6, FR-2.7):** In one application session, a tester can traverse title, career, training, fight, result, and continued career progression; a win advances rank and exposes a harder opponent, while a loss offers a usable continuation route.
- **AC-4 (D1; FR-2.2–FR-2.6):** The career contains at least four named opponents with unique records and recognizable appearances. Fight cards identify the next opponent, and observation confirms differences in tell speed, tell types, and/or attack combinations as difficulty rises.
- **AC-5 (D2; FR-3.1–FR-3.8):** Heavy bag, speed bag, and jump rope are mechanically distinguishable and reachable during the career, with at least two available before a fight. Completing each produces visible performance feedback and a persistent, nonzero improvement to its associated stat that affects the next fight.
- **AC-6 (M1; FR-5.1–FR-5.6):** Before every normal opponent strike, the tester can observe a shoulder, foot, or glove tell and attempt one of three distinct defenses. Correct responses avoid or mitigate damage with visible animation; incorrect responses reduce health with visible impact.
- **AC-7 (M2; FR-6.1–FR-6.6):** Separate inputs produce visibly and temporally distinct jabs, hooks, and uppercuts with different damage and stamina costs. Executing a defined sequence within its timing limit displays a combo indicator and causes bonus damage.
- **AC-8 (M3; FR-7.1–FR-7.6, FR-9.4):** The visible stamina bar decreases after every punch and dodge, changes warning color when low, and stays within bounds. Low stamina visibly slows punching and causes a blocked equivalent attack to inflict more damage. A rest partially, but not fully, restores stamina.
- **AC-9 (D4; FR-8.1–FR-8.5):** A last-moment correct dodge opens a short, visible counter window; the next punch within it has a special effect and deals more damage. An early successful dodge avoids damage without opening that window, and blocks, incorrect inputs, and late inputs do not grant counters.
- **AC-10 (D3; FR-9.1–FR-9.6):** A non-knockout bout proceeds through at least three indicated rounds with bell cues and rest periods. Health remains carried over and stamina only partially recovers. Combat controls are inactive between rounds, and the final round produces a deterministic result.
- **AC-11 (V1; FR-4.4, FR-5 through FR-9):** During a complete bout, the tester can observe the connected loop of reading a tell, selecting a defense, earning or missing a counter, throwing distinct punches and combos, managing changing stamina, surviving round transitions, and reaching a win or loss. Each step creates a visible state change.
- **AC-12 (A2–A3; FR-4.1–FR-4.5, FR-10.4):** Screens use one coherent warm, spotlighted boxing-gym art direction. The ring has illustrated/textured surfaces, fighters are recognizable sprites with action poses, and HUD panels are themed rather than default Godot controls or placeholder shapes.
- **AC-13 (A4; FR-1.7, FR-3.8, FR-6.3, FR-7.2, FR-9.2, FR-10.1):** Visual inspection confirms smooth multi-frame or tweened motion for punches, dodges, impacts, stamina changes, round transitions, training actions, and knockdowns, plus fades for scene changes; none of these moments is an instantaneous snap or hard cut.
- **AC-14 (Outcome integrity; FR-7.7, FR-9.5):** Reducing either fighter to zero health triggers the correct animated knockdown and result, while completing the final round without a knockout applies the stated decision rule and returns to the career flow without contradictory states.
