# Overview

Ivory Beats is a complete 2D vertical rhythm-reaction arcade micro-game for Godot 4. It uses a polished modernist black-and-white presentation with neon feedback accents. During play, a deterministic sequence of dark target tiles descends through four lanes toward a visible strike line. The player must press or click the lane containing the current lowest target; one wrong input or one escaped target ends applicable runs immediately.

The complete in-application flow is: title and mode selection, mode-specific ready state, active gameplay, run results, then retry or return to title. No transition may require relaunching the executable. Personal bests persist between launches and give the player a reason to repeat short runs in multiple modes.

## Game Purpose

The game must create a fast, readable test of reaction speed, lane recognition, and rhythmic accuracy. It must begin at an approachable pace, communicate every hit and error immediately, and build pressure through mode-specific goals such as clearing a target count quickly, surviving an accelerating stream, or maximizing hits before a countdown expires.

# Functional Requirements

## 1. Application and Screen Flow

- The Godot 4 project must launch successfully as a playable game and must not emit fatal startup errors.
- The initial title/mode-select screen must show the name **Ivory Beats**, all selectable modes, and the saved personal best associated with each mode.
- Selecting a mode must open that mode's ready state on the four-lane board.
- The results screen must provide both **Retry** and **Return to Title** actions. Retry must reset all run-specific state and return to the selected mode's ready state without restarting the application. Return to Title must restore the title/mode-select screen.
- Screen transitions must preserve a coherent visual hierarchy and must not expose debug controls or placeholder output.

## 2. Game Modes

The mode-select screen must expose three modes with distinct rules and live HUD information:

- **Target Race:** The player races to clear a fixed, visibly stated number of target tiles. The HUD must show cleared tiles versus the target and elapsed time. Clearing the target completes the run and shows results; the result score must represent performance consistently, with better completion performance able to beat the saved best.
- **Acceleration/Endless:** The player survives for as many hits as possible. Scroll speed must increase after defined groups of successful hits, progressing from a visibly slow opening pace to a noticeably faster pace. The HUD must show score and a live speed level or equivalent speed indicator. A wrong input or escaped tile defeats the player.
- **Timed:** A visible countdown begins only when active play starts. Each successful hit increases the score. When the countdown reaches zero, input and board motion stop and the run completes normally with the final score; the timer expiring is not presented as a mistap. The final score is compared with the saved best.

At least the Target Race and Timed modes must have different end conditions, and mode selection must alter actual gameplay rather than only labels or colors.

## 3. Board, Targets, and Sequence Generation

- The gameplay board must contain exactly four clearly delineated vertical lanes and a styled, visible strike line/hit zone near the bottom.
- Target content must be organized into horizontal rows. Every generated row must contain exactly one dark target tile in exactly one of the four lanes; the other three lane positions in that row are empty.
- Lane assignments must vary across the generated sequence rather than remaining in one lane.
- Target generation must use a defined seed. Starting or retrying the same mode with the same seed must reproduce the same lane sequence, enabling identical-pattern replays.
- Before active play, enough frozen target rows must be visible to make the next required lane readable. During active play, rows must move downward toward the strike line.
- The current required target is the lowest active target on the board. It must be visually identifiable, and only the lane corresponding to that target is the correct lane input at that moment.
- On a successful hit, the required target is destroyed, the score or hit count increments exactly once, and the remaining stack advances downward toward the strike line. The destruction and stack movement must be animated rather than occurring as a hard single-frame disappearance and teleport.
- New rows must be supplied as needed so active modes can continue until their own completion or defeat condition is reached.

## 4. Input and Ready State

- Each lane must have a distinct keyboard binding, arranged left-to-right in the same order as the lanes, and the bindings must be visibly communicated on the ready screen or board.
- Mouse or touch-style pointer input must also be supported by clicking/tapping within a lane's board area.
- After mode selection and after retry, the board must be frozen and mode timers must be stopped. A visible pulsing prompt must invite the player to begin with a lane input.
- The first valid input is a press/click on the lane containing the current required target. That input must both register the first successful hit and transition the run to active play; scrolling, elapsed time, or countdown timing may begin only then.
- An input in any lane other than the current required target's lane, including a lane with no eligible target, is a wrong-lane input and must trigger immediate defeat while the run is active. Inputs outside all lane hit areas must not be interpreted as a lane hit.
- Once a run has ended, gameplay lane input must not change the board, score, or result.

## 5. Scoring, Timing, and Difficulty

- Every successfully destroyed target must visibly increase the current score or hit counter by one. No failed input may increase it.
- The active HUD must continuously show the current score, selected mode name, and that mode's live counter: target progress and elapsed time for Target Race, speed level for Acceleration/Endless, or remaining time for Timed.
- Score and counter updates must be visible on the same frame sequence as their triggering event and remain legible during rapid play.
- Speed changes in the accelerating mode must affect actual target movement and be large enough to be readily perceptible over one run.
- Run-specific score, timers, progress, speed, targets, input lock, and visual effects must reset to their initial values on retry.

## 6. Failure, Completion, and Results

- During active play, pressing/clicking the wrong lane must cause immediate defeat.
- If the current target passes the bottom boundary without being successfully hit, the run must cause immediate defeat.
- On defeat, board motion, timers, target generation, and gameplay scoring must lock. The fault must be emphasized by a multi-frame red/error flash on or around the faulted target/hit zone and a brief screen shake.
- On either defeat or normal mode completion, the grid must remain frozen behind a results panel that slides or fades into view.
- The results panel must state the selected mode, final score/performance result, prior or resulting personal best, and whether the run established a new record. It must distinguish a normal completion (such as timer expiry or target clearance) from a mistake-driven defeat.
- Results must not be limited to a generic game-over message.

## 7. Personal-Best Persistence

- Personal bests must be stored per mode in a save file in a Godot-appropriate persistent user-data location.
- The save file must be loaded when the application starts. If no valid save exists, the game must initialize usable default best values without preventing play.
- At the end of each run, its comparable result must be checked against the selected mode's saved best using that mode's stated performance direction. A new best must be written to persistent storage before leaving results.
- The mode-select screen and results panel must display the loaded or newly updated best. Relaunching the application must retain saved bests.

## 8. Visual Direction, UI, and Feedback

- All screens must use a coherent sleek modernist design: a crisp monochrome grid, dark authored target-tile art, light negative space, and restrained neon accents for action feedback.
- Targets must use visually authored sprite or illustrated treatment rather than plain flat rectangles. Their styling must include recognizable detail such as rounded silhouettes, texture, gradient, border/glow treatment, or a combination of these.
- The four lanes must use clean, consistent authored separators, and the strike line/hit zone must have a distinct styled marker. Targets, empty spaces, and the next required target must be distinguishable at a glance.
- Title, mode choices, best-score display, ready prompt, HUD, results panel, and buttons must use custom themed presentation such as styled panels, borders, glow details, and a deliberate font treatment. Default-looking Godot controls and naked floating labels are not acceptable as the final presentation.
- A successful hit must produce a neon multi-frame vaporization, particle splash, or flash located at the destroyed target. The score must update visibly with it.
- A wrong input or escaped tile must use red error feedback that is unmistakably different from the successful-hit accent. The locked defeat appearance must remain visually distinct from normal active play.
- The ready prompt must pulse. Stack advancement must animate. The results panel must slide or fade in. Screen changes must avoid abrupt, unstyled hard cuts.
- Title/mode-select, ready state, gameplay HUD, and results UI must be legible, framed, and non-overlapping. HUD elements must occupy stable regions and must not obscure targets, the strike line, or one another at the supported game window size.

# Acceptance Criteria

- **AC-01 — Build (BUILD):** Running `godot --headless --path /workspace/game --quit-after 5` exits with code 0 and reports no fatal errors.
- **AC-02 — Core input loop (M1):** In a visible four-lane game, pressing the bound key or clicking the lane of the lowest active target destroys it with an authored effect, increases score by one, and visibly animates the remaining stack downward.
- **AC-03 — Ready gate (M2):** Immediately after choosing a mode, targets are visible but frozen, the start prompt pulses, and no scrolling or mode timer advances before the first valid lane action. That action hits the first target and begins play.
- **AC-04 — Mistakes and escape (M3):** An active-run input in a lane other than the required lane immediately locks the board and opens results. Separately, allowing a target to cross the bottom boundary produces the same locked defeat flow.
- **AC-05 — Persistence and retry (M4):** A best set in one run is visible on results and mode select after returning to title, remains after closing and relaunching the game, and retry resets the selected mode to its ready state without relaunching.
- **AC-06 — Complete loop (M5):** A player can navigate title/mode select → ready → gameplay → results → retry → ready, and can also return from results to title, with functional input at every appropriate stage.
- **AC-07 — Distinct modes (D1):** Target Race, Acceleration/Endless, and Timed are selectable and exhibit their specified distinct end conditions, counters, progression, and visually authored mode presentation.
- **AC-08 — Speed ramp (D2):** During an Acceleration/Endless run with repeated successful hits, both the live speed indication and actual target movement advance from the slow initial rate to a plainly faster rate.
- **AC-09 — Deterministic rows (D3):** Inspection of a run confirms exactly one dark target in every row and variation among lanes. Two starts of the same mode using the same seed produce the identical lane order.
- **AC-10 — Timed completion (D4):** In Timed mode, the visible timer starts after the first valid action, counts down live, and at zero freezes gameplay and opens results showing the final score and saved-best comparison.
- **AC-11 — Results detail (D5):** A results panel identifies the mode, final score/performance, personal best, and new-record status, and offers working Retry and Return to Title actions.
- **AC-12 — Board readability (V1):** A gameplay view clearly shows four separated lanes, distinct styled target art, a styled strike line/hit zone, and an immediately recognizable lowest required target.
- **AC-13 — HUD readability (V2):** Throughout each active mode, current score, mode name, and the correct live mode-specific counter update in stable, unobstructed HUD regions.
- **AC-14 — Action feedback (V3):** Successful hits show localized neon multi-frame destruction and a score update; failures show distinct red multi-frame feedback and screen shake; the subsequent locked state is visibly different from play.
- **AC-15 — Screen composition (V4):** Title/mode select, ready, gameplay, and results are all legible and framed at the supported window size, with no clipped controls or overlap among UI and gameplay-critical content.
- **AC-16 — Coherent art direction (A1):** Screenshots across the full loop share an intentional monochrome modernist grid-and-UI style with neon used consistently for feedback and no default/debug presentation.
- **AC-17 — Board art (A2):** Tiles use authored sprite/illustrated detail, lane dividers are clean and consistent, and the strike-zone marker is styled; the board is not composed solely of raw solid-color geometry.
- **AC-18 — Themed UI (A3):** Every required menu, prompt, counter, panel, and button uses the same custom font/panel/border/glow language and does not appear as an unstyled default Godot control.
- **AC-19 — Motion polish (A4):** Observation confirms multi-frame hit particles/flash, animated stack movement, a pulsing ready prompt, multi-frame miss feedback, and a sliding or fading results entrance rather than hard cuts.
