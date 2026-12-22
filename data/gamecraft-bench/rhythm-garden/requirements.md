# Overview

Rhythm Garden shall be a complete, playable Godot 4 micro-game in which a musical gardener restores a whimsical garden by mastering rhythm challenges. A title screen leads to an illustrated garden hub containing eight themed minigame plots. Stars earned for timing accuracy unlock later plots and visibly transform the garden. Completing all eight minigames unlocks a climactic Remix stage, and a gallery records the player's overall achievement.

The complete player loop shall be: Title Screen → Garden Hub → select an unlocked plot → play its minigame → receive a score and 1–3 stars → return to the updated hub → unlock further plots → complete all eight minigames → play the Final Remix → view accumulated results and the reward gallery. Every part of this loop shall be reachable in one running session without restarting the game.

## Game Purpose

The game shall teach and test multiple rhythmic skills through short, visually distinct garden activities. Player input shall make the world respond musically and visually: accurate play produces lively effects and blooming growth, while missed beats produce immediate negative feedback. The intended experience is readable and approachable but rewards rhythmic precision, culminating in a performance that combines previously learned mechanics.

# Functional Requirements

## 1. Runtime and Game Flow

- **FR-1.1** The deliverable shall be a Godot 4 project located at `/workspace/game/` and shall launch without fatal errors using `godot --headless --path /workspace/game --quit-after 5`.
- **FR-1.2** The initial interactive screen shall be the Title Screen, not the hub or a minigame.
- **FR-1.3** All screen changes, including Title Screen to hub, hub to minigame, minigame to results, results to hub, gallery navigation, and entry into the Remix, shall use a visible multi-frame fade, slide, or equivalent animated transition rather than a hard cut.
- **FR-1.4** Completing or exiting a results presentation shall return the player to the Garden Hub while retaining earned stars, best scores, completion states, unlock states, and garden-growth progress for the current run.

## 2. Title Screen

- **FR-2.1** The Title Screen shall display the name “Rhythm Garden” in a playful hand-drawn or comparably whimsical custom-styled font.
- **FR-2.2** Its background shall be an authored pastel garden illustration or textured garden scene, with flowers that continuously sway to a gentle beat.
- **FR-2.3** It shall include an interactive Play control visually shaped or illustrated as a watering can. Activating it shall transition to the Garden Hub.
- **FR-2.4** The screen shall not use the default Godot grey background, a plain solid-color background, default widgets, or unthemed placeholder geometry as its presentation.

## 3. Garden Hub and Progression

- **FR-3.1** The Garden Hub shall be a clickable illustrated overworld map with textured garden terrain and a distinct garden plot for each of the eight minigames, plus a visually distinct Final Remix destination.
- **FR-3.2** Each plot's authored imagery shall reflect that minigame's activity; plot identity shall not rely on a text label or color swap alone.
- **FR-3.3** Each plot shall visibly and unambiguously communicate one of these states:
  - available but not completed;
  - locked, represented by a wilted, greyed, or equivalently dormant bud treatment;
  - completed, represented by blooming growth and the best 1–3-star rating earned.
- **FR-3.4** Clicking an available plot shall enter its associated minigame. Clicking a locked plot shall not enter gameplay and shall show the explicit star requirement needed to unlock it.
- **FR-3.5** Later minigames shall unlock at predefined, clearly displayed total-star thresholds. Thresholds shall be reachable using stars obtainable from the currently available games and shall be applied consistently.
- **FR-3.6** Replaying a minigame may improve its stored result. The hub and gallery shall retain the best star rating and best score achieved for that minigame; a lower replay result shall not overwrite a higher result.
- **FR-3.7** Total stars shall equal the sum of the stored best star ratings for the eight regular minigames and shall drive star-gated unlocks.
- **FR-3.8** Garden appearance shall grow at multiple defined progression milestones. Each milestone shall animate in visible changes such as additional flowers, butterflies, decorations, and/or richer garden coloration. The current hub appearance shall therefore communicate overall progress, not merely individual plot completion.
- **FR-3.9** Hub navigation and plot-state changes shall use smooth multi-frame animation; growth and unlock changes shall not snap into place in one frame.

## 4. Shared Minigame Rules and Feedback

- **FR-4.1** Every minigame shall synchronize its input targets to an audible beat and a clearly visible animated timing cue. The cue shall identify the intended input moment precisely enough that the player can anticipate rather than merely react to it.
- **FR-4.2** Every scored input shall be compared with the intended beat time and graded **Perfect**, **Good**, or **Miss** using predefined timing windows. The Perfect window shall be narrower than the Good window; input outside the Good window, or failure to supply required input, shall be a Miss.
- **FR-4.3** The timing-window values and star thresholds shall be deterministic and consistent within each minigame so equivalent timing produces equivalent grades.
- **FR-4.4** The grade shall be communicated on the same rendered frame as evaluation or on the immediately following frame, using visibly distinct themed feedback:
  - Perfect: the “Perfect” grade plus a celebratory particle burst;
  - Good: the “Good” grade plus positive but less intense feedback;
  - Miss: the “Miss” grade plus a negative wilting effect.
- **FR-4.5** During play, themed UI shall continuously show current score or accuracy and current star progress. It shall use custom-styled panels, icons, and fonts rather than default Godot widgets or plain labels.
- **FR-4.6** At the end of each minigame, the game shall calculate accuracy from evaluated timing events and award exactly 1, 2, or 3 stars at three predefined, clearly communicated accuracy bands. Higher accuracy shall never produce fewer stars.
- **FR-4.7** The end-of-game results presentation shall show the achieved score or accuracy and awarded star rating, and shall play a multi-frame star-award celebration before allowing return to the hub.
- **FR-4.8** Gameplay shall require rhythm precision. Targets shall be scheduled from the musical timeline rather than spawned solely in response to player actions, and key presses without a valid nearby target shall not count as accurate hits.

## 5. Eight Regular Minigames

The game shall contain all eight minigames below. Each shall have its own illustrated background, authored interactive sprites, garden activity, animations, timing rule, and interaction pattern; changing only labels, colors, or basic shapes is insufficient.

- **FR-5.1 — Watering Pulse (steady beat):** The player shall tap the prompted input on evenly spaced quarter-note beats to water flowers. Accurate taps shall animate water and cause flowers to perk up or bloom; misses shall make the affected flower wilt.
- **FR-5.2 — Seedling Sustain (hold and release):** The player shall press when a sustained cue begins, keep the input held for its shown duration, and release at the marked end beat. Press timing, premature release, and late release shall affect the timing grade. The garden action shall visibly grow or tend a seedling during the hold.
- **FR-5.3 — Bird Choir (call and response):** Illustrated birds shall perform an audible and visible rhythmic call while player scoring is inactive; during the following response phase, the player shall reproduce that pattern. The phase change and expected response beats shall be clear, and each response event shall receive a timing grade.
- **FR-5.4 — Bug Swat Syncopation:** Bugs shall present targets on off-beats between the main pulse, and the player shall swat them on those syncopated beats. The main pulse and off-beat target timing shall both remain readable so success tests off-beat placement.
- **FR-5.5 — Pollinator Polyrhythm:** The screen shall show two simultaneous, distinguishable rhythmic lanes or garden actors with different repeating patterns. The player shall operate both patterns using separate indicated inputs, and timing events in both lanes shall contribute to the result.
- **FR-5.6 — Sprout Sprint (speed ramp):** The player shall maintain accurate rhythmic taps while the audible and visible tempo progressively accelerates. Cue spacing shall shorten in synchronization with the tempo, and scoring shall continue to use the scheduled beat times.
- **FR-5.7 — Seed-Pot Memory (pattern memory):** Illustrated seeds or pots shall present an ordered audiovisual sequence, followed by a player-input phase. After each successful round the next presented sequence shall be longer, and incorrect order or timing shall produce Miss feedback.
- **FR-5.8 — Garden Groove (free-form):** The player shall improvise taps within a continuing groove. Inputs shall be accepted across a clearly shown rhythmic grid and graded by proximity to musically valid subdivisions, allowing multiple valid rhythmic choices rather than requiring one fixed sequence.

## 6. Final Remix

- **FR-6.1** The Final Remix shall remain locked until all eight regular minigames have been completed at least once with a star result.
- **FR-6.2** When locked, its hub destination shall clearly state that completing all eight minigames is required. When the condition is met, its unlock shall be visibly celebrated and the destination shall become clickable.
- **FR-6.3** The Remix shall be an extended, climactic performance that combines mechanics from multiple regular minigames; it shall not be a reskin or unchanged copy of one regular minigame.
- **FR-6.4** The Remix shall transition between recognizable mechanic styles every few musical measures. Each transition shall visibly announce the incoming style and use synchronized audiovisual animation so the player can adapt.
- **FR-6.5** Remix timing events shall use the same Perfect/Good/Miss feedback principles and visible score or star progress as regular minigames.
- **FR-6.6** The Remix shall have distinctive authored celebratory garden visuals that unify the combined mechanics and make it visually more climactic than a regular stage.

## 7. Gallery and Results

- **FR-7.1** A Gallery or Results screen shall be accessible through a clearly labeled themed control from the hub.
- **FR-7.2** It shall display the current total stars and the best score and best star rating for each of the eight regular minigames.
- **FR-7.3** It shall include a reward illustration of the garden. The illustration shall reflect progress and show the fully bloomed garden after all eight regular minigames are complete.
- **FR-7.4** The player shall be able to return from the Gallery to the Garden Hub without restarting or losing progress.

## 8. Visual and Audio Presentation

- **FR-8.1** The Title Screen, hub, minigames, Remix, results, UI, characters, and effects shall share a coherent pastel, whimsical, garden-and-nature visual language.
- **FR-8.2** The hub terrain, minigame backgrounds, flowers, bugs, birds, seeds, pots, decorations, controls, and effects shall use visibly detailed authored raster, vector, or pixel-art assets. Raw geometric primitives, solid-color fills, and default UI shall not serve as the finished visible artwork.
- **FR-8.3** Interactive objects and cues shall remain visually distinguishable from decorative scenery, and UI shall not obscure active timing targets.
- **FR-8.4** Timing cues, Perfect particles, Good feedback, Miss wilting, star celebrations, garden growth, flowers, and relevant garden actors shall animate over multiple frames using sprite animation or smooth tweening.
- **FR-8.5** Music, beat cues, visible cues, and target schedules shall share the same timeline in each minigame. Audio shall audibly distinguish the pulse, actionable events, successful inputs, and misses without replacing the required visual cues.

# Acceptance Criteria

- **AC-1 (BUILD; FR-1.1):** Running `godot --headless --path /workspace/game --quit-after 5` exits with code 0 and reports no fatal error.
- **AC-2 (A1, V3; FR-1.2, FR-2.1–FR-2.4):** A fresh launch shows an illustrated pastel Title Screen with the game name, swaying flowers, and a working watering-can Play control that animates into the hub.
- **AC-3 (M3, V2; FR-3.1–FR-3.5):** The hub contains eight individually illustrated clickable plots and a Remix destination. A reviewer can distinguish available, locked, and completed states; completed plots show stars, and clicking a lock reveals its explicit star requirement.
- **AC-4 (D4; FR-3.6–FR-3.9):** Earning stars updates stored best results, unlocks eligible plots, blooms completed plots, and animates additional garden life or decoration at progress milestones. A worse replay does not lower the stored best result.
- **AC-5 (M1, V1; FR-4.1–FR-4.5, FR-4.8):** In every regular minigame, an evaluator can anticipate each required input from synchronized audio and themed visual cues. Inputs resolve immediately to visually distinct Perfect, Good, or Miss grades; Perfect produces particles, Miss produces wilting, and score or star progress remains visible.
- **AC-6 (M2; FR-4.6–FR-4.7):** Finishing any regular minigame produces exactly 1–3 stars from clear deterministic accuracy thresholds and a results celebration; better accuracy cannot yield fewer stars.
- **AC-7 (D1, D2; FR-5.1–FR-5.8):** All eight specified mechanics are separately playable: steady quarter-note tapping, timed hold/release, call-and-response, syncopation, two-pattern polyrhythm, accelerating tempo, expanding pattern memory, and groove-based free-form input. Each uses a different illustrated garden activity and visibly distinct assets and interaction behavior.
- **AC-8 (D3; FR-6.1–FR-6.6):** Before all eight regular games are completed, the Remix cannot be entered and shows its completion requirement. After all eight have a star result, it unlocks and offers an extended stage that transitions every few measures among multiple learned mechanics with climactic authored visuals.
- **AC-9 (D4; FR-7.1–FR-7.4):** The hub opens a Gallery that lists total stars and each regular minigame's best score and star result. Completion of all eight reveals the fully bloomed reward illustration, and the player can return to the hub.
- **AC-10 (A2, A3; FR-8.1–FR-8.3):** Inspection of every screen shows one coherent pastel garden style, textured terrain, detailed illustrated actors and backgrounds, custom fonts and widgets, and no default Godot grey, placeholder shapes, or text-only theme differentiation.
- **AC-11 (A4; FR-1.3, FR-4.4, FR-4.7, FR-8.4):** Screen transitions, timing cues, hit and miss feedback, star awards, growth changes, and hub navigation all visibly animate over multiple rendered frames; none of these presentation moments uses a hard cut or single-frame state snap.
- **AC-12 (V3; FR-1.4 and complete specification):** In one session, a reviewer can traverse Title Screen → hub → each unlocked minigame → results → updated hub, meet star gates, complete all eight games, unlock and play the Remix, and inspect the Gallery without restarting or encountering a broken transition.
