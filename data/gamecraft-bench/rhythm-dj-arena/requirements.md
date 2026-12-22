# Overview

Rhythm DJ Arena is a complete, playable Godot 4 micro-game in which two musical fighters compete on a neon club stage. Rhythm performance directly powers combat: each side plays a simultaneous three-lane note highway, accurate and consecutive hits build charge, and stored charge is spent on musical projectiles. The defender can evade or counter an incoming attack with a correctly timed input; otherwise the attack removes health. A match is won by taking two rounds in a best-of-three contest.

The game shall provide a polished, continuous experience comprising a title screen, character selection, versus combat, between-round results, match results, and either return-to-menu or arcade progression. It shall include four playable fighters representing electronic, rock, jazz, and hip-hop styles, plus an arcade ladder of at least five increasingly difficult AI opponents.

## Game Purpose

The game shall deliver the fantasy that musical mastery produces combat power. The player must be able to understand and influence both halves of the contest: timed note hits improve combo and charge, charge enables attacks, stronger performance produces visibly stronger attacks, and timed defensive actions prevent damage. The result shall feel like a cohesive neon DJ battle rather than an abstract rhythm test or an unstyled prototype.

# Functional Requirements

## 1. Project and Startup

- The game shall be implemented as a Godot 4 project located at `/workspace/game/` in its evaluation environment.
- The project shall launch successfully with `godot --headless --path /workspace/game --quit-after 5`, exit with code 0, and produce no fatal errors.
- The initial interactive screen shall be the title screen, not gameplay.
- All required screens and game states shall be reachable within one running session; progress through the principal game loop shall not require restarting the application.

## 2. Visual and Presentation Direction

- Every screen shall use one coherent authored visual language based on a vibrant neon music-club or concert-arena theme.
- The arena background shall be illustrated and shall visibly depict stage, club, lighting, speaker, crowd, DJ, or related musical-arena elements. A plain solid fill or default Godot background is not sufficient.
- Characters, note gems, projectiles, effect bursts, panels, buttons, health bars, charge meters, combo displays, and transitions shall use custom illustrated, pixel-art, textured, or sprite-based assets. They shall not be represented solely by untextured primitives, solid-color rectangles, default widgets, or plain text labels.
- Custom UI styling shall remain readable against the active background. Player and opponent information shall have clearly separated visual regions, consistent labels/icons, and sufficient contrast.
- Motion shall be continuous and visually polished. Note movement, hit bursts, charge filling, projectile travel, dodge effects, health depletion, screen transitions, round transitions, and character previews shall use multi-frame animation or interpolation rather than single-frame snapping or hard cuts.

## 3. Title Screen

- The title screen shall display the name “Rhythm DJ Arena” in prominent glowing, graffiti-inspired or equivalently themed lettering.
- It shall use a non-default illustrated neon club, stage-light, or musical-arena background.
- Animated equalizer bars shall be visible in the background.
- It shall provide an interactive Character Select or Play control that opens character selection.
- It shall provide a Versus Mode control. Versus mode shall start the character-selection flow for a standalone match against an AI opponent.
- It shall provide an Arcade Mode control. Arcade mode shall start the character-selection flow for the arcade ladder.

## 4. Character Roster and Selection

- The roster shall contain at least four player-selectable characters.
- The four required themes are electronic, rock, jazz, and hip-hop. Each character shall communicate a different one of these themes through name, silhouette, costume/equipment, palette, animation, and musical effects.
- Each character shall have a genuinely distinct authored sprite or illustration; palette swaps or identical shapes with different text labels are not sufficient.
- Each character shall play differently through a distinct move set. Differences shall include one or more of: unique attack types, charge gain/rate, attack parameters, or passive abilities.
- Selecting or focusing a character shall show:
  - the character's name and musical theme;
  - an animated sprite or multi-frame preview;
  - a readable move list describing that character's attacks or abilities; and
  - the character's relevant gameplay distinctions, such as attack behavior, charge speed, or passive effect.
- The player shall be able to confirm a character and proceed into the chosen game mode.
- The game shall select or present an AI opponent that is visually identifiable and distinct from the player's fighter.

## 5. Combat Screen Layout

- Combat shall show two simultaneous, clearly separated sides: one for the player and one for the AI opponent.
- Each side shall contain its own three-lane note highway, scrolling notes, judgement line, fighter, health bar, charge meter, combo state, and rhythm feedback.
- The player and AI highways shall remain active simultaneously during a round.
- The center or connecting arena space shall leave attacks visible throughout their travel from attacker to defender.
- Health and charge meters shall remain prominently visible and identifiable for both sides. The player must be able to assess both fighters' health, charge, current combo/state, and incoming attacks at a glance.
- The combat HUD shall identify the current round and the number of rounds won by each fighter.

## 6. Rhythm Note System

- Each highway shall have at least three input lanes.
- Notes shall spawn in lane-specific patterns and scroll continuously toward a clearly visible judgement line.
- Each player lane shall have a documented, visible keyboard binding. The player's timed press shall judge the nearest eligible note in that lane.
- A hit shall be evaluated by its timing offset from the judgement line and assigned one of three outcomes: Perfect, Great, or Miss.
- Perfect shall represent the tightest successful timing window; Great shall represent a wider successful timing window; a note outside the successful windows or allowed to pass shall be a Miss.
- Perfect, Great, and Miss shall each produce immediate, visually distinct feedback near the relevant highway. Perfect and Great shall also produce distinct hit effects at the judgement line.
- Perfect and Great shall increase the combo count; Miss shall break/reset the combo and shall not add charge.
- Successful hits shall add charge. The amount added shall scale with both accuracy and current combo length: Perfect shall grant more than Great under the same combo, and maintaining a higher combo shall increase charge earned relative to the same judgement at a lower combo.
- The charge meter shall visibly animate from its old value to its new value rather than jumping instantly.
- The AI shall visibly play and receive judgements on its own highway according to its configured skill level. Its successful rhythm actions shall charge its own attack meter.

## 7. Charge and Musical Attacks

- The player and AI shall each have a finite charge meter with at least one clearly marked attack threshold.
- When enough charge is available, an attack input shall spend the applicable charge amount and launch a musical attack. Attempting an attack without sufficient charge shall not launch it and shall provide brief visible feedback that charge is insufficient.
- Launching an attack shall produce a dramatic authored cue on the attacker, such as a character animation, stage flash, emission burst, screen accent, or combination of these, before or as the projectile begins moving.
- The launched attack shall remain visibly in transit across the arena until it hits, is dodged/countered, or otherwise resolves.
- The complete roster shall provide at least three distinct attack types, including equivalents of a bass wave, treble spike, and chord blast.
- The three attack types shall differ observably in all of the following dimensions:
  - authored silhouette/effect artwork;
  - travel speed; and
  - damage behavior, such as damage amount, number of hits/pulses, or impact pattern.
- Each attack shall be identifiable by appearance without relying only on its label or color.
- Stronger charge derived from higher combos shall produce a more powerful attack tier. A stronger tier shall cause greater damage or a stronger damage pattern and shall be visibly larger, more intense, more layered, or otherwise clearly more powerful than a lower tier.
- Spending charge shall visibly animate the meter downward and shall never reduce it below zero.

## 8. Defence, Dodge, Damage, and Health

- Each incoming attack shall create a readable defensive timing opportunity as it approaches the target.
- The player shall have a visible, documented defensive key binding. Pressing it within the valid arrival window shall dodge or counter the incoming attack.
- A successful dodge/counter shall negate all damage from that attack and shall show a clear authored evasion response, including a fighter animation and an effect at or around the avoided projectile.
- A defensive press outside the valid window shall not negate a subsequent hit from that attack.
- The AI shall also be capable of dodging/countering based on its configured difficulty.
- If an attack reaches a target without a successful defence, it shall resolve its defined damage and reduce that target's health.
- Health-bar depletion shall animate smoothly from the prior value to the new value and shall be accompanied by hit/impact feedback.
- Health shall be clamped between zero and its maximum value.
- When either fighter reaches zero health, note and combat resolution shall stop for that round, and the fighter with remaining health shall be declared the round winner.

## 9. Round and Match Structure

- A match shall use a best-of-three format: the first fighter to win two rounds wins the match.
- At the start of each new round, both fighters' health shall reset to the round maximum. Round-win totals shall persist for the duration of the match.
- After every non-final round, a brief animated interlude shall display the completed round's winner, the match score/round wins, and the upcoming round number/status.
- The tempo shall increase between successive rounds. The increased tempo shall produce denser or faster note patterns and faster overall combat pacing so that each later round is perceptibly more intense than the preceding round.
- The interlude shall communicate the tempo increase before the next round begins.
- When one fighter earns two round wins, the game shall show a match-winner screen identifying the winner and final round score.
- After a standalone versus match, the match-winner screen shall offer functional controls to return to the title/menu and to start another supported match flow.

## 10. Arcade Mode and AI Difficulty

- Arcade mode shall consist of a ladder of at least five AI opponent encounters.
- The ladder shall present at least five visually distinct AI opponents using authored character art; opponent identity shall not be conveyed solely through color swaps, primitive shapes, or text labels.
- Each ladder encounter shall use the same best-of-three round rules.
- The current opponent number and the player's progress through the ladder shall be displayed before or during each encounter.
- Difficulty shall escalate monotonically through the ladder. Later opponents shall use faster or denser note patterns and shall launch attacks more aggressively than earlier opponents.
- Escalation may additionally improve AI note accuracy, defensive timing, or combo retention, but these changes shall not replace the required note-speed/pattern and attack-aggression increases.
- Defeating a non-final opponent shall show the match result and provide a functional transition to the next opponent without returning to the title screen or restarting the game.
- Losing an arcade match shall show the loss and provide functional controls to retry or return to the menu.
- Defeating the fifth/final opponent shall complete the ladder and display a victory screen specific to the player's selected character. The screen shall use that character's identity, art/animation, and musical theme rather than a single generic victory presentation.
- The character-specific victory screen shall provide a functional return-to-menu control.

## 11. State Flow and Input Feedback

- The complete supported flow shall be: Title Screen → Character Select → Fight → Round Interlude (when another round is required) → Match Winner → Return to Menu, Next Arcade Opponent, or Arcade Victory as applicable.
- Every visible primary button shall respond to activation and lead to its labeled destination.
- Screen changes shall use animated fades, wipes, stage-light transitions, or equivalent themed motion; required transitions shall not be hard cuts.
- During gameplay, actionable lane, attack, and defence bindings shall be visible or taught before they are first required.
- Inputs that are temporarily unavailable because the round is over, a transition is active, or charge is insufficient shall not cause duplicate attacks, skipped results, or invalid state transitions.

# Acceptance Criteria

The implementation is accepted when all of the following can be observed in a clean run:

1. **[BUILD, A1]** The Godot 4 project starts at a styled Rhythm DJ Arena title screen and passes the specified headless launch command with no fatal error.
2. **[A1]** The title screen contains animated equalizer visuals, a non-default illustrated music venue background, and functional Versus/Play and Arcade navigation into character selection.
3. **[D1]** Character selection offers at least four distinctly illustrated and animated fighters representing electronic, rock, jazz, and hip-hop. Each selection exposes a move list and meaningful gameplay difference; the fighters are not mere color swaps.
4. **[M1, V1]** A fight visibly presents two simultaneous, separate three-lane highways. Notes scroll to judgement lines, player lane keys register timed hits, and the AI visibly plays its highway.
5. **[M1, V2]** Test presses at different timing offsets produce distinct Perfect, Great, and Miss feedback. Successful hits grow combo and animate charge upward; Perfect yields more charge than Great at equal combo, higher combo increases gain, and Miss breaks combo.
6. **[M2, D2, V1, V2]** At sufficient charge, an attack input consumes charge, produces a dramatic launch cue, and sends an authored musical projectile visibly across the arena. The roster exposes at least three visually recognizable attack types with different speed and damage patterns.
7. **[M2]** Building a higher combo/stronger charge and attacking produces an observably stronger visual tier and greater damage or a stronger damage pattern than a lower tier.
8. **[M3, V2]** A correctly timed defensive input as an attack arrives negates damage and produces a clear animated dodge/counter effect. A failed defence allows the attack to animate health depletion and impact feedback.
9. **[M3]** Reducing health to zero ends the round. The first fighter to two round wins takes the best-of-three match, and the HUD and interludes accurately display round and match scores.
10. **[D4]** Each new round communicates and applies a tempo increase that makes notes faster or denser and combat perceptibly more intense. Between-round presentation is animated and includes the prior result and next-round status.
11. **[D3]** Arcade mode contains at least five sequential, visually distinct AI opponents. Inspection or play demonstrates that later opponents have faster/denser patterns and more aggressive attack use, and progression to the next opponent works without restarting.
12. **[D3]** Clearing the full arcade ladder displays a victory presentation whose art, animation, and theme correspond to the selected character; losing allows retry or menu return.
13. **[V3]** The entire Title → Character Select → Fight → Round Result → Match Result → Menu/Next Opponent → Arcade Victory flow is navigable in one session, with no missing or broken transition.
14. **[A2, A3, A4]** Across all evaluated screens, characters, arena, projectiles, note gems, effects, and UI use coherent authored assets and styled widgets. Required animations interpolate smoothly; no required state change or transition snaps in a single frame.
