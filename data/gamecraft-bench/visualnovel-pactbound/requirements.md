# Overview

Pactbound is a complete, shippable Godot 4 visual-novel micro-game about a summoner whose identity is defined by bargains made with spirits and monsters. The player travels an atmospheric road, meets distinct would-be familiars, weighs the power and price of each pact, and chooses to bind, refuse, or deceive them. The game must remember those decisions, visibly maintain the summoner's carried pacts, and use accumulated loyalties and betrayals to alter later dialogue, choices, encounters, and the final outcome.

The playable loop is: styled title screen → authored opening → a sequence of spirit encounters and pact choices → pact-dependent later consequences → one of several styled endings → an in-game option to begin again. The project must run as a connected experience without requiring the executable to be restarted.

## Game Purpose

The game must deliver the fantasy of **defining yourself by the bargains you make**. Each encounter must make the player consider both a spirit's offered power and its demanded price. The resulting collection of pacts must represent the summoner's identity: gentle, monstrous, unbound, deceitful, or capable of reconciliation. Early choices must have visible consequences later in the journey, and different playthroughs must lead to materially different routes and conclusions.

# Functional Requirements

## 1. Application and Game Flow

- The game shall be implemented as a Godot 4 project located at `/workspace/game/` in the implementation environment.
- Launching the project shall show a styled title screen identifying the game as **Pactbound** and offering a control to set out.
- Selecting the start control shall begin an authored opening that establishes the player as a summoner, the road ahead, and the meaning and danger of making pacts.
- The journey shall proceed through multiple distinct scenes or chapters, including several spirit encounters and later situations that respond to prior choices.
- Every required transition—title to opening, opening to journey, encounter to encounter, journey to ending, and ending to replay—shall be reachable through visible in-game controls.
- Reaching an ending shall stop ordinary dialogue progression and display a dedicated conclusion screen that clearly names what the summoner became.
- Every ending screen shall provide a visible option to return to the title screen or start a new journey. Replaying shall reset all route-specific state, including pacts, refusals, deceptions, faction attitudes, and current narrative position.
- The complete loop shall be playable without closing or relaunching the application.

## 2. Player-Paced Narrative

- Story content shall be presented as authored narration and dialogue over recognizable illustrated journey and encounter scenes.
- Each dialogue beat shall identify its speaker; narration shall be explicitly distinguishable from character speech.
- Only the current dialogue or narration beat shall be presented as the active line. The player shall advance to the next beat by clicking/tapping the designated advance area or pressing a documented keyboard input.
- Text shall reveal progressively. An advance input during revelation may complete the current line; a subsequent input shall move to the next beat. The game shall not auto-scroll past unread dialogue.
- Advancing shall produce an observable change such as new text, speaker, expression or portrait, background, animation, choice state, or pact state.
- Scene and chapter changes shall include narrative and visual framing so the player can tell that the journey has moved to a new place or phase.

## 3. Spirit Encounters and Choices

- The journey shall include multiple individually authored would-be familiars, including at minimum:
  - a loyal, gentle hearth-spirit;
  - a proud beast;
  - a whispering demon; and
  - any additional spirits needed to provide narrative breadth and support the routes and endings.
- Each spirit shall have a distinct name, visual design, voice, temperament, offered power, requested price, and allegiance or faction implication. Encounter prose and consequences shall make these properties explicit rather than presenting interchangeable labels.
- Each encounter shall culminate in three clearly distinguishable choices: **Bind**, **Refuse**, and **Deceive**, or wording that is unmistakably equivalent in that encounter's context.
- Before the player commits, the encounter shall communicate enough information to understand the offered power and demanded price.
- Selecting a choice shall immediately show a selected or highlighted state, acknowledge the decision through an authored reaction or transition, and prevent duplicate selection while the result is resolving.
- The three choices shall have distinct effects:
  - **Bind** records the spirit as a carried pact and applies its power, price, and loyalty implications.
  - **Refuse** leaves the player unbound to that spirit and records the refusal for later narrative use.
  - **Deceive** records a false bargain or betrayal and produces a later risk or consequence, rather than behaving as a bind or refusal with different wording.
- At least one deceptive choice shall come due in a later scene or ending through an observable adverse reaction, lost option, betrayal outcome, or equivalent consequence.
- The authored response immediately following a choice, and at least one later element of the journey, shall differ according to the selected option.

## 4. Persistent Pact and Identity State

- During a playthrough, the game shall persistently track every bound pact, refusal, and deception, together with any faction trust or hostility needed for branching.
- Binding shall visibly add the pact to an always-accessible or clearly summonable carried-pact roster. The roster shall use the spirit's name and a distinct portrait, icon, or sigil.
- Refusing shall not add that spirit to the carried-pact roster. Deception shall be tracked separately from a genuine bound pact unless the story deliberately presents it as an apparently active pact; in either case its false status must remain available to later logic.
- If the narrative permits a pact to be broken, breaking it shall remove or visibly mark it in the roster and update all dependent state. The game shall not imply that pact-breaking is available unless it is implemented.
- Pact changes shall produce immediate visual feedback, including an animated sigil, icon flourish, roster update, or comparable pact-specific effect.
- The accumulated state shall form a coherent summoner identity used by later narrative logic, including affinities such as gentle or hearth-aligned, monster or demon-aligned, unbound, deceptive, and conciliatory where applicable.

## 5. Branching, Consequences, and Content Depth

- Later dialogue, choices, encounters, or endings shall query accumulated playthrough state rather than only the most recent selection.
- At least one later spirit or faction shall explicitly trust, distrust, welcome, reject, or challenge the player because of a pact made in an earlier encounter.
- The game shall contain at least two materially different pact-dependent outcomes across alternate playthroughs. Each outcome shall change more than a single substituted sentence, such as by opening or closing a choice, changing a scene or confrontation, altering a character's participation, or unlocking a different ending route.
- The journey shall include recurring or returning characters or factions so that earlier loyalties are felt after their initial encounter.
- Encounters and chapters shall pose varied dilemmas with distinct circumstances, costs, temptations, and consequences; they shall not repeat one generic pact scene with renamed characters.
- The writing shall sustain an authored summoner's tale with scene texture, escalating stakes, distinct character voices, and explicit consequences for power, price, loyalty, refusal, and treachery. Placeholder or lorem-style narrative text is not permitted.
- Dark or treacherous choices shall be capable of producing darker later consequences, while compatible loyalties or restraint shall be capable of opening constructive outcomes.

## 6. Endings

- The game shall provide multiple genuinely distinct authored endings determined by the player's accumulated pacts and choices, including these four intended outcomes:
  - **Crowned Among Monsters**, arising from a sufficiently monster- or demon-aligned route;
  - **Champion of the Unbound**, arising from a route defined by refusing pacts or preserving freedom;
  - **Betrayer Alone**, arising from accumulated deception or broken trust;
  - **Peacemaker Between Worlds**, arising from a compatible combination of loyalties and conciliatory decisions.
- Ending selection shall evaluate the full relevant playthrough state and use explicit, consistent precedence so that every reachable state resolves to exactly one ending.
- Each ending shall be more than a retitled common screen: it shall have outcome-specific prose, visual treatment, and a clear statement of the summoner's resulting identity and fate.
- At least one ending shall require a particular combination of earlier decisions rather than being selectable from a final isolated choice.
- All four ending routes shall be reachable through normal play without debug controls.

## 7. Interface, Visual Direction, and Feedback

- The primary presentation shall be designed and verified at 1280×720. Dialogue, speaker names, choices, roster entries, and navigation controls shall remain readable, unobscured, and unclipped at that resolution.
- The interface shall visually distinguish title, narration/dialogue, pact-choice, transition, and ending phases.
- Dialogue shall appear in a themed framed panel with a separate styled speaker nameplate. Choice controls shall be visibly separate, legible, and provide hover/focus/selection feedback.
- The pact roster shall remain readable without covering critical dialogue, portraits, or choice controls.
- The title screen, dialogue frame, choice menu, pact roster, and ending screens shall share an authored ritual-fantasy visual language using ornamented panels, pact sigils or icons, coordinated typography, and a deliberate atmospheric palette. Raw default Godot controls shall not be visible in the shipped presentation.
- Journey and encounter scenes shall use illustrated or pixel-art backgrounds. Each major spirit shall be represented by a distinct illustrated sprite or portrait that conveys its nature and mood; plain rectangles, circles, silhouettes, or other geometric placeholders are not acceptable final assets.
- Visual styling shall remain coherent across all scenes and endings while allowing location, spirit, and outcome-specific imagery to distinguish them.
- Scene and spirit entrances shall use fades, slides, dissolves, or comparable transitions. Pact binding shall use a dedicated animation, and progressive text revelation shall provide continuous reading feedback. Changes shall not rely exclusively on instant hard cuts.
- Transitions and effects shall preserve input clarity: choices shall not remain active after selection, and the game shall not accept unintended progression while a blocking transition is in progress.

# Acceptance Criteria

The implementation is accepted when all of the following observable checks pass. Bracketed identifiers trace each check to the supplied evaluation rubric.

1. **Build and launch:** Running `godot --headless --path /workspace/game --quit-after 5` exits with code 0 and no fatal errors. `[BUILD]`
2. **Player-paced reading:** From the title, the player can begin the authored opening and advance readable, speaker-identified lines one beat at a time by click or key. Text reveals progressively and is not dumped or auto-scrolled. Journey backgrounds and visible character/spirit art accompany the prose. `[M1, A2, A4]`
3. **Three-way bargains:** At each spirit encounter, Bind, Refuse, and Deceive (or clear contextual equivalents) are presented. A selection visibly highlights, receives a distinct authored response, and moves the story forward according to that decision. `[M2, V2]`
4. **Visible persistent pacts:** Binding a spirit adds its named icon, sigil, or portrait to the carried-pact roster with animated feedback; refusing does not. The roster remains available and accurate throughout the route. `[M3, V1, V2]`
5. **Earlier choices matter later:** A later scene demonstrably changes because of an earlier pact—for example, a returning spirit or faction reacts to the player's company, or a choice is unlocked or blocked. The difference is based on accumulated state and changes more than one isolated line. `[M4, D2]`
6. **Connected replayable loop:** A player can traverse title → opening → multiple encounters → ending, stop on the styled ending screen, and use an in-game control to return or replay with reset state, without relaunching. `[M5, V3]`
7. **Distinct spirits:** Normal play introduces at least the hearth-spirit, proud beast, and whispering demon. They have visibly different art and individually identifiable names, voices, temperaments, powers, prices, and loyalties. `[D1, A2]`
8. **Narrative breadth:** The route contains several distinct encounters or chapters, varied dilemmas, and at least one returning character or faction. Prose is sustained, authored, atmospheric, and communicates pact costs and escalating consequences. `[D4, D5]`
9. **Divergent playthroughs:** Alternate pact paths expose at least two materially different downstream outcomes, such as different available choices, scenes, character participation, confrontations, or ending routes. `[D2, M4]`
10. **Multiple endings:** Normal play can reach Crowned Among Monsters, Champion of the Unbound, Betrayer Alone, and Peacemaker Between Worlds through different accumulated choices. Each conclusion has outcome-specific prose and visuals and names the summoner's fate. At least two can be demonstrated through visibly different complete routes. `[D3]`
11. **Stable readable layout:** At 1280×720, speaker, current dialogue, all offered choices, pact roster, and essential navigation controls are legible and do not overlap or clip. `[V1]`
12. **Clear phases and feedback:** Title, encounters, choices, transitions, and endings are visually distinguishable. Advancing, selecting, binding, changing scenes, and reaching an ending each cause immediate, understandable visual feedback. `[V2, V3]`
13. **Authored presentation:** All principal screens use a coherent fantasy-journey palette, typography, ornamented UI, and pact imagery. Encounter backgrounds and spirit portraits are real illustrated or pixel-art assets rather than primitive stand-ins, and no raw default Godot interface dominates the presentation. `[A1, A2, A3]`
14. **Presentation motion:** Progressive text, scene/spirit transitions, and a pact-binding flourish are visibly animated and support the ritual journey atmosphere. `[A4]`
