# Overview

Rhythm Note Highway is a complete, shippable Godot 4 rhythm micro-game with a neon concert-stage presentation. Notes travel down a four-lane highway toward a judgement line, and the player performs songs by matching lane inputs with accurate timing. Successful play builds combo and score multipliers, while misses break the combo and reduce life.

The game shall provide a connected title-to-results loop, a campaign with sequential song unlocking, a free-play path, at least ten distinct songs, persistent per-song performance records, varied note mechanics, and a clear progression from accessible early songs to demanding later songs. All screens and gameplay shall be usable at 1280x720.

## Game Purpose

The game shall create the fantasy of performing a live concert: accurate inputs produce increasingly energetic scoring feedback and reactive stage lighting, while errors visibly disrupt the performance. It shall support short, replayable sessions through score and grade improvement and longer-term play through an escalating campaign of songs.

# Functional Requirements

## 1. Application and Screen Flow

- **FR-1.1** The deliverable shall be a Godot 4 project located at `/workspace/game/` and shall launch without a fatal error.
- **FR-1.2** On launch, the game shall display the Title Screen rather than beginning gameplay immediately.
- **FR-1.3** The main successful-play loop shall be: Title Screen -> Song Select -> Gameplay -> Results Screen -> Song Select. Every transition shall be available without restarting the application.
- **FR-1.4** If life reaches zero during a song, Gameplay shall transition to a Game-Over Screen. That screen shall show the run's final statistics and provide a way to return to Song Select without restarting.
- **FR-1.5** Transitions between Song Select and Gameplay and between Gameplay and Results or Game Over shall use an animated fade, slide, or equivalent multi-frame transition rather than a hard cut.

## 2. Title Screen and Modes

- **FR-2.1** The Title Screen shall show the game name in a bold themed font over an illustrated neon stage or concert-light backdrop. It shall not use the default Godot grey background, a plain solid-color background, or default unstyled controls.
- **FR-2.2** The Title Screen shall contain distinct interactive **Campaign** and **Free Play** buttons, both of which lead to Song Select in the selected mode.
- **FR-2.3** Campaign mode shall enforce sequential unlocking as specified in Section 4. Free Play shall allow the player to choose and replay any of the game's songs without changing the campaign unlock rules.

## 3. Song Catalog and Song Select

- **FR-3.1** The game shall contain at least ten playable songs. Each song shall have a unique title, a defined BPM, one of the displayed difficulty ratings **Easy**, **Medium**, or **Hard**, and a distinct playable note chart.
- **FR-3.2** Song charts shall use deterministic, musically phrased timing patterns rather than unbounded random note placement. Across the catalog, charts shall visibly differ in rhythm, lane sequence, density, hold use, and/or slide use.
- **FR-3.3** The Song Select screen shall present the full catalog in a scrollable list and shall allow an available song to be selected and started.
- **FR-3.4** Every song entry shall display its title, BPM, difficulty rating, saved best score, and saved completion grade. Supported completion grades are **S**, **A**, **B**, **C**, and **F**; an unplayed song shall be clearly identified as having no recorded grade.
- **FR-3.5** Locked campaign songs shall remain visible but shall have an unmistakable locked treatment and shall not start when activated.
- **FR-3.6** Song entries shall have authored, visually distinct presentation, such as individual cover artwork or illustrated motifs; differentiation shall not rely only on text labels or color swaps.

## 4. Campaign Progression and Records

- **FR-4.1** On a new campaign, the first song shall be unlocked and later songs shall be locked.
- **FR-4.2** Completing the latest unlocked campaign song shall unlock the next song in catalog order. A failed run shall not unlock a new song.
- **FR-4.3** The game shall retain, at minimum for the current installation, each song's highest score and the grade associated with its best completed performance, plus campaign unlock progress.
- **FR-4.4** Replaying a song with a lower score shall not replace its stored best score. A completed run that exceeds the stored score shall be recognized as a new high score.
- **FR-4.5** Difficulty shall escalate perceptibly from early to late campaign songs through denser patterns, higher scroll speed, more complex rhythms such as syncopation or triplets, increased use of holds/slides, or a combination of these. Early and late songs shall not feel equivalent in difficulty.

## 5. Highway, Notes, and Input

- **FR-5.1** Gameplay shall show four visually separated, color-coded lanes with styled lane backgrounds and a clearly visible judgement line near the bottom of the screen.
- **FR-5.2** Each lane shall use a distinct authored gem or styled-arrow note design. Notes shall not be represented as plain rectangles or other untextured placeholder geometry.
- **FR-5.3** Notes shall scroll smoothly from the upper portion of their lane toward and past the judgement line according to the active song chart.
- **FR-5.4** The primary lane bindings, from leftmost to rightmost lane, shall be **D**, **F**, **J**, and **K**. The four arrow keys shall provide an alternate one-to-one mapping in left-to-right order. Both mappings shall perform the same lane actions.
- **FR-5.5** Pressing a lane input shall attempt to hit the nearest eligible note in that lane. The difference between the input time and the note's judgement-line time shall be classified by fixed, nested timing windows as **Perfect**, **Great**, **Good**, or **Miss**, from most to least accurate. Notes that pass beyond the Good window without a valid input shall become Misses.
- **FR-5.6** A normal note shall be removed as a scored note after its judgement so that one note cannot score more than once.
- **FR-5.7** A hold note shall have a visible trailing tail that communicates its duration. The player shall press the correct lane at its head and keep the lane input held through its tail. Releasing before the permitted end tolerance shall count the hold as missed or broken; sustaining it through the end shall count as a successful hit.
- **FR-5.8** A slide note shall visibly travel across two or more lanes over its duration. To complete it, the player shall follow its lane path using the corresponding lane inputs as it crosses lanes. Failure to follow the required path shall count the slide as missed or broken.
- **FR-5.9** The judgement windows, note travel timing, and hold/slide tolerances shall be consistent within a song and sufficiently separated for each judgement category to be reproducible through play.

## 6. Judgement Feedback and Stage Reaction

- **FR-6.1** Every note judgement shall produce immediate, readable feedback at or near the judgement line, with the judgement name and a distinct visual treatment.
- **FR-6.2** Perfect shall produce a large bright animated burst; Great shall produce a medium animated glow; Good shall produce a smaller, dimmer flash; Miss shall produce a negative red indicator and a visible shake. These treatments shall be distinguishable at a glance and shall animate over multiple frames.
- **FR-6.3** Successful lane input shall create lane-local feedback so the player can identify which lane was judged.
- **FR-6.4** The concert background shall react during gameplay through pulsing lights, light intensity, color energy, or equivalent stage animation. More accurate hits and/or sustained combo shall produce a visibly stronger positive reaction than a Miss.

## 7. Score, Combo, and Multiplier

- **FR-7.1** Each successful Perfect, Great, or Good judgement shall add score; more accurate judgements shall have a higher base value than less accurate judgements.
- **FR-7.2** The combo counter shall increment once for each consecutive successful note judgement. A Miss, broken hold, or broken slide shall reset combo to zero.
- **FR-7.3** The displayed score multiplier shall progress through **x1**, **x2**, **x4**, and **x8** at fixed increasing combo thresholds, with x8 as the maximum. A combo reset shall return it to x1.
- **FR-7.4** The active multiplier shall multiply the score awarded for the judgement. For an otherwise identical judgement, x2, x4, and x8 shall yield respectively two, four, and eight times the x1 score increment.
- **FR-7.5** Combo increments shall use a pop, scale tween, or comparable animated emphasis. When a nonzero combo breaks, the counter shall show an animated shatter or break effect before displaying the reset state.

## 8. Life and Failure

- **FR-8.1** A visible life bar shall begin each song above zero and shall have a defined maximum value.
- **FR-8.2** Each Miss, broken hold, or broken slide shall reduce life. Each Perfect shall restore a small amount of life without exceeding the maximum. Great and Good shall not restore more life than Perfect.
- **FR-8.3** Changes to the life bar shall animate smoothly rather than jumping instantly to the new value.
- **FR-8.4** When life reaches zero, chart play shall stop and the run shall be marked failed. The Game-Over Screen shall show total score, maximum combo, accuracy, grade, and Perfect/Great/Good/Miss counts achieved before failure.

## 9. Gameplay HUD and Progress

- **FR-9.1** The gameplay HUD shall simultaneously display current score, current combo, active multiplier, current life, and song progress as elapsed/remaining time or percentage.
- **FR-9.2** The score, combo, multiplier, life bar, progress display, falling notes, and judgement line shall be readable, visually distinct, and non-overlapping at 1280x720.
- **FR-9.3** The multiplier shall be prominent enough that changes between x1, x2, x4, and x8 are visible during play.
- **FR-9.4** HUD elements shall use themed panels, icons, custom styling, and themed fonts rather than default Godot widgets or unstyled text over raw shapes.

## 10. Completion, Statistics, and Results

- **FR-10.1** Reaching the end of a song while life remains above zero shall complete the song and open the Results Screen.
- **FR-10.2** For every attempted note, the run shall record exactly one final judgement in the Perfect, Great, Good, or Miss count. The displayed breakdown shall sum to the number of judged notes in the run.
- **FR-10.3** The game shall track maximum combo as the highest combo value reached in the run.
- **FR-10.4** Accuracy shall be calculated consistently from the final judgement results, displayed as a percentage, and constrained to 0% through 100%. Perfect shall contribute more accuracy than Great, Great more than Good, and Miss zero.
- **FR-10.5** A completed run shall receive exactly one grade from **S**, **A**, **B**, **C**, or **F** using fixed descending accuracy thresholds. Higher accuracy shall never result in a lower grade than lower accuracy.
- **FR-10.6** The Results Screen shall display total score, maximum combo, accuracy percentage, grade, and separate Perfect, Great, Good, and Miss counts.
- **FR-10.7** If the completed run exceeds the stored best score, the Results Screen shall label it as a new high score and play a distinct celebration animation or effect. Otherwise, that celebration shall not play.
- **FR-10.8** The Results Screen shall provide an interactive control that returns to Song Select while retaining newly earned records and campaign unlocks.

## 11. Visual and Animation Quality

- **FR-11.1** All screens shall use one coherent, vibrant neon concert/stage visual language across backgrounds, note gems, lanes, UI panels, typography, and effects. Unrelated photorealistic assets and visibly incompatible art styles shall not be mixed into that language.
- **FR-11.2** Visible game elements shall use authored illustrated, pixel-art, textured, or sprite-based assets with recognizable detail. Core screens and mechanics shall not rely entirely on programmatic shapes, solid-color fills, untextured geometry, or default widgets.
- **FR-11.3** Notes, animated hit effects, song-entry artwork, lane treatments, background stage art, and styled UI shall remain visually identifiable at the 1280x720 target resolution.
- **FR-11.4** Falling notes shall move continuously between frames; hit effects shall evolve over multiple frames; HUD value changes shall animate where specified; and notes shall resolve with visual feedback instead of appearing or disappearing without response.

# Acceptance Criteria

- **AC-1 (BUILD; FR-1.1):** Running `godot --headless --path /workspace/game --quit-after 5` exits with code 0 and produces no fatal errors.
- **AC-2 (M1, V2; FR-5.1–FR-5.6, FR-6.1–FR-6.3):** During a song, authored notes visibly fall in four color-coded lanes toward a judgement line; D/F/J/K and arrow inputs judge them as Perfect, Great, Good, or Miss, and each result uses its specified distinct burst, glow, flash, or negative shake feedback.
- **AC-3 (M2; FR-7.1–FR-7.5):** Consecutive hits increase combo, displayed multipliers reach x2, x4, and x8 at increasing thresholds, the multiplier changes actual score increments, and a miss resets combo and multiplier with a visible break effect.
- **AC-4 (M3; FR-5.7, FR-8.1–FR-8.4):** A playable chart contains a hold note with a visible tail; sustaining and releasing it are evaluated. Misses drain the visible life bar, Perfects restore a smaller amount, and zero life opens a statistics-bearing Game-Over Screen.
- **AC-5 (source slide requirement; FR-5.8):** A playable chart contains a visible multi-lane slide whose success requires following its lane path; failing to follow it produces a miss/break consequence.
- **AC-6 (D1; FR-3.1–FR-3.2):** Song Select exposes at least ten playable, uniquely named songs with displayed BPM and Easy/Medium/Hard ratings; comparing charts shows distinct, musically phrased patterns rather than one shared or wholly random pattern.
- **AC-7 (D2; FR-3.3–FR-4.4):** The scrollable Song Select shows difficulty, best score, and grade for every song. In a new campaign only the first song is available; completing it unlocks the next, locked songs cannot start, and best results remain visible after returning to Song Select.
- **AC-8 (D3; FR-10.1–FR-10.8):** Completing a song opens Results and displays score, maximum combo, accuracy, one S/A/B/C/F grade, and all four judgement counts. Beating the stored best score triggers a visually distinct celebration.
- **AC-9 (D4; FR-4.5):** Playing or inspecting early and late campaign charts reveals a clear escalation through density, speed, rhythm complexity, and/or advanced note use.
- **AC-10 (V1; FR-9.1–FR-9.4):** At 1280x720, score, combo, multiplier, life, progress, lanes, and judgement line are all simultaneously readable, themed, and non-overlapping.
- **AC-11 (V3; FR-1.2–FR-1.5, FR-10.8):** Without restarting, a tester can navigate Title -> Song Select -> Gameplay -> Results -> Song Select, and can separately reach Game Over and return to Song Select.
- **AC-12 (A1; FR-2.1–FR-2.3):** The Title Screen has a themed game-name treatment, illustrated neon concert backdrop, and functional Campaign and Free Play buttons; neither path is a nonfunctional decoration.
- **AC-13 (A2, A3; FR-3.6, FR-6.4, FR-9.4, FR-11.1–FR-11.3):** Notes, lanes, stage, song entries, effects, and UI use cohesive authored assets and styled typography; notes are not plain rectangles, the background visibly reacts to performance, and default Godot presentation is not visible.
- **AC-14 (A4; FR-1.5, FR-5.3, FR-6.2, FR-7.5, FR-8.3, FR-11.4):** Notes scroll smoothly, bursts animate over multiple frames, combo changes pop and break, life changes interpolate, and major gameplay transitions fade or slide rather than hard-cut.
- **AC-15 (statistics consistency; FR-10.2–FR-10.5):** On Results or Game Over, judgement counts sum to the judged-note total, accuracy is within 0–100%, maximum combo matches the run, and better judgement distributions cannot produce worse accuracy or grade.
