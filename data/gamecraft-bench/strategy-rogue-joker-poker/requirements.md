# Overview

Rogue Joker Poker is a compact, single-player poker-hand roguelite score-chaser built in Godot 4. A run consists of a connected sequence of increasingly difficult blinds. In each blind, the player selects cards to score poker hands or discards cards to improve the hand, while spending limited hands and discards. Earned money and rewards are spent between non-final blinds on jokers, card or deck modifications, and upgrades that persist for the remainder of the run. The final challenge is a boss blind with a visible rule that changes normal hand evaluation or resource use.

The game shall be a complete, playable vertical slice rather than a disconnected demonstration. Normal startup shall lead to a title screen, and the entire title-to-result flow shall work without restarting the executable. The game shall run and remain readable at 1280x720.

The presentation shall use an original sleek, surreal casino-arcade identity: a felt-table setting, neon chip or coin motifs, animated playing cards, unusual illustrated joker portraits, compact rule text, and conspicuous score math. Title, table, HUD, cards, jokers, shop, boss, and result screens shall share a coherent palette, typography, iconography, framing, and motion language. The game shall not reproduce a named commercial game's exact interface, art, wording, card names, or iconography. Primary game objects and major interface surfaces shall use authored visual assets such as illustrated or pixel-art backgrounds, card frames, portraits, icons, textures, and decorative frames; default Godot widgets, plain labels, flat untextured rectangles, and programmatic shapes shall not dominate the presentation.

## Game Purpose

The player's goal is to build and exploit a scoring engine of poker hands, original jokers, and persistent upgrades, reaching each blind's target before exhausting the available hands. The core decisions are which cards to select, which cards to discard, when to accept a weaker scoring hand, and how to play around joker effects and boss rules. A run ends in victory when the final target is reached and in defeat when no scoring hands remain while the current target has not been reached.

# Functional Requirements

## 1. Startup, Navigation, and Run Flow

- **FR-1.1 [V1, M5]** Normal startup shall display a styled title screen containing the name **Rogue Joker Poker**, a clearly actionable **Start Run** control, a themed casino or card-table background, and at least one visible joker- or deck-identity illustration.
- **FR-1.2 [M5]** Activating **Start Run** shall initialize a new run and proceed through a styled blind-introduction or round-setup state that identifies the current blind, target, reward, and any special rule before dealing the poker round.
- **FR-1.3 [M5]** The connected run flow shall be: title -> blind introduction/setup -> poker round -> scoring resolution -> shop/reward after a won non-final blind -> next blind introduction, or result screen after final victory or defeat. No transition shall require restarting the executable or using debug-only controls.
- **FR-1.4 [M5, V4]** Victory and defeat shall each open a styled, modal result screen that stops card input, resource consumption, scoring, and other underlying gameplay. Each result screen shall state the outcome and provide working **Retry** and **Return to Title** controls.
- **FR-1.5 [M5, V4]** **Retry** shall start a fresh run with initial run state, and **Return to Title** shall return to the normal title screen.

## 2. Cards, Deck, and Player Input

- **FR-2.1 [M1, A2]** The poker round shall display a hand of designed card objects. Every card shall visibly communicate rank and suit using rank typography, suit marks, and a card frame; red and black suits shall remain distinguishable without relying only on tiny text.
- **FR-2.2 [M1, V2, A2]** Activating a card shall toggle its selection. A selected card shall have an unmistakable persistent state, including a lift and at least one additional treatment such as glow, border, or tint. Deselecting it shall restore the normal state.
- **FR-2.3 [M1]** The player may select no more than five cards. Attempting to select a sixth card shall leave it unselected and provide immediate visible or audible rejection feedback.
- **FR-2.4 [M1]** A clearly labeled **Play Hand** or **Score Hand** control shall evaluate exactly the currently selected cards. It shall be disabled, or shall provide a clear no-selection response without consuming a hand, when no cards are selected.
- **FR-2.5 [M2]** A clearly labeled **Discard** control shall discard exactly the selected cards, reduce the remaining discard count by one action, and draw the same number of replacements from the run deck, subject to an active boss rule explicitly changing that behavior.
- **FR-2.6 [M2, V2]** A valid discard shall visibly alter hand composition and deck state: discarded cards shall animate out, replacement cards shall animate in, and the deck or draw-pile indicator shall update. Selection shall clear for removed cards.
- **FR-2.7 [M2]** Discard shall be unavailable when no discard actions remain. An attempt to discard no selected cards shall not spend a discard and shall produce a clear no-selection response.
- **FR-2.8 [M1, M2]** After a played hand resolves, played cards shall leave the hand and replacements shall be dealt so that the player can make the next decision, except when the blind ends immediately. The run deck shall govern which ranks, suits, and modified cards can subsequently be drawn.

## 3. Poker Evaluation and Scoring

- **FR-3.1 [M3, D1]** Rank and suit shall determine the selected hand's category. The implementation shall recognize and name at least: **High Card**, **Pair**, **Two Pair**, **Straight**, and **Flush**. It may additionally recognize Full House, Four of a Kind, Straight Flush, or other conventional poker categories, provided their precedence is deterministic.
- **FR-3.2 [D1]** Each recognized category shall have its own defined base-chip and base-multiplier values. At least four categories shall use observably different chip/multiplier combinations; category names alone shall not be the only difference.
- **FR-3.3 [M3]** Hand evaluation shall be deterministic. Matching ranks shall affect pair-based categories, sequential ranks shall affect straight-based categories, and matching suits shall affect flush-based categories. If a selection qualifies for multiple categories, the highest qualifying category in the game's displayed hand hierarchy shall be used.
- **FR-3.4 [M3]** Before adding the result to the blind score, the scoring presentation shall identify the detected category and display a readable calculation trail containing base chips, multiplier, each triggered modifier, and the final hand total. The total shall be computed from the displayed post-modifier chip and multiplier values, except for a modifier whose rule text explicitly defines a separate operation.
- **FR-3.5 [M3, V2, A4]** Scoring shall resolve in a visible sequence: hand identity and base values appear, relevant card contributions resolve, active jokers fire one at a time, final chips and multiplier settle, and the current score animates or counts upward by the hand total toward the target. The calculation shall remain readable long enough to associate each step with its cause.
- **FR-3.6 [M3]** Playing a valid selected hand shall consume one remaining hand whether or not it reaches the target. Card selection and score controls shall be locked while a scoring sequence is resolving to prevent duplicate submissions.
- **FR-3.7 [M3, M4]** If the animated score reaches or exceeds the target, the blind shall be won after the scoring sequence completes. Excess score is allowed; the HUD shall show the achieved value rather than clamping it to the target.

## 4. Jokers and Persistent Modifiers

- **FR-4.1 [D2, A2]** The run shall support an always-visible active-joker row during poker rounds. Each active joker shall be a designed object with an original name, visually distinct portrait or icon, and concise readable rule text available directly on the object or through a compact tooltip/detail treatment.
- **FR-4.2 [D2]** At least three original active jokers shall be obtainable or present during a run, and at least three shall affect scoring in mechanically distinct ways. The set shall include distinct effect classes such as flat chips, multiplier modification, and a conditional bonus based on suit, rank pattern, hand type, discard history, hand size, or money.
- **FR-4.3 [D2]** Joker effects shall derive from their displayed rule text and shall persist between blinds while the joker remains owned. Jokers shall not be merely decorative, and mechanically different jokers shall not resolve to the same generic bonus.
- **FR-4.4 [D6, V2, A4]** During scoring, every triggered joker shall highlight or animate in row order. Beside or over that joker, the game shall show its individual numerical or state contribution, such as `+20 chips`, `+2 multiplier`, or `+$1`.
- **FR-4.5 [D6]** The scoring trail shall list joker contributions in the same resolution order used by the calculation, making the transition from base values to final chips, multiplier, money, and total reproducible from the visible information. Non-triggered conditional jokers shall not falsely display a contribution.
- **FR-4.6 [D5]** If a boss reverses, disables, or otherwise changes a joker, the affected joker shall display a distinct disabled/reversed state and the scoring trail shall apply the announced boss behavior rather than its normal rule.

## 5. Round HUD and Resource State

- **FR-5.1 [M4, V3]** Throughout player-controlled poker play, a permanent HUD shall display: blind name/type, current ante or blind number, current score, target score, hands remaining, discards remaining, money or reward currency, current detected or last-scored hand-type label, chip value, multiplier value, and the active-joker row.
- **FR-5.2 [M4, V3]** Current score and target shall be visually paired and continuously readable so the remaining gap is evident. Hands and discards shall update immediately when spent. Money shall update when earned or spent.
- **FR-5.3 [V3]** At 1280x720, all critical HUD values, the joker row, action controls, and the full playable hand shall fit simultaneously without overlap, clipping, scrolling, hovering, or cards covering required information.
- **FR-5.4 [A3]** HUD panels and counters shall use themed frames, iconography, chip/coin motifs, and styled numeric typography consistent with the table. Primary controls and panels shall not appear as unstyled engine defaults.

## 6. Blinds, Escalation, and Boss Rules

- **FR-6.1 [D4]** A run shall contain at least three observable difficulty steps, including small, big, and boss/final blind types. Later blinds shall have higher target scores than earlier blinds.
- **FR-6.2 [D4]** Each blind introduction and the in-round HUD shall identify the current challenge. The progression interface shall also show the next challenge, unless the current blind is final, and shall show the reward for winning the current blind.
- **FR-6.3 [D4]** Blind progression, earned money, owned jokers, purchased card/deck changes, and upgrades shall persist through the connected run. Starting a new run shall reset them to their defined initial state.
- **FR-6.4 [D5]** The boss/final blind shall have at least one implemented special rule beyond an increased target. The rule shall materially alter hand choice, card availability, joker evaluation, or discard cost—for example a disabled suit, discard tax, hand-size cap, odd-rank rule, or reversed joker.
- **FR-6.5 [D5]** The exact boss rule and its consequence shall be prominently shown on the boss introduction and remain visible in the poker-round HUD. Any affected cards, controls, counters, or jokers shall show a corresponding visual state, and the announced rule shall have observable gameplay and scoring effects.

## 7. Shop, Rewards, and Upgrades

- **FR-7.1 [D3, M5]** Winning a non-final blind shall lead to a styled shop or reward screen before the next blind. It shall show current money and at least three simultaneous purchasable or selectable choices.
- **FR-7.2 [D3]** Every such offer set shall contain at least one joker and at least one deck/card modification; the third choice may be another joker, deck/card modification, or persistent upgrade. Each offer shall have a distinct authored icon or illustration, name, concise effect description, and cost or explicit selection condition.
- **FR-7.3 [D3]** A purchase shall validate affordability, subtract the displayed cost exactly once, provide a multi-frame confirmation effect, mark or remove the purchased offer, and prevent duplicate purchase unless explicitly sold as repeatable.
- **FR-7.4 [D3]** Purchased joker effects shall visibly update the active-joker roster. Purchased deck/card modifications shall alter deck composition or create a visible enhancement on affected cards and shall change later draws or scoring as described. Persistent upgrades shall update the stated resource limit or scoring rule. All purchased effects shall survive transition into later blinds.
- **FR-7.5 [D3, M5]** The shop shall provide a clearly labeled control to continue to the next blind. Unaffordable choices shall be visibly disabled and shall neither change money nor gameplay state when activated.

## 8. Round Completion and Boundary Conditions

- **FR-8.1 [M5]** When the target is reached, the game shall stop accepting further hand/discard actions, grant the displayed blind reward once, and transition to the shop/reward screen or, for the final blind, victory.
- **FR-8.2 [M5]** When a scoring sequence ends below target with zero hands remaining, the game shall stop accepting hand/discard actions and transition to defeat. Remaining discards shall not prevent defeat because only scoring hands can reach the target.
- **FR-8.3 [M2, M3]** During card, discard, draw, blind-transition, purchase, and scoring animations, conflicting controls shall be temporarily locked so cards, resources, purchases, and rewards cannot be consumed twice.
- **FR-8.4 [M2]** The deck system shall handle depletion deterministically, such as by reshuffling an eligible discard pile when the draw pile lacks enough cards. It shall never leave unresolved empty card slots during an active round unless a prominently displayed boss rule deliberately reduces hand size.

## 9. Visual Feedback, Audio-Visual Polish, and Accessibility of State

- **FR-9.1 [V2, A4]** Card selection, deselection, discard, replacement draw, scoring increments, joker triggers, shop purchases, blind transitions, and result presentation shall use smooth multi-frame animation, tweening, particles, or comparable effects. Motion shall establish cause and effect and shall not obscure rank, suit, counters, or score math.
- **FR-9.2 [V2]** Selection feedback shall occur immediately; discarded and drawn cards shall travel in different directions or use otherwise distinct transitions; chip and multiplier updates shall appear in calculation order rather than snapping simultaneously to the final total.
- **FR-9.3 [A1, A2, A3]** Cards, jokers, table, shop offers, HUD panels, boss-rule treatment, and results shall use distinct authored assets appropriate to their function while retaining the same visual identity. Content variants shall not be communicated solely through label changes or color swaps.
- **FR-9.4 [A2]** Disabled cards, reversed or disabled jokers, unavailable actions, selected cards, and unaffordable shop offers shall each have a clear visual state distinct from both normal and hover states.
- **FR-9.5 [A4]** Screen transitions shall use themed fades, wipes, table movements, or comparable treatments; victory and defeat shall enter with outcome-specific effects rather than an abrupt debug popup.

# Acceptance Criteria

- **AC-1 — Build and startup [BUILD, V1]:** Running `godot --headless --path /workspace/game --quit-after 5` exits with code 0 and no fatal errors. Normal visual startup shows the styled title, exact game name, Start Run control, themed background, and a joker/deck identity asset.
- **AC-2 — Card interaction [M1, V2, A2]:** In a poker round, every card visibly shows rank and suit. The evaluator can toggle selection, distinguish selected cards at a glance, select at most five, and score exactly those cards through the Play/Score control. Selection uses authored card visuals and multi-frame feedback.
- **AC-3 — Discard and draw [M2, V2]:** Selecting cards and activating Discard reduces the discard counter by one, animates the selected cards out, draws visibly different replacements, updates deck state, and animates replacements in. Empty-selection or zero-resource attempts consume nothing.
- **AC-4 — Poker scoring [M3, D1]:** Across playable hands or deterministic demo scenarios, at least four named poker categories can be observed with different base-chip/multiplier combinations. Rank sequences, matching ranks, and matching suits affect evaluation. Every scored hand shows category, base chips, multiplier, ordered modifier steps, final hand total, and an animated increase of current score.
- **AC-5 — Persistent round HUD [M4, V3]:** At 1280x720, blind name, ante/blind number, current/target score, hands, discards, money/reward, hand type, chips, multiplier, joker row, cards, and action controls are simultaneously legible with no overlap, clipping, hover requirement, or scrolling.
- **AC-6 — Connected run [M5]:** Without restarting, the evaluator can navigate title -> blind setup -> round -> scoring -> shop after a non-final win -> later blind -> styled victory, or exhaust hands below target -> styled defeat. Both result types halt play and have functioning Retry and Return to Title controls.
- **AC-7 — Joker depth [D2, D6]:** At least three original, visually distinct jokers with names, portraits/icons, and readable rules are active or obtainable. At least three use observably different scoring logic. On relevant hands, each triggered joker highlights in sequence and states its individual numerical or state contribution in the score trail.
- **AC-8 — Shop persistence [D3]:** After a non-final win, a styled shop/reward screen presents at least three distinct choices, including a joker and a deck/card modification. A valid purchase changes money and the corresponding roster, deck/card appearance/composition, or upgrade state; that change remains visible and functional in the next round.
- **AC-9 — Escalation [D4]:** At least three blind difficulty steps are observable, with increasing targets, displayed rewards, current progression, and a visible next-challenge indicator. Owned upgrades and run resources persist between these steps.
- **AC-10 — Boss behavior [D5]:** The final/boss blind announces a special rule before play and keeps it visible during play. Performing the affected action or scoring an affected hand demonstrates that the rule changes gameplay; the boss is not merely a higher numeric target.
- **AC-11 — Outcomes [V4]:** Reaching the final target produces a themed victory panel; exhausting hands below a target produces a themed defeat panel. Gameplay is inert behind both, outcome messaging is unambiguous, and both navigation controls work.
- **AC-12 — Coherent authored presentation [A1, A2, A3]:** Title, table, cards, jokers, HUD, shop, boss, and results share an original palette, typography, iconography, and casino-arcade framing. Cards and jokers are designed illustrated objects, numeric counters are styled, and no primary screen is dominated by default widgets, raw geometry, flat fills, or copied commercial-game presentation.
- **AC-13 — Motion and causality [A4]:** A complete run visibly demonstrates multi-frame feedback for card selection, discard and draw, score counting, sequential joker triggers, shop purchase, blind transition, and result entry. Controls remain protected against duplicate activation during these sequences, and motion makes the changed state clear.
