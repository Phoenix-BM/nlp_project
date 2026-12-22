# Overview

## Game Purpose

Open-World Archaeology is a complete, playable 2D Godot 4 micro-game about exploring remote ruins, excavating buried artefacts, deciphering inscriptions, surviving environmental hazards, and building a museum collection. The intended experience is one of patient revelation and calculated risk: deeper layers contain rarer, more fragile finds, while careless tool use and site-specific dangers can damage discoveries or force the archaeologist to retreat.

The game shall provide one uninterrupted progression loop: enter from a styled title screen, explore a multi-biome world, excavate and discover an artefact, return to the museum, earn research points, and spend or apply those points to unlock a new site or improve an excavation tool. All parts of this loop shall be reachable through in-game controls and interfaces without restarting the executable.

# Functional Requirements

## Application, Entry, and Navigation

- **FR-01 — Executable project:** The delivered Godot 4 project shall launch successfully from `/workspace/game/` with `godot --headless --path /workspace/game --quit-after 5`, exit without fatal errors, and support normal interactive play.
- **FR-02 — Title screen:** Initial launch shall show a styled title screen containing the game name and an obvious start control. Its authored artwork, typography, palette, and motion shall establish a mysterious archaeological setting using elements such as torchlit stone, weathered maps, drifting sand, or glyphs; it shall not be an unstyled default Godot interface.
- **FR-03 — Connected navigation:** Starting an expedition shall enter the overworld. In-game controls shall allow the player to enter dig sites, return from sites to the overworld or base camp, open the museum, and resume exploration. Scene changes shall use a brief fade or slide rather than an instantaneous cut.
- **FR-04 — Persistent run state:** Collected artefacts, research points, solved chambers, tool improvements, and unlocked sites shall remain available while navigating among gameplay scenes during the current run.

## Overworld and Biomes

- **FR-05 — Open world:** The overworld shall allow the archaeologist to travel between the base camp and at least four dig-site biomes. Any site that is currently unlocked shall be freely revisitable without restarting the game.
- **FR-06 — Required biomes:** The four required biomes are a desert temple, jungle ruin, underwater site, and mountain tomb. Each shall have a distinct palette, terrain texture, backdrop, ambient mood, and illustrated environmental details: respectively desert/stone and sand, moss/vines, water/coral or sunken architecture, and ice/snow.
- **FR-07 — Site identity:** On entering or approaching a site, the game shall clearly display its biome or site name and visually communicate whether it is available or locked. Research progression shall unlock at least one previously unavailable site.
- **FR-08 — Ambient life:** Each biome shall contain continuous or recurring ambient animation appropriate to it, such as drifting sand, swaying vines, bubbles or moving water, and falling snow.

## Player Status and HUD

- **FR-09 — Readable HUD:** During exploration and excavation, a themed HUD shall display the active excavation tool, a health or safety gauge, the current biome/site name, and either collected artefact count, research points, or both. These elements shall occupy clear, non-overlapping regions and remain legible against every biome.
- **FR-10 — Safety outcomes:** Hazard effects shall reduce the safety gauge. When the gauge reaches zero, the current expedition shall end or the player shall be forced to retreat to a safe location; the game shall communicate this outcome and permit continued play without an executable restart. Already catalogued finds shall not silently disappear.

## Excavation Tools and Material Removal

- **FR-11 — Tool set:** Dig sites shall provide at least three immediately switchable excavation tools: brush, trowel, and pickaxe. The active tool shall have a persistent on-screen indicator and a visually distinct authored icon or sprite; the excavation cursor shall also reflect the selected tool.
- **FR-12 — Differentiated behavior:** Each tool shall remove material with observably different speed, power, or precision. The brush shall be the most precise and appropriate near fragile finds, the trowel shall handle packed earth at moderate speed and risk, and the pickaxe shall remove solid material fastest while creating the greatest risk of artefact damage. The tools shall not be functionally identical.
- **FR-13 — Targeted digging:** A player excavation input shall act on a visible targeted portion of the dig area. Valid actions shall produce immediate dust/debris or strike feedback; invalid or already-cleared targets shall not award discoveries or remove unrelated material.
- **FR-14 — Layered depth:** Every excavation area shall show multiple material layers. Removing material shall progressively change colour, texture, and/or opacity so the current depth and cleared regions are visually apparent. Layer artwork shall include authored surface detail such as cracks, carvings, roots, moss, or coral rather than plain rectangles.
- **FR-15 — Progressive reveal:** Artefacts shall be placed at defined depths and initially concealed. Excavation shall expose an edge or portion before full extraction; an artefact shall never jump directly from fully hidden to collected. Layer removal and reveal changes shall animate over multiple frames.
- **FR-16 — Fragility and depth:** Rare finds shall generally occur deeper than common finds and require careful tool choice. Using excessive force on an exposed fragile artefact shall visibly damage or destroy it, prevent an undamaged collection result, and clearly explain what happened.
- **FR-17 — Excavation readability:** Material layers, tool cursor, possible artefact glimmers/edges, and hazard warnings shall differ in both colour and silhouette sufficiently for the player to distinguish them during play.

## Artefacts and Discovery

- **FR-18 — Artefact catalogue:** The game shall contain at least six distinct artefact types, including examples equivalent to pottery shards, golden idols, stone tablets, jewellery, bone fragments, and ancient coins. Every type shall use a different authored sprite or illustration, not one shared sprite or a mere colour swap.
- **FR-19 — Metadata:** Every collectible artefact shall have a name, rarity tier spanning a system from common through legendary, culture and/or era classification, and a short historical description.
- **FR-20 — Discovery presentation:** Fully uncovering an intact artefact shall trigger an animated highlight or glow and a discovery view that presents its sprite, name, rarity, and historical description before or as it is added to the collection.
- **FR-21 — Reward uncertainty:** Sites shall contain discoveries of different rarity and shall not expose the full identity of a buried find before it has been sufficiently uncovered. Deeper or sealed areas shall provide better odds or a guarantee of rare finds.

## Inscription Puzzles and Sealed Chambers

- **FR-22 — Puzzle gates:** At least two sites shall contain a sealed chamber or passage gated by an interactive inscription puzzle. A chamber shall remain visibly sealed until its associated puzzle is solved.
- **FR-23 — Puzzle variety:** The game shall implement at least two mechanically distinct puzzle types selected from symbol matching, ring rotation, pattern tracing, or sequence recall. The two types shall require different player interactions, use distinct authored symbol/puzzle artwork, provide visible state changes for manipulation, and have an objectively checkable solution.
- **FR-24 — Puzzle correction:** An incomplete or incorrect puzzle state shall leave the chamber sealed and permit further attempts; it shall not falsely award the chamber reward.
- **FR-25 — Unlock feedback:** Solving a puzzle shall trigger a visible multi-frame seal-breaking or door-opening animation, with fitting rumble/particle feedback, and reveal a traversable passage or chamber. The revealed area shall contain a guaranteed rare artefact or a new explorable wing.

## Environmental Hazards

- **FR-26 — Biome hazards:** Every required biome shall have a distinct gameplay hazard: desert sandstorms obscure visibility, jungle floors collapse or become unsafe underfoot, underwater oxygen continuously depletes while submerged, and mountain avalanches threaten the player. These shall affect play rather than serve as decoration.
- **FR-27 — Different behaviors:** At least two hazard types shall be observably mechanically different—for example, an oxygen timer applies continuous pressure while a collapse or avalanche is a spatially avoidable event. Hazards shall either reduce safety on contact/expiration or force retreat.
- **FR-28 — Warning and impact feedback:** Imminent hazards shall display a legible warning before avoidable damage. A damaging event shall update the safety gauge and produce a visible flash, shake, environmental effect, or combination thereof.
- **FR-29 — Excavation impact:** Hazards shall meaningfully change excavation decisions by obscuring the dig area, limiting safe time, making positions unsafe, interrupting digging, or forcing retreat. At least one item of scavenged or research-unlocked safety gear or tool improvement shall help the player push farther on a later expedition.

## Museum, Research, and Progression

- **FR-30 — Museum display:** Base camp shall contain a museum tent or collection screen with authored shelves or pedestals. Every intact collected artefact shall appear there with its own sprite and a readable label; empty collection capacity may be visibly represented before discoveries.
- **FR-31 — Collection inspection:** The player shall be able to inspect a collected item to view its name, rarity, culture/era, and historical description.
- **FR-32 — Organization:** The collection shall provide an explicit view, grouping, sorting, or arrangement by at least one of culture, era, or rarity. The chosen organization and the artefacts within it shall be visually apparent.
- **FR-33 — Research rewards:** Discoveries and/or meaningful museum arrangements shall award a visible, deterministic number of research points. The museum shall show the current total and communicate points gained.
- **FR-34 — Unlock effects:** Research points shall be usable by or automatically applied through a clear progression interface to unlock at least one improved tool or safety capability and at least one new dig site/content area. Locked items shall show their requirement; successful unlocks shall visibly change availability or capability and persist for the run.
- **FR-35 — Museum growth feedback:** Adding or arranging a display shall animate over multiple frames and visibly make the museum fuller, so successive expeditions chart the player’s growing historical timeline.

## Visual and Interaction Quality

- **FR-36 — Authored visual assets:** The player avatar, three tools, six artefact types, puzzle elements, excavation layers, biome environments, museum furniture, HUD, and title screen shall use coherent illustrated, pixel-art, or hand-drawn assets. Core content shall not be represented solely by ColorRects, untextured primitives, programmatic solid fills, text labels, or default Godot widgets.
- **FR-37 — Visual language:** All scenes and interface elements shall share a consistent earthy, ancient visual language while retaining the biome distinctions. The presentation shall avoid placeholder art, incompatible asset styles, and default grey UI.
- **FR-38 — Animation and feedback:** Tool strikes, dust, layer removal, progressive artefact reveal, discoveries, puzzle manipulation, chamber opening, hazard activity/impact, museum placement, ambient effects, and scene transitions shall visibly animate. State-changing elements shall use multi-frame animation or eased tweening rather than snapping in a single frame.
- **FR-39 — Input affordance:** Every actionable control shall have a visible themed affordance or instruction. Tool switching, digging, puzzle manipulation, travel, collection inspection, purchasing/unlocking, retreating, and returning to exploration shall be operable through the game UI or documented gameplay inputs.

# Acceptance Criteria

- **AC-01 (BUILD, FR-01):** Running `godot --headless --path /workspace/game --quit-after 5` exits with code 0 and reports no fatal errors.
- **AC-02 (V4, FR-02–FR-03):** Launch shows a polished archaeology-themed title screen with the game name, authored art, and a working start control; starting transitions into the overworld with a fade or slide.
- **AC-03 (M5, FR-03–FR-04, FR-20, FR-30, FR-33–FR-34):** In one executable session, a tester can complete the chain title → overworld → dig site → excavation → artefact discovery → museum return → research award → new site or capability unlock, using only available in-game controls.
- **AC-04 (D1, FR-05–FR-08):** A tester can visit and revisit desert temple, jungle ruin, underwater site, and mountain tomb. Each has different authored terrain and backdrop assets, environmental details, palette, and ambient animation, rather than labels or colour swaps alone.
- **AC-05 (M1, FR-11–FR-13):** Brush, trowel, and pickaxe can each be selected during excavation; the HUD and cursor immediately identify the selection, and observed removal speed/power/precision differs among all three.
- **AC-06 (M2, V2, FR-14–FR-17):** Excavating visibly removes textured layers and communicates depth. A buried artefact is seen partially before extraction, and its edge remains distinguishable from layers, cursor, and warnings.
- **AC-07 (D2, FR-18–FR-21):** At least six named artefact types have non-shared authored sprites, rarity classifications from common through legendary, and historical descriptions visible on discovery. At least one artefact requires a deeper, careful excavation.
- **AC-08 (M3, D5, FR-22–FR-25):** At least two puzzles require different interactions. Incorrect states remain retryable and sealed; correct states visibly animate a seal or door opening and expose a passage, rare artefact, or new wing.
- **AC-09 (M4, D4, FR-09–FR-10, FR-26–FR-29):** All four biomes exhibit their specified distinct hazard. At least two hazards demonstrate different mechanics, reduce the visible safety gauge or force retreat, change excavation pressure, and show warning and impact feedback.
- **AC-10 (D3, FR-30–FR-35):** Every collected intact artefact appears on an authored shelf or pedestal with a label and inspectable metadata. The collection can be organized by culture, era, or rarity; research points visibly increase and cause both a tool/safety improvement and a content/site unlock.
- **AC-11 (V1, FR-09):** At a gameplay glance, the active tool, safety gauge, current location, and artefact count or research total are all visible, themed, legible, and non-overlapping.
- **AC-12 (V3, A4, FR-03, FR-20, FR-25, FR-28, FR-35, FR-38):** Excavation strikes emit effects, removed layers animate, discoveries glow, puzzle pieces move, chamber doors animate, hazard hits flash or shake, museum placement animates, ambient effects remain active, and scene transitions are not instant cuts.
- **AC-13 (A1–A3, FR-06, FR-11, FR-18, FR-23, FR-30, FR-36–FR-37):** Inspection of the title, player, environments, tools, artefacts, puzzles, museum, and HUD finds coherent authored sprite/illustration assets with surface detail and no reliance on unthemed placeholder rectangles or raw default UI for the scored presentation.
- **AC-14 (FR-10, FR-13, FR-16, FR-24, FR-34):** Boundary behavior is explicit and recoverable: empty safety forces a communicated retreat, cleared ground cannot yield duplicate discoveries, excessive force can damage a fragile find with feedback, wrong puzzle attempts can be retried, and unaffordable unlocks remain locked with their requirement shown.
