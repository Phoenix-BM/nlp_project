# Overview

Arcane Academy is a complete, shippable Godot 4 micro-game: a warm, atmospheric magic-school stat-raising visual novel presented as a polished vertical slice. The player is a first-year student living through one short term. They divide scarce training opportunities among distinct magical disciplines, experience authored story scenes, make consequential choices, and reach an ending determined by the mage they built and the decisions they made.

The complete playable flow is: styled title screen → authored opening → repeated planning/training and story phases → a school crisis and resolution → a styled ending → start a new term or return to the title. The entire flow must be playable through in-game controls without restarting the executable.

The game targets a 1280×720 presentation and must launch successfully in Godot 4 with the evaluation command `godot --headless --path /workspace/game --quit-after 5`, returning exit code 0 with no fatal errors.

## Game Purpose

The game must deliver the fantasy of becoming a particular kind of mage through the choices of a single term. Its core loop is “plan, train, live the consequences”:

- Plan how to spend a visibly limited term resource.
- Train one of several distinct magical disciplines and see that ability grow.
- Enter story scenes in which both accumulated abilities and dialogue/action choices affect available options, character reactions, events, and eventual outcomes.
- Finish the term as one of several meaningfully different mages, then replay to pursue another path.

Scarcity must make specialization consequential: spending a training opportunity on one discipline necessarily leaves fewer opportunities for the others. The resulting differences must extend beyond displayed numbers or cosmetic wording and open or close authored content.

# Functional Requirements

## 1. Application Flow and Term State

- **FR-1.1 [BUILD, M5]** The project shall run in Godot 4 from `/workspace/game/` and expose a connected, playable flow from title through an ending.
- **FR-1.2 [M5, V3]** The game shall have visually distinguishable title, story, planning/training, and ending states. Each phase transition shall use explicit visual framing such as a heading, scene card, fade, or changed layout so the player can identify the current phase.
- **FR-1.3 [M5]** Starting from the title shall initialize a new term, resetting all trainable stats, remaining resources, story progress, choice flags, and ending state to their defined starting values.
- **FR-1.4 [M5]** The term shall advance through multiple alternating story and planning/training phases. Term progress shall be visible and shall eventually lead to a final resolution; the player shall not become trapped in a phase with no enabled progression control.
- **FR-1.5 [M5]** Reaching an ending shall stop training and ordinary story progression and display an ending screen. That screen shall provide an in-game control to begin a new term or return to the title, without requiring an application relaunch.

## 2. Title and Authored Opening

- **FR-2.1 [M5, A1, A3]** The title screen shall prominently identify the game as “Arcane Academy,” use the same warm magic-academy visual language as the rest of the game, and provide a clear control for starting the term.
- **FR-2.2 [M1, D4, D5]** Starting a term shall lead into an authored opening that depicts arrival at the academy and introduces the short term, the available fields of study, and relevant classmates and mentors through illustrated scenes, narration, and dialogue.
- **FR-2.3 [D5]** Opening prose shall establish the school atmosphere and the pressure of limited time, rather than functioning only as instructions or placeholder exposition.

## 3. Player-Paced Visual-Novel Scenes

- **FR-3.1 [M1]** Dialogue and narration shall be presented one line or passage at a time. A click or documented keyboard control shall reveal or advance to the next passage; the game shall neither dump the complete scene at once nor force automatic scrolling.
- **FR-3.2 [M1, V1]** Every dialogue passage shall show a readable speaker name. Narration shall be explicitly identifiable as narration. Text and speaker labels shall remain legible and unclipped at 1280×720.
- **FR-3.3 [M1, A2]** Story passages shall appear over recognizable illustrated or pixel-art academy locations, including multiple settings such as halls, classrooms, or a library. Visible character portraits or sprites shall identify who is present and shall change as needed to support speaker, location, and mood.
- **FR-3.4 [V2, A4]** Advancing dialogue shall produce immediate visible feedback by revealing new text and, when authored for that passage, changing the speaker, portrait, expression, background, or scene framing.
- **FR-3.5 [A4]** Dialogue text shall reveal progressively. Scene and character changes shall use brief fades, slides, or comparable transitions rather than relying exclusively on hard cuts.

## 4. Planning and Training

- **FR-4.1 [M2, D1]** Each planning phase shall let the player choose among at least four separately tracked disciplines: elemental sorcery, runecraft, alchemy, and forbidden arts, or clearly equivalent named disciplines preserving those identities.
- **FR-4.2 [D1]** Each discipline shall have its own label, visual identity, current value, and gameplay consequences. Training one discipline shall modify that discipline rather than a shared generic ability.
- **FR-4.3 [M2, V1]** The planning screen shall simultaneously and clearly show all trainable disciplines, their current stat values or bars, the remaining time/energy/action resource, and enough term-progress information to understand the scarcity of future opportunities.
- **FR-4.4 [M2]** Selecting an enabled training action shall increase the corresponding persistent stat by a defined amount and consume a defined amount of the limited resource. The relevant stat change and resource cost shall occur exactly once per accepted action.
- **FR-4.5 [M2]** Training shall be unavailable when the player lacks the required resource. Disabled controls or a clear rejection message shall explain why an attempted action cannot occur; no stat shall increase in this case.
- **FR-4.6 [M2, M5]** The player shall have fewer total training opportunities than would be required to maximize every discipline, and the game shall prevent unlimited training within a single term.
- **FR-4.7 [V2, A4]** Accepted training shall visibly acknowledge the chosen discipline, animate its bar or value upward, and animate or otherwise clearly show the resource decreasing before the game proceeds.
- **FR-4.8 [A3]** The planning interface shall use themed icons, stat bars, ornamented panels, and styled controls consistent with a magical academy; primary controls shall not retain Godot’s raw default appearance.

## 5. Persistent Stats and Gated Content

- **FR-5.1 [M3]** Discipline values shall persist across every subsequent planning phase and story beat until the term ends. Later checks shall use the accumulated value, not only the most recent training selection.
- **FR-5.2 [M3, D2]** At least two different disciplines shall independently gate later authored content. For each gated check, meeting a defined threshold shall unlock an option, scene, event, dialogue branch, or ending condition that is unavailable when the threshold is not met.
- **FR-5.3 [D1, D2]** Different specializations shall lead to materially different story possibilities. In particular, a runecraft-focused path and a forbidden-arts-focused path shall differ by more than a label, color, or single swapped sentence.
- **FR-5.4 [M3, V1]** When a story choice is stat-gated, the interface shall make its state understandable: available options shall be selectable, while unavailable options shall be hidden or visibly locked/disabled with the required discipline and threshold communicated.
- **FR-5.5 [D5]** The prose and character reactions following stat checks shall acknowledge the player’s developed abilities, making the trained identity perceptible beyond the statistics display.

## 6. Story Choices and Consequences

- **FR-6.1 [M4]** Multiple story beats shall present at least two distinct player choices. The player shall deliberately select one option before the story continues.
- **FR-6.2 [M4, V2]** A selected choice shall receive an immediate visible selected/highlighted state and acknowledgement, then continue into authored content reflecting that option.
- **FR-6.3 [M4]** Different options shall cause at least one observable difference in the resulting scene, dialogue, character reaction, persistent choice flag, stat-gated opportunity, or ending path. Choices shall not all collapse immediately into identical content with no later consequence.
- **FR-6.4 [D4]** Across the term, playable authored scenes shall cover several distinct situations and stakes, including a rivalry, a mentor’s offer, a forbidden temptation, and a crisis threatening the school. These shall be actual scenes with decisions and reactions, not merely menu titles or brief summaries.
- **FR-6.5 [D4, D5]** The cast shall include recognizable recurring classmates, at least one mentor, and a rival. Names, portraits/sprites, dialogue voices, and reactions shall remain consistent across their appearances.
- **FR-6.6 [D5]** The narrative shall contain sustained authored prose with scene texture, escalation, and consequences. Dangerous or tempting decisions—especially involving forbidden arts—shall carry credible stakes and be capable of contributing to darker outcomes.

## 7. Endings and Replay

- **FR-7.1 [D3]** The term shall support at least four distinct authored ending outcomes matching the core vision: honored graduate, fallen to the forbidden arts, expelled in disgrace, and keeper of a hidden truth. Equivalent titles are allowed only if the outcomes preserve these materially different fates.
- **FR-7.2 [M3, D3]** Ending selection shall evaluate both persistent term state and relevant player choices. No single ending shall be the unavoidable result of every valid play path.
- **FR-7.3 [D3]** At minimum, two endings shall be reachable through demonstrably different normal play paths. Across all four endings, the conclusion text and presentation shall describe different outcomes, not merely reuse one conclusion under different titles.
- **FR-7.4 [M5, V3]** An ending screen shall unmistakably identify itself as the term’s conclusion, name what the player became, summarize the consequence in authored prose, and visually distinguish the outcome from regular story scenes.
- **FR-7.5 [M5]** Choosing to begin a new term after an ending shall reset state and return the player to the beginning of the playable loop, enabling a different specialization and ending.

## 8. Visual and Presentation Requirements

- **FR-8.1 [V1]** At 1280×720, dialogue, speaker names, choice labels, discipline names, stat values/bars, resources, phase headings, and ending controls shall not overlap, clip, or extend beyond the visible viewport.
- **FR-8.2 [A1]** Title, planning, story, and ending screens shall share a deliberate warm magic-academy palette, compatible typography, and consistent storybook framing. No major screen shall look like a debug interface.
- **FR-8.3 [A2]** Backgrounds and characters shall use finished illustrated or pixel-art assets rather than empty backdrops or geometric stand-ins such as plain rectangles, circles, and featureless silhouettes.
- **FR-8.4 [A3]** Dialogue boxes, nameplates, choice menus, training/stat panels, title controls, and ending panels shall all receive themed styling with framed or ornamented treatments; unstyled default Godot widgets shall not be the dominant presentation.
- **FR-8.5 [A4]** Presentation shall include atmospheric motion beyond progressive text: animated stat changes and scene or character transitions are mandatory. Animation timing shall preserve readability and shall not prevent the player from advancing once content is ready.
- **FR-8.6 [V2, V3]** Every accepted player input shall result in an observable state change or acknowledgement, and controls unavailable in the current phase shall not appear actionable.

# Acceptance Criteria

## Build and Full Loop

- **AC-1 [BUILD]** Running `godot --headless --path /workspace/game --quit-after 5` exits with code 0 and reports no fatal errors.
- **AC-2 [M5, V3]** From a fresh launch, a tester can start at the styled title, complete the authored opening, alternate through multiple training and story phases, reach a styled ending, and start another term or return to the title using only in-game controls.
- **AC-3 [M5]** The ending halts ordinary term progression, and starting a new term resets stats, resources, progress, and prior choice effects.

## Dialogue, Story, and Choices

- **AC-4 [M1, V1]** During a story scene, only the current readable passage is presented; each player advance reveals or displays the next passage with an identifiable speaker or narration label, and no required text is clipped at 1280×720.
- **AC-5 [M1, A2, A4]** The opening and later beats visibly use academy background art, character art, progressive text, and scene/portrait transitions; advancing is not limited to replacing text in an otherwise empty static screen.
- **AC-6 [M4, V2]** At a choice beat, at least two options are shown. Selecting each option in separate runs visibly acknowledges the selection and produces different authored content or a persistent consequence that becomes observable later.
- **AC-7 [D4, D5]** A complete term contains recognizable recurring classmates, mentor, and rival, and playable scenes for a rivalry, mentor offer, forbidden temptation, and school crisis, with distinct dilemmas, reactions, and escalating stakes.

## Training and Stat Consequences

- **AC-8 [M2, D1, V1]** The planning screen visibly presents at least four independently tracked disciplines plus the remaining resource. Training any one increases only its intended stat and reduces the resource exactly once.
- **AC-9 [M2, V2, A4]** An accepted training action immediately identifies the chosen discipline and visibly animates or updates both its stat and the spent resource. With insufficient resources, training controls are unavailable or reject the action clearly, and values do not change.
- **AC-10 [M2, M3]** After advancing through later story and planning phases, accumulated stat values remain unchanged except for explicit gameplay changes and are used by subsequent threshold checks.
- **AC-11 [M3, D2]** Two contrasting playthroughs—one specializing in runecraft and one in forbidden arts—expose at least two stat-dependent differences across options, scenes, lines, events, or endings. Content unlocked for one specialization is locked or absent when its threshold is not met, and the two paths differ by more than one substituted sentence.
- **AC-12 [D1]** Training different disciplines can lead toward different story opportunities or conclusions; no implementation passes by merely storing four labels that feed one shared value or identical effects.

## Endings and Presentation

- **AC-13 [D3]** Normal play can reach at least two materially different endings through different training and choice paths, and inspection or additional play confirms conditions and authored conclusions for honored graduate, fallen to forbidden arts, expelled in disgrace, and keeper of a hidden truth.
- **AC-14 [D3, V3]** Each reached ending has a distinct title and conclusion that names what the student became and explains the outcome; it cannot be mistaken for an ordinary dialogue screen.
- **AC-15 [A1, A2, A3]** At 1280×720, title, story, training, choice, and ending screens exhibit a coherent warm academy style, finished background/character artwork, themed frames and controls, and no dominant use of raw default widgets or geometric placeholder art.
- **AC-16 [V1, V2]** All critical text, stats, resources, and controls remain readable and unobstructed, and dialogue advance, training, choices, phase transitions, and replay controls each produce clear immediate feedback.
