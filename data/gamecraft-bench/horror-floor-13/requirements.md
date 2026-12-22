# Overview

**Horror Floor 13** shall be a complete, playable Godot 4 micro-game located at `/workspace/game/`. The game shall present a connected horror experience in which the player serves as the operator of an elevator in a cursed thirteen-floor building. Passengers enter, state a destination, and force the player to decide whether to honor or reject the request by choosing a floor. Each trip reveals a self-contained horror vignette, while accumulated choices progressively corrupt the building and make the elevator less reliable. The game culminates at forbidden Floor 13, where the player's cumulative treatment of passengers determines the ending.

The game shall use a coherent dark art-deco or gothic visual language throughout. Its palette shall emphasize shadow and aged brass, and its elevator, characters, floor scenes, and interface shall appear deliberately illustrated and themed rather than composed of default Godot controls or untextured placeholder shapes.

## Game Purpose

The player's goal is to operate the cursed elevator, interpret passenger requests, decide where to take each passenger, and retain control as the building becomes increasingly hostile. The central tension shall come from deciding whether a passenger can be trusted, whether a requested floor is safe, and whether disobedience is worth the resulting corruption. The player shall be able to complete the entire experience—from title screen through Floor 13 and an ending—without restarting the application.

# Functional Requirements

## 1. Application and Game Flow

- **FR-1.1:** The project shall run under Godot 4 and launch without fatal errors.
- **FR-1.2:** On launch, the game shall display the title screen rather than entering gameplay directly.
- **FR-1.3:** The playable flow shall be: title screen; passenger arrival; passenger request; player floor selection; elevator ride; floor arrival and door opening; floor vignette; passenger reaction; next passenger; progressively stronger malfunctions; Floor 13 climax; choice-dependent ending.
- **FR-1.4:** Every transition in the playable flow shall be functional and reachable in one application session.
- **FR-1.5:** During a passenger encounter, the game shall visibly communicate the current phase so that the player can distinguish awaiting a request, choosing a floor, traveling, viewing a floor, and resolving a consequence.

## 2. Title Screen

- **FR-2.1:** The title screen shall display the name **Horror Floor 13** in brass-styled or art-deco lettering.
- **FR-2.2:** The title screen shall use a non-default illustrated or textured backdrop depicting an elevator panel, dark elevator shaft, or building facade.
- **FR-2.3:** A visible Play control shall be styled as an elevator door-close button.
- **FR-2.4:** Activating Play shall begin the elevator sequence through an animated fade or comparable gradual transition; it shall not hard-cut to gameplay.

## 3. Elevator Interface and Operation

- **FR-3.1:** The main gameplay view shall depict a detailed elevator interior containing, at minimum, animated doors, a floor-selector panel, a current-floor indicator, and a small shaft window.
- **FR-3.2:** The floor-selector panel shall provide selectable floor-number controls that allow the player to choose a destination.
- **FR-3.3:** A valid floor selection shall initiate a travel sequence unless a malfunction alters the command.
- **FR-3.4:** Travel shall be visibly represented by both a changing floor counter or indicator and scrolling/moving scenery in the shaft window.
- **FR-3.5:** Elevator doors shall close before travel and open after arrival using smooth multi-frame animation or tweening.
- **FR-3.6:** Floor selection shall be disabled or ignored while the elevator is already traveling or while an arrival sequence is resolving, preventing overlapping trips.
- **FR-3.7:** The game shall visibly identify the floor on which the elevator actually arrives, including when that floor differs from the player's selection.

## 4. Passengers and Requests

- **FR-4.1:** Passengers shall enter and leave the elevator with smooth animated movement rather than appearing or disappearing in one frame.
- **FR-4.2:** Each passenger shall state a specific requested floor through readable on-screen dialogue, a speech bubble, or equivalent text before the player selects a destination.
- **FR-4.3:** The player shall be able to comply by selecting the requested floor or refuse/misdirect the passenger by selecting a different floor.
- **FR-4.4:** The game shall include at least three visually distinct passenger types, each represented by a recognizable, unique sprite or illustration:
  - a normal passenger with ordinary appearance and behavior;
  - an unsettling passenger with an impossible feature or presentation, such as extra eyes, sprite flicker, or backward speech;
  - a hostile passenger whose dialogue or demeanor is threatening and whose request presents danger.
- **FR-4.5:** Passenger dialogue, animation, or visual effects shall communicate the passenger's distinct demeanor.
- **FR-4.6:** On arrival, the passenger shall visibly react to whether the actual destination matches the request. Compliance and refusal/misdirection shall produce distinguishable reactions.
- **FR-4.7:** A passenger's resolution shall complete before the next passenger enters.

## 5. Floor Vignettes

- **FR-5.1:** Opening the elevator doors shall reveal a floor-specific illustrated horror vignette rather than only the elevator interior.
- **FR-5.2:** The game shall contain at least five distinct visitable floor vignettes with different compositions, motifs, and visual themes. The required set is:
  - an infinite hotel hallway;
  - an office whose occupants are frozen;
  - a ballroom with no floor;
  - a flooded basement;
  - a mirror room.
- **FR-5.3:** Every required vignette shall include a brief player-triggered interactive element. The interaction shall cause an observable response within that vignette, such as changing part of the scene, revealing information, triggering motion, or advancing its encounter.
- **FR-5.4:** Vignette interactions shall be discoverable through a visible control, prompt, highlighted object, or other clear affordance.
- **FR-5.5:** The reveal and dismissal of each vignette shall use a smooth animation, tween, or fade rather than a one-frame swap.
- **FR-5.6:** After a vignette and passenger reaction resolve, the game shall return control to the elevator loop and introduce another passenger unless the Floor 13 climax has begun.

## 6. Malfunctions and Escalation

- **FR-6.1:** The elevator shall malfunction during play, and malfunction frequency or severity shall increase as the run progresses and/or corruption rises.
- **FR-6.2:** Malfunctions shall make elevator operation observably unreliable and require the player to adapt. The implemented malfunction set shall include multiple behaviors drawn from the following:
  - cabin lights flicker or dim;
  - floor buttons rearrange their positions;
  - the floor indicator spins, glitches, or temporarily displays incorrect values;
  - the elevator travels to a floor other than the selected floor.
- **FR-6.3:** Every malfunction shall have a visible effect; a malfunction may not exist solely as an internal state change.
- **FR-6.4:** Button rearrangement shall preserve the player's ability to identify the displayed floor labels and make a new choice.
- **FR-6.5:** Indicator corruption shall not prevent the game from ultimately communicating the elevator's actual arrival floor.
- **FR-6.6:** Malfunction effects shall animate over multiple frames. Light flicker, indicator distortion, and control movement shall not be instantaneous state swaps.

## 7. Choices, Corruption, and Consequences

- **FR-7.1:** The game shall maintain a cumulative building-corruption or descent state across passenger encounters.
- **FR-7.2:** A persistent, visible corruption/descent indicator shall communicate that state to the player during gameplay.
- **FR-7.3:** Delivering a passenger to a floor other than the requested floor shall change the cumulative state and produce visible hostile feedback from the passenger, elevator, or building.
- **FR-7.4:** Refusing or otherwise failing a passenger request shall likewise have a visible consequence and influence the building's cumulative state.
- **FR-7.5:** As the cumulative state worsens, the building shall visibly become more hostile through escalating malfunctions, environmental corruption, impossible floor indications or appearances, and/or forced downward movement toward Floor 13.
- **FR-7.6:** Impossible floors or corrupted floor states that emerge as consequences shall be visibly differentiated from the normal numbered floors.
- **FR-7.7:** Player choices and their accumulated consequences shall persist until the run reaches an ending.

## 8. Floor 13 and Endings

- **FR-8.1:** Floor 13 shall exist as the forbidden final location and serve as the game's climax.
- **FR-8.2:** Floor 13 shall be reached through the connected game progression after passenger choices and escalating corruption; reaching it shall not require restarting the application.
- **FR-8.3:** Arrival at Floor 13 shall include animated elevator movement, animated door opening, and a distinct climax reveal.
- **FR-8.4:** The outcome at Floor 13 shall be selected from the player's cumulative passenger-handling history or corruption/descent state.
- **FR-8.5:** At least two materially distinct endings shall be reachable through different patterns of player choices.
- **FR-8.6:** Each ending shall visibly communicate its outcome and differ in content, not solely in an internal flag or identical screen with an unchanged message.
- **FR-8.7:** Ending sequences shall use smooth animation and/or fades rather than instantaneous cuts.

## 9. Visual Presentation and Feedback

- **FR-9.1:** The elevator interior shall use detailed, textured surfaces and visible architectural features; it shall not be a uniform color fill.
- **FR-9.2:** Passenger art shall remain legible against the elevator background and shall not use solid-color primitives as final character art.
- **FR-9.3:** Floor vignettes shall use illustrated backgrounds unique to their scenes.
- **FR-9.4:** Floor buttons, dialogue, indicators, prompts, and other primary interface elements shall use themed frames, typography, colors, and interaction states rather than raw default Godot widgets.
- **FR-9.5:** The palette and rendering style of the title screen, elevator, passengers, floor scenes, interface, climax, and endings shall remain visually coherent, emphasizing brass, darkness, and art-deco or gothic motifs without unrelated bright or stylistically incompatible assets.
- **FR-9.6:** Interactive controls shall provide visible response to activation, such as depression, illumination, focus change, or another themed state change.
- **FR-9.7:** Elevator movement, door movement, passenger entry/exit, malfunction effects, vignette reveals, ending sequences, and major scene transitions shall each be shown through smooth multi-frame animation, tweening, or fades.

# Acceptance Criteria

- **AC-BUILD (Build):** Running `godot --headless --path /workspace/game --quit-after 5` exits with code 0 and reports no fatal error.
- **AC-M1 (Elevator operation):** From gameplay, selecting a floor closes the doors with animation, starts a ride in which the floor indicator changes and the shaft view scrolls, and ends with animated doors opening at a visibly identified arrival floor.
- **AC-M2 (Passenger choice):** A passenger visibly enters, presents a readable request for a specific floor, and reacts differently when the player selects the requested floor versus a different floor.
- **AC-M3 (Progressive malfunction):** During a complete run, multiple visible malfunctions occur, controls do not always behave reliably, and malfunctions become more frequent or severe later in the run than at its beginning.
- **AC-D1 (Floor content):** The player can visit at least five visually distinct vignettes: infinite hotel hallway, frozen office, floorless ballroom, flooded basement, and mirror room. Each provides a clear interactive affordance whose activation visibly affects or advances the scene.
- **AC-D2 (Passenger variety):** A complete run exposes at least three unique passenger sprites and behaviors: one normal, one visibly unsettling, and one hostile or threatening.
- **AC-D3 (Persistent consequences):** Refusing or misdirecting passengers visibly increases hostility or descent, updates a persistent corruption/descent indicator, and contributes to impossible floors, stronger malfunctions, environmental corruption, or movement toward Floor 13.
- **AC-D4 (Choice-dependent endings):** Floor 13 is reachable as the climax, and at least two visibly distinct endings can be produced by completing runs with different cumulative passenger choices.
- **AC-V1 (Connected encounter loop):** Without a broken transition, the player can observe the full sequence: passenger enters; request appears; player selects a floor; elevator visibly travels; doors reveal a vignette; passenger reacts; another passenger enters.
- **AC-V2 (Connected game loop):** Without restarting the application, the player can move from the title screen through elevator operation, passenger management, multiple floor visits, increasing malfunctions, Floor 13, and an ending.
- **AC-A1 (Title presentation):** Launching the game displays a non-default dark elevator/building-themed title screen with brass or art-deco **Horror Floor 13** lettering and a working door-close-styled Play control.
- **AC-A2 (Coherent style):** All visible screens use a consistent dark art-deco or gothic style with a moody brass-and-shadow palette and no conspicuous default, unrelated, or clashing assets.
- **AC-A3 (Finished art and UI):** The elevator contains textured detail, each passenger is a recognizable illustrated sprite, each vignette has a distinct illustrated background, and all primary controls and displays are visibly themed rather than default Godot widgets.
- **AC-A4 (Animation polish):** Door opening/closing, travel, passenger entry/exit, malfunction effects, vignette reveal/dismissal, ending presentation, and scene transitions all unfold over multiple frames; title/game, vignette, and ending transitions use a brief fade or comparably smooth transition with no hard cuts.
