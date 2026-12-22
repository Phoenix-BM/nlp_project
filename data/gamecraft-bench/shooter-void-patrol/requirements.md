# Overview

Void Patrol is a complete, polished side-scrolling shoot-em-up built in Godot 4. The player pilots a lone interceptor through five hostile deep-space stages, survives choreographed enemy and projectile patterns, collects risky power-up orbs to extend a weapon chain, and defeats a multi-phase boss at the end of every stage. The game must operate as one continuous executable flow from title screen through gameplay, stage interstitials, victory, continue, and game-over states.

The presentation must resemble a shippable vertical slice rather than a prototype. All primary gameplay objects and interfaces must use cohesive, authored space-themed artwork and styling; default Godot widgets, untextured geometric primitives, solid-color placeholders, and text-only content variants are not acceptable as the principal presentation.

## Game Purpose

The game must create tension between survival and greed. Power-up orbs may drift into dangerous locations among enemy fire, encouraging the player to risk the interceptor's limited lives to reach higher weapon tiers. Each uninterrupted sequence of collected power-ups makes the player's weapon visibly and functionally stronger, while death immediately returns the weapon chain to its base tier. The ultimate objective is to clear all five stages and receive a final victory tally; exhausting all lives and available continues results in game over.

# Functional Requirements

## 1. Application and Game-State Flow

- **FR-1.1 — Startup:** Normal startup must display the title screen rather than entering gameplay directly.
- **FR-1.2 — Title screen:** The title screen must show the name **Void Patrol**, a clearly identifiable Start control, the player ship silhouetted against a continuously scrolling starfield, and additional coherent space imagery such as stars or nebulae. The control and title treatment must be custom-styled and readable rather than raw default Godot UI.
- **FR-1.3 — Start transition:** Activating Start must begin Stage 1 within the running application, without requiring an executable restart or an external/manual workaround.
- **FR-1.4 — Stage sequence:** The campaign must contain exactly five ordered stages. Each stage must progress from normal scrolling combat to its boss encounter and then, upon boss defeat, to a stage-clear interstitial.
- **FR-1.5 — Interstitial:** After each cleared stage except the last, a brief themed interstitial must display the player's score and lives remaining, then advance to the next stage without restarting the executable.
- **FR-1.6 — Victory:** Defeating the Stage 5 boss must end the campaign in a themed victory summary showing total score, lives used, and stages cleared.
- **FR-1.7 — Continue flow:** When the player loses the final remaining life, the game must display a continue screen if at least one continue remains. The screen must make the limited remaining continue count visible and offer a clear way to continue.
- **FR-1.8 — Continue consumption:** Accepting a continue must consume one continue, restore the player to playable life state, and resume the run. Continues must not be unlimited.
- **FR-1.9 — Game over:** If the player declines to continue or loses all lives when no continues remain, the game must display a themed game-over summary showing total score, lives used, and stages cleared.

## 2. Player Ship, Scrolling, and Controls

- **FR-2.1 — View and scrolling:** Gameplay must use a side view in a 1280×720 viewport. The environment must scroll continuously from right to left to convey relentless forward travel, while the player's ship remains controllable on screen.
- **FR-2.2 — Movement:** The player must be able to move the interceptor freely on both horizontal and vertical axes. Movement must be constrained so the ship cannot leave the visible gameplay bounds.
- **FR-2.3 — Collision profile:** Player collision must use a narrow hitbox suited to weaving through dense projectile patterns; the collision area must be smaller than the ship's full visible silhouette.
- **FR-2.4 — Primary fire:** Holding the primary-fire control must repeatedly fire the current weapon tier forward. Player projectiles must travel toward the right side of the screen and damage enemies on contact.
- **FR-2.5 — Enemy destruction:** When accumulated projectile or bomb damage defeats an enemy, the enemy must be removed from play through visible destruction feedback, including a hit flash and/or an authored explosion animation; enemies must not merely disappear.
- **FR-2.6 — Player damage and death:** Contact with a damaging enemy, enemy projectile, or other designated hazard must cause player death unless temporary protection from a death/respawn sequence is active. Death must play a visible ship destruction animation, decrement lives, increment lives used, and reset the weapon chain to its base tier.
- **FR-2.7 — Respawn:** If lives remain after death, the player must return to gameplay in a controllable state without restarting the stage executable flow. Respawn handling must prevent an immediate unavoidable repeat death, for example through a clearly signaled brief protection interval.

## 3. Weapons and Power-Up Chain

- **FR-3.1 — Power-up drops:** Defeated enemies must occasionally release glowing, animated power-up orbs. Orbs must be collectible by ship contact and must drift through the playfield, including paths that can place them among enemy projectile patterns.
- **FR-3.2 — Sequential chain:** Each collected orb, provided the player has not died since the prior collection, must advance the weapon by one tier. Reaching the maximum tier must not advance beyond it.
- **FR-3.3 — Required tiers:** The chain must contain these four ordered, visibly and functionally distinct tiers:

  1. **Single Shot:** one forward-firing projectile stream.
  2. **Spread:** multiple simultaneous projectiles covering divergent forward angles.
  3. **Laser:** a visually continuous or elongated, high-intensity forward beam distinct from ordinary bullets.
  4. **Homing Missiles:** missiles with their own authored appearance that steer toward valid enemy targets.

- **FR-3.4 — Tier feedback:** Advancing a tier must visibly flash or animate the player/power-up, update the HUD weapon-tier display immediately, and change the firing effect and pattern. Tiers must not differ only by hidden damage values.
- **FR-3.5 — Chain reset:** Every player death must reset the current weapon to Single Shot before the player resumes. Starting a new run must also begin at Single Shot.
- **FR-3.6 — Firing presentation:** Every weapon tier must use authored projectile/effect art consistent with the game's overall style. Firing must show a visible muzzle flash or launch effect at the ship.

## 4. Bomb System

- **FR-4.1 — Limited stock:** The player must have a finite bomb stock, and the exact current stock must remain visible in the HUD during gameplay.
- **FR-4.2 — Activation rule:** A bomb may be activated only when at least one bomb remains; activation must immediately consume one unit of stock. Attempting to activate at zero stock must not trigger the bomb effect.
- **FR-4.3 — Screen clear:** An activated bomb must destroy every active enemy projectile currently on screen and damage all active enemies, including boss parts.
- **FR-4.4 — Feedback:** Bomb activation must produce a prominent, authored screen-wide visual effect so the projectile clear and enemy damage are visibly attributable to the action.

## 5. Enemies and Wave Design

- **FR-5.1 — Choreographed waves:** Normal stage combat must spawn authored enemy formations from screen edges in deliberate waves rather than relying exclusively on isolated, stationary, or visually arbitrary spawns.
- **FR-5.2 — Enemy diversity:** At least four enemy types must appear across the campaign. Each type must have a distinct authored silhouette/animation, movement pattern, and firing behavior; color-only variants with identical behavior do not count as distinct types.
- **FR-5.3 — Movement variety:** Across the required types, enemy motion must include meaningfully different trajectories or tactics, such as direct passes, sweeping arcs, weaving formations, pursuit, or held firing positions.
- **FR-5.4 — Fire variety:** Enemy types must emit distinguishable projectile patterns appropriate to their behaviors. Enemy projectiles must be visually distinct from player fire and readable against every stage background.
- **FR-5.5 — Combat consequences:** Player fire and bombs must damage enemies. Enemies must provide visible hit feedback before or upon destruction, and defeated enemies must contribute to score.

## 6. Stages and Bosses

- **FR-6.1 — Distinct stages:** All five stages must have genuinely distinct background themes, enemy compositions, and scrolling patterns. Their visual distinction must come from different authored background and environmental art, not only palette swaps, programmatic shapes, or stage-name labels.
- **FR-6.2 — Background motion:** Every stage must use animated, layered parallax scrolling. Layer speeds and/or environmental motion must vary enough between stages to make their scrolling patterns observably different.
- **FR-6.3 — Stage progress:** Each stage must provide finite progression toward its boss, and the HUD must communicate the current stage and progress toward its end.
- **FR-6.4 — Boss presence:** Every stage must end with its own large, visually distinct boss occupying the right side of the gameplay area. Each boss must be assembled or depicted as a multi-part enemy with damageable segments.
- **FR-6.5 — Boss phases:** Each boss must have at least two attack phases. Each phase must use an observably distinct projectile or movement pattern, and health depletion must trigger deterministic phase transitions.
- **FR-6.6 — Damage states:** Boss damage must be readable through visible health and visual state changes. Segments must flash when hit and visibly break away as boss health passes configured damage thresholds.
- **FR-6.7 — Phase signaling:** Every boss phase transition must be clearly signaled with authored animation/effects and an obvious change in behavior; it must not occur silently.
- **FR-6.8 — Boss resolution:** Destroying a boss must stop its attacks, clear or safely resolve remaining hostile projectiles, play a visible destruction sequence, award score, and trigger the stage-clear or final-victory transition as appropriate.

## 7. Score, Lives, and Campaign Tracking

- **FR-7.1 — Score tracking:** The game must maintain a numeric score for the current run. Destroying regular enemies and bosses must increase it, and every change must be reflected in the HUD.
- **FR-7.2 — Lives:** The player must have a finite number of lives. Current lives must be continuously visible in the gameplay HUD; the design must not substitute an infinite-health system for lives.
- **FR-7.3 — Summary metrics:** The game must track total score, cumulative lives used, and number of stages cleared throughout the run so the same metrics can be shown in final victory and game-over summaries.
- **FR-7.4 — Stage tally:** Each stage-clear interstitial must show at least the current score and lives remaining. Values must match the gameplay state at the moment the boss was defeated.

## 8. HUD and Readability

- **FR-8.1 — Required information:** During gameplay the HUD must simultaneously show score, lives remaining, bomb stock, current weapon tier, and current stage progress.
- **FR-8.2 — Layout:** At 1280×720, all HUD information must be legible, remain inside the viewport, occupy stable non-overlapping regions, and not overlap other HUD fields.
- **FR-8.3 — Styling:** HUD fields, title controls, continue/game-over screens, and interstitials must use a consistent themed visual system with custom fonts or font treatments, framed panels, icons, and custom-styled controls. Raw default Label/Button presentation is not acceptable.
- **FR-8.4 — Iconography:** Lives and bombs must use identifiable themed icons in addition to or together with numeric counts. The weapon tier and stage progress must be identifiable without ambiguity.

## 9. Visual Direction and Animation

- **FR-9.1 — Coherent art direction:** Title, gameplay, all stage themes, ships, enemies, bosses, projectiles, power-ups, HUD, interstitials, and summaries must share a coherent deep-space palette, rendering style, and compatible asset resolution.
- **FR-9.2 — Authored game art:** The player ship, each enemy type, each boss and its segments, player and enemy projectiles, power-up orbs, explosions, and interface icons must use real authored sprite or illustrated assets with distinct silhouettes. Unstyled rectangles, ColorRects, untextured geometry, and other programmatic primitives must not be the main visual representation.
- **FR-9.3 — Continuous animation:** The presentation must include scrolling parallax backgrounds, animated enemy motion, animated weapon firing, explosion sequences, power-up glow/collection effects, player death animation, boss hit/segment damage, and boss phase-transition animation.
- **FR-9.4 — Gameplay readability:** Player fire, enemy fire, collectible orbs, hazards, and the player's narrow hitbox location must remain visually distinguishable amid effects and every stage background.

## 10. Runtime and Robustness

- **FR-10.1 — Engine and location:** The deliverable must be a Godot 4 project located at `/workspace/game/`.
- **FR-10.2 — Launchability:** Running `godot --headless --path /workspace/game --quit-after 5` must exit with code 0 and produce no fatal errors.
- **FR-10.3 — State integrity:** Transitions between title, stage combat, boss combat, stage-clear, continue, victory, and game over must preserve the intended score, lives, bombs, weapon, continue, and campaign-progress values, except where this specification explicitly requires a reset or consumption.

# Acceptance Criteria

- **AC-1 (M1):** From Stage 1 gameplay, the authored space background visibly auto-scrolls horizontally while the player can move the illustrated interceptor freely in both axes and cannot cross any viewport edge.
- **AC-2 (M2, V4):** Holding primary fire produces forward projectiles and muzzle effects; projectiles damage enemies on contact; hits visibly flash or explode; and a defeated enemy plays destruction feedback rather than simply vanishing.
- **AC-3 (M3, D4):** Collecting three sequential power-up orbs advances the weapon from Single Shot through Spread and Laser to Homing Missiles. Each tier has a visibly and functionally different pattern, the HUD updates at every collection, and player death restores Single Shot.
- **AC-4 (M4):** With hostile projectiles and enemies on screen, activating a stocked bomb decrements the HUD count, shows a screen-wide authored effect, removes all visible enemy projectiles, and damages regular enemies and bosses. Activation at zero stock has no effect.
- **AC-5 (M5):** Player death visibly decrements the life counter. Losing the last life presents a limited-continue screen; exhausting or declining all continues leads to a game-over summary rather than granting infinite play.
- **AC-6 (D1):** A complete campaign exposes five stages whose authored backgrounds, enemy rosters, and scrolling/parallax behavior are observably different; stage identity is not conveyed solely by text or recoloring.
- **AC-7 (D2):** Across the campaign, at least four visually distinct enemy types can be observed, and each has a different movement pattern and firing behavior.
- **AC-8 (D3):** Every one of the five stages ends in a large multi-part boss. During each encounter, health loss produces visible damage states and at least one signaled transition between distinct attack phases; damaged segments flash and break away.
- **AC-9 (D5):** Score increases during combat, each non-final boss defeat leads to a stage-clear tally showing score and remaining lives, and both final victory and game-over summaries show total score, lives used, and stages cleared.
- **AC-10 (V1):** A normal launch opens a styled Void Patrol title screen containing a Start control, scrolling starfield, and space/ship imagery; it is not a blank screen with plain text or default controls.
- **AC-11 (V2):** In one uninterrupted application session, Start leads to stage gameplay, finite stage progress leads to the boss, and boss defeat leads to the stage-clear interstitial and next stage. Stage 5 completion leads to victory.
- **AC-12 (V3):** At 1280×720, score, lives, bombs, weapon tier, and stage progress are all simultaneously readable, correctly updated, inside the viewport, and non-overlapping.
- **AC-13 (V4):** A play session visibly demonstrates muzzle feedback, enemy hit/destruction effects, a power-up collection flash, a player death animation, and a boss phase-change signal.
- **AC-14 (A1, A4):** Title, HUD, gameplay, interstitials, continue, victory, and game-over screens use one coherent space-themed visual language with custom-styled fonts, icons, frames, panels, and controls; raw Godot defaults and placeholder geometry do not dominate any state.
- **AC-15 (A2):** Player, enemies, bosses, projectiles, and power-ups use consistent authored sprite/illustration art, distinguishable silhouettes, and compatible visual resolution rather than unstyled rectangles or solid fills.
- **AC-16 (A3):** Gameplay simultaneously demonstrates layered background parallax, animated enemy movement, firing effects, explosion sequences, boss damage/phase animation, and weapon-specific visual effects.
- **AC-17 (BUILD):** The project passes `godot --headless --path /workspace/game --quit-after 5`, exiting successfully with no fatal errors.
