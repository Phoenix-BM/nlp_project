# Overview

**Grim Fable** shall be a complete, replayable dark-fairytale visual novel built in Godot 4 for a 1280×720 presentation. The player inhabits the protagonist of a recognizable storybook premise and changes the tale through reading, examining illustrated scenes, gathering clues, judging characters, and making consequential choices. The experience shall resemble a haunted illustrated book: prose, character portraits, backgrounds, investigation targets, choice menus, and ending presentations shall share one authored visual language.

The playable vertical slice shall contain enough varied material to establish a world rather than repeat one encounter. It shall include several playable chapters or distinct character situations, each with its own setting, character voice, dilemma, and concealed truth. These sections shall form a connected narrative in which discoveries and decisions can affect later sections.

## Game Purpose

The game shall fulfill the fantasy of rewriting a familiar fairy tale whose apparent moral and roles cannot be trusted. It shall initially establish a recognizable bedtime-story situation, then progressively expose contradictions, questionable motives, and darker consequences. The primary loop is: read paced prose, examine visible scene details, gather and interpret clues, choose a course of action, observe lasting consequences, and ultimately reach an ending caused by the player's path.

# Functional Requirements

## 1. Runtime and Complete Game Flow

- The implementation shall be a Godot 4 project located at `/workspace/game/` and shall launch without fatal errors using `godot --headless --path /workspace/game --quit-after 5`.
- A player shall be able to complete the entire loop without relaunching the executable: title screen → story → investigation and choices → ending → title screen or a fresh replay.
- The title screen shall display the styled game title, identify the work as a dark storybook tale, and provide an obvious control to begin.
- Starting a new playthrough shall initialize all playthrough-specific choices, clues, relationship values, route flags, and ending state. No state from the previous run may affect the new run unless an explicitly presented cross-playthrough feature is implemented.
- Every normal route shall lead to a reachable ending. Once an ending is reached, ordinary dialogue advancement shall stop and the ending interface shall offer an in-game replay or return-to-title control.

## 2. Story Presentation and Reading

- Story content shall be delivered as authored narration and character dialogue in discrete, player-advanced lines; it shall not appear as a full text dump or advance uncontrollably.
- Clicking the designated advance area or pressing a documented advance key shall reveal or complete the current line and then advance to the next line. The player shall be able to read at their own pace.
- Character dialogue shall identify the current speaker. Narration shall be visually distinguishable from spoken dialogue.
- Each story scene shall combine text with an illustrated background and, when characters are present, visible sprites or portraits. Scene changes and character entrances, exits, or reactions shall accompany the relevant prose.
- Text shall reveal progressively. If the player advances while text is still revealing, the current line shall first become fully visible rather than being unintentionally skipped.
- The prose shall sustain a dark-fairytale tone through concrete scene detail, character motives, escalation, and a narrative turn. Familiar benevolent or wicked roles shall be questioned through playable revelations rather than merely asserted in exposition.

## 3. Investigation and Clues

- At designated investigation beats, the game shall make it visually clear that the player may examine the scene before continuing or choosing.
- Illustrated scenes shall contain recognizable, visually grounded hotspots attached to meaningful props, environmental details, or characters. Hotspots shall not be represented solely by generic rectangles, question marks, or unrelated abstract markers.
- Selecting a hotspot shall produce a response specific to that detail, such as unique narration, a clue, a contradiction, or a character secret. Different hotspots shall not all return the same generic response.
- When an examination produces a discovery, the game shall visibly acknowledge and record it in a themed clue/knowledge display or equivalent persistent playthrough UI. Already collected discoveries shall remain identifiable and shall not be awarded repeatedly.
- Examination input shall not also advance ordinary dialogue or accidentally activate an obscured choice.
- The narrative shall contain multiple distinct discoveries across its scenes. At least one discovered clue shall have a demonstrable later effect by unlocking or altering a choice, changing dialogue or a character's disclosure, modifying a route, or making an ending reachable.
- A player who skips optional examination shall remain on a valid route, but shall miss at least one informed option, revelation, or outcome available to a curious player.

## 4. Choices and Immediate Feedback

- At key decision points, progression controls shall yield to a choice menu containing at least two clearly distinguishable, selectable options.
- Choice wording shall communicate materially different intentions, such as whom to trust, what truth to reveal, or which path to take. Options shall not be cosmetic paraphrases that immediately produce identical content.
- Hovering or focusing a choice shall visibly highlight it. Selecting a choice shall give immediate visual acknowledgement before the resulting story beat begins.
- Choice availability or wording may depend on recorded clues and prior state. A locked or unavailable clue-dependent choice shall either be absent or clearly shown as unavailable without permitting selection; an available clue-dependent choice shall make its connection to acquired knowledge understandable.
- Each major choice shall produce an observable authored consequence in a subsequent scene, reaction, revelation, route, or ending. At least some options shall expose the player to visible risk, harm, loss of trust, a closed path, or a darker outcome.

## 5. Persistent State and Branching

- The game shall maintain playthrough state for relevant discoveries, decisions, trust or suspicion, relationship/route values, and consequential flags.
- Earlier state shall affect later content beyond the immediately following line. Examples include a character confiding or refusing, altered narration, a route opening or closing, a later choice appearing, or a different ending becoming eligible.
- The narrative shall provide at least two materially different playable routes. Each route shall contain more than a one-line variation and shall differ through scenes, events, revelations, character behavior, or sustained route state.
- Branches may reconnect only where prior state continues to change later content; they shall not erase the consequence of earlier decisions by immediately returning to identical progression.
- Consequences shall be shown in the story, not represented only by a hidden or visible numeric counter. Returning characters or recurring situations shall acknowledge relevant earlier actions.

## 6. Narrative Breadth and Endings

- The complete slice shall present several recognizable fairy-tale chapters, situations, or distinct characters rather than one short repeated scene. Each shall supply playable content with a distinct voice, dilemma, and dark secret.
- The story shall include a familiar opening, mounting contradictory evidence, consequential decisions, and a payoff that recasts the apparent truth of the tale.
- The game shall contain at least two genuinely distinct endings reachable through different combinations of choices and/or discoveries. Their outcomes shall differ materially, such as a false happy ending, grim reckoning, hidden truth uncovered, or quiet escape.
- Each ending shall be an authored conclusion that states or clearly dramatizes what occurred, names the ending or the nature of the outcome, and ties the result to the player's decisions and knowledge.
- An ending shall have its own styled presentation and shall be unmistakably different from an ordinary scene or dialogue beat.

## 7. Interface, Visual Direction, and Feedback

- All critical content shall remain legible and within the viewport at 1280×720. Dialogue, speaker name, choices, clue feedback, and navigation controls shall not overlap or clip.
- The player shall be able to distinguish title, ordinary reading, investigation, choice, transition, and ending states through layout, labels, animation, or framing.
- The art direction shall be consistently dark-storybook across the title, playable scenes, UI, and endings, using a deliberate palette, typography, ornament, and framing. Primary screens shall not resemble Godot debug UI or rely on default widget styling.
- Backgrounds shall be illustrated or pixel-art storybook scenes that establish place and mood. Present characters shall use illustrated sprites or portraits with recognizable identities; flat geometric placeholders, bare colored backdrops, and simple shape-based figures do not satisfy this requirement.
- Dialogue frames, speaker plates, choice menus, clue/knowledge panels, title controls, and ending controls shall use cohesive themed styling, including ornamented or illustrated frames and styled typography.
- Player actions shall create immediate visible feedback. Advancing shall change the line, speaker, portrait, scene, or state; discoveries shall show recorded status; and selected choices shall be acknowledged.
- Scene and state transitions shall use suitable motion such as fades or slides. Choice menus and endings shall animate into view, and the presentation shall include at least one continuing atmospheric effect such as subtle background motion, particles, mood-light movement, character idle motion, or an animated title.
- Animation shall support readability: it shall not prevent input indefinitely, obscure text, or make choices difficult to select.

# Acceptance Criteria

The implementation is acceptable when all of the following can be demonstrated through ordinary in-game play:

1. The project passes the specified headless launch command with exit code 0 and no fatal errors.
2. At 1280×720, a styled title screen starts a playable tale; dialogue and narration advance one readable line at a time under player control, with clear speakers, illustrated settings, and visible characters.
3. A scene enters a recognizable investigation state. The player can select at least two visually grounded details, receive different responses, and see a discovery recorded in the themed interface.
4. At least one later line, choice, route, or ending visibly changes because a specific clue was collected; playing without that clue produces the corresponding different state while remaining completable.
5. A key decision offers at least two highlighted/selectable options, visibly acknowledges the selection, and leads to authored content consistent with that option.
6. An early choice is remembered past its immediate response and changes later dialogue, trust, option availability, route content, or an ending.
7. Two playthroughs can demonstrate at least two sustained, materially different routes containing different events, scenes, revelations, or character behavior rather than a single-line detour.
8. The playable content spans several chapters or distinct character situations with different voices, dilemmas, and secrets, while remaining part of a coherent dark-fairytale narrative.
9. Risky or cruel choices can produce visible adverse consequences, and the writing clearly subverts the initially familiar storybook assumptions.
10. At least two materially different authored endings are reachable through different play paths. Each appears on a dedicated ending presentation and communicates how the player's choices or discoveries caused the outcome.
11. From every demonstrated ending, the player can return to the title or begin a clean new playthrough through in-game UI without restarting the executable.
12. Throughout the loop, themed art and UI remain coherent and legible, critical content is not clipped, and progressive text, transitions, menu animation, and atmospheric motion prevent the presentation from consisting solely of static hard cuts.
