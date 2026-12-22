# Overview

**News Editor** is a complete, playable 2D newspaper-management simulation for Godot 4. The player runs a small newsroom over a campaign of at least 20 editions, choosing which leads to pursue, matching reporters to stories, balancing publication speed against factual accuracy, deciding story prominence, and managing the newspaper's finances and reputation.

The game shall present a coherent newspaper-office setting rather than a prototype interface. Its title screen, editor's desk, reporter and story art, edition layout, management screens, and results screens shall share an authored press-room visual style. The complete play flow shall run in one executable session.

## Game Purpose

The game shall make editorial judgment the central challenge. Fast reporting can win attention and revenue but increases the chance of errors; deeper investigation improves accuracy but consumes more time and risks being scooped. Success requires the player to use reporter specialties and reliability effectively, give important stories suitable placement, maintain readership and credibility, and keep enough money to continue operating as campaign pressure rises.

# Functional Requirements

## 1. Application Flow and Campaign States

- Normal startup shall show a styled title screen containing the name **News Editor**, authored newsroom or printing-press imagery, and a clearly identifiable Start control.
- Activating Start shall enter the editor's desk for the current edition without restarting the executable.
- Each edition shall support this playable sequence: receive and inspect leads; assign reporters and coverage approaches; observe assigned work progress; place completed stories in the edition; publish; review reader, reputation, and financial consequences; view an edition summary; perform between-edition management; then advance to the next edition.
- Controls required for the current phase shall be visibly enabled. Invalid actions, such as placing an unfinished story or assigning an unavailable reporter, shall be rejected without corrupting state and shall produce a brief visible explanation.
- The campaign shall contain at least 20 playable editions. The current edition number and the edition's deadline or remaining work time shall remain visible during newsroom play.
- Across the campaign, lead complexity shall increase, competitor pressure shall become stronger, and financial targets shall rise. These changes shall affect outcomes, not merely labels: later stories require more work, delayed coverage is more likely to lose reader value or be scooped, and continued operation requires greater financial performance.
- The game shall define an observable success condition for completing the campaign and a failure condition for bankruptcy. Either condition shall show a result screen and an option to begin a new campaign or return to the title screen.

## 2. Editor's Desk and Status Display

- The editor view shall divide story leads, reporter assignments, the current edition layout, and newspaper status into readable, non-overlapping regions.
- Newspaper status shall visibly show available budget, readership, reputation, expected or current edition finances, the current edition number, and deadline status.
- The editor shall be able to determine at a glance which reporters are idle, assigned, or finished; which stories are unassigned, in progress, completed, or placed; and which edition positions remain available.
- The interface shall use themed newspaper-column, editor-desk, or press-room panels and styled controls. Raw default Godot widgets shall not dominate any principal screen.

## 3. Story Leads and Content

- Leads shall arrive during an edition rather than all being permanently fixed at campaign start. Arrival shall be visibly announced and the new lead shall appear in the lead inbox.
- Every lead shall display a headline or identifying title, topic category, complexity, time sensitivity, and potential impact before assignment.
- The game shall include at least five mechanically distinct categories: politics, crime, sports, business, and culture. Categories shall differ in reader interest and shall interact with reporter specialties and coverage-area investments.
- Complexity shall affect the work or difficulty required to complete accurate coverage. Time sensitivity shall control how quickly a lead loses value or becomes vulnerable to a competitor scoop. Potential impact and category interest shall affect the readership and reputation consequences of publication.
- Story categories shall have distinct authored visual treatments or illustrations, rather than being distinguished only by text or simple color swaps.
- A lead that is not completed before its opportunity expires shall no longer be publishable for full scoop value. The interface shall clearly mark an expired or scooped story and its resulting loss of value.

## 4. Reporters and Assignment

- The newsroom shall offer at least four distinct reporter types. Each reporter shall have a name or identity, a visible portrait, one or more topic specialties, visible skill ratings, a reliability rating, and a salary demand.
- Reporter types shall have meaningfully different combinations of specialty, skill, reliability, and salary, and shall use distinct authored portraits or sprites.
- The player shall assign an available reporter to a lead by clicking or dragging. The assignment shall be visibly reflected both on the reporter and on the story card.
- A reporter shall not work on more than one story simultaneously. Assigned reporters shall be unavailable for other assignments until their work is completed or the assignment is cancelled where cancellation is offered.
- Matching a reporter's specialty and skill to a story shall improve its completion speed and/or quality. Reliability shall reduce the chance of factual error. These stats shall participate in outcome calculation and shall not be cosmetic.
- Assigning a poorly matched, low-skill, or low-reliability reporter shall create a visibly less favorable prediction or outcome than assigning a suitable reporter under otherwise equivalent conditions.
- While work is underway, the reporter shall visibly appear to be working, such as through a typing animation, and the story shall show animated development progress.

## 5. Coverage Approach: Speed and Accuracy

- For every pursued story, the player shall choose between at least two explicit approaches: **Fast Coverage** and **Deep Investigation**.
- Fast Coverage shall complete sooner and preserve more time-sensitive reader or scoop value, but shall have a higher factual-error risk.
- Deep Investigation shall take longer and lower factual-error risk, but shall increase the chance of losing timeliness, reader interest, or the scoop to competitors.
- Reporter skills, specialty match, reliability, fact-checking upgrades, story complexity, time sensitivity, and the chosen approach shall all affect the resulting time and/or accuracy calculation as applicable.
- Before commitment, the interface shall communicate the directional tradeoff of the selected approach, including relative completion time and error risk. It need not expose the exact random roll.
- Completion shall produce a finished story with a resolved accuracy state for publication. If random resolution is used, identical choices may vary, but higher reliability, better matching, deeper investigation, and fact-check investments shall never be configured to worsen accuracy probability.

## 6. Edition Layout and Publication

- Completed stories shall be placeable in three named prominence levels: **Front Page**, **Inside**, and **Buried**. Placement shall be performed by clicking or dragging and shall be visually represented as a newspaper edition layout.
- A story shall occupy only one placement at a time. Moving it shall remove it from its previous placement. Unfinished, expired, or already duplicated stories shall not be accepted into an invalid slot.
- Placement shall modify consequences: front-page placement shall provide the greatest readership exposure and amplify reputation effects; inside placement shall provide a moderate effect; buried placement shall provide the least exposure and smallest effect.
- High-impact or high-interest accurate stories shall therefore be capable of producing larger gains when prominently placed, while prominently placed erroneous stories shall be capable of producing larger credibility damage.
- The Publish control shall clearly indicate when publication is available. Publishing shall finalize the placed stories, prevent further editing of that edition, and show an animated or illustrated printed edition.
- Publishing no stories shall either be disallowed with a visible explanation or shall produce an explicitly defined empty-edition penalty; it shall never silently behave as a successful normal edition.

## 7. Reader Response, Reputation, and Revenue

- Publication shall resolve each story as accurate or erroneous and show the outcome to the player.
- Accurate, timely stories—especially scoops—shall increase trust/reputation and can increase readership and subscriptions. Erroneous stories shall trigger a visible correction notice and reduce reputation.
- Readership change shall depend on published story appeal, timeliness, accuracy, and placement. Reputation change shall depend on accuracy and the visibility or impact of the affected story.
- Revenue shall include subscription income and advertiser income. Subscription income shall respond to subscriber/readership performance, and advertisers shall pay more when readership is stronger.
- The status display shall animate reputation changes and flash or otherwise emphasize financial updates when publication results are applied.
- Calculations shall be internally consistent: displayed changes on the results screen shall reconcile with the resulting persistent reputation, readership, and budget totals.

## 8. Financial Management

- The game shall maintain a persistent budget across editions. Income shall come from subscriptions and advertising; costs shall include reporter salaries and purchased equipment, tools, or expansion investments.
- Reporter salaries shall be charged on a clearly disclosed recurring basis. Purchases shall deduct their displayed price only when the player can afford them.
- The interface shall show an edition-level financial breakdown with revenue, costs, and net profit or loss, plus the resulting budget.
- Money shall constrain play: unaffordable hires or upgrades shall be disabled or rejected with feedback, and sustained losses can cause bankruptcy.
- Bankruptcy shall occur according to a clearly communicated budget rule and shall end the campaign with a failure summary rather than allowing undefined negative-budget play.

## 9. Between-Edition Management

- After each edition summary and before the next edition, the player shall be able to manage staff and investments.
- The player shall be able to hire available reporters, fire current reporters, invest in fact-checking tools, and expand topic coverage areas.
- Hiring shall add the selected reporter and their salary obligation to subsequent editions. Firing shall remove the reporter and future salary obligation; a fired reporter shall not remain assignable.
- Fact-checking investments shall observably reduce future error risk or improve verification performance.
- Coverage-area expansion shall observably unlock, increase the frequency of, or improve the value of leads in the selected category.
- There shall be at least four distinct purchasable upgrade options across fact-checking tools and coverage expansions. Each shall display its price and gameplay effect, use distinct themed art or icons, persist after purchase, and produce an observable change rather than a label-only unlock.
- The player shall be able to leave management and begin the next edition without making a purchase, provided the campaign has not ended.

## 10. Edition Summary

- Every completed edition shall end on a dedicated, styled summary screen before between-edition management.
- The summary shall show all of the following: stories published, accuracy rate, readership change, reputation change, revenue and costs, and net profit or loss.
- Published stories shall be identifiable on the summary, with their placement and accurate/error result visible. Accuracy rate shall be computed from that edition's published stories and shall handle an edition with no stories without division or display errors.
- Summary values shall correspond to the consequences already applied to persistent campaign state.

## 11. Visual Art, Animation, and Feedback

- Art direction shall be coherent across the title, newsroom, story cards, reporter portraits, edition pages, management options, correction notices, and summaries, using a consistent newspaper-office palette and illustration or pixel-art style.
- Principal visual elements—including reporters, category-specific story cards, edition layouts, office furniture, printing-press imagery, and UI ornaments—shall use authored raster or vector assets. Plain solid rectangles, untextured geometry, and default widgets shall not serve as the finished representation of these elements.
- The editor view shall depict a recognizable newsroom or editor's desk, including authored office furnishings or props, rather than presenting mechanics on a blank background.
- Animation shall include reporters working or typing, story progress, an edition printing/publishing sequence, reputation-meter movement, and a deadline countdown warning effect.
- Assigning a reporter, completing a story, receiving a lead, being scooped, placing a story, publishing, discovering an error, changing reputation, and changing finances shall each provide immediate visible feedback.
- Text, icons, meters, and controls shall remain legible and non-overlapping at the project's intended window size. Important state shall not be conveyed solely by color.

## 12. Technical and Persistence Requirements

- The deliverable shall be a Godot 4 project located at `/workspace/game/` and shall launch successfully with `godot --headless --path /workspace/game --quit-after 5`, exit with code 0, and emit no fatal errors.
- A new campaign shall initialize all required state consistently: edition 1, starting roster, starting finances, readership, reputation, upgrades, coverage, and lead-generation progression.
- State changes within a running campaign shall persist across scene transitions between the editor, results, and management screens.
- Repeated button activation or drag/drop events shall not duplicate reporters, stories, charges, rewards, or publication results.

# Acceptance Criteria

1. Launching the project displays a polished **News Editor** title screen with a Start control and authored printing-press or newsroom imagery; Start reaches the editor's desk in the same executable session.
2. The editor view simultaneously and legibly presents incoming leads, reporter availability and assignments, the edition layout, budget, readership, reputation, edition number, and deadline.
3. At least five visually distinct categories—politics, crime, sports, business, and culture—appear, and their complexity, time sensitivity, impact, and reader-interest behavior affect play.
4. At least four visually distinct reporter types expose different specialties, skills, reliability, and salary; assigning different reporters to the same kind of lead can change speed, accuracy, or quality.
5. The player can assign a reporter via click or drag, select Fast Coverage or Deep Investigation, observe work progress, and receive visible completion feedback. Fast Coverage is quicker and riskier; Deep Investigation is slower and safer.
6. Completed stories can be moved among Front Page, Inside, and Buried positions. Prominence changes readership impact and amplifies positive or negative reputation consequences.
7. Publishing displays the edition and reader response. Accurate scoops can improve reputation, readership, subscriptions, and ad income; errors display correction notices and damage credibility.
8. Budget visibly changes from subscription and advertising revenue, reporter salaries, and purchases. Unaffordable spending is prevented, and the defined bankruptcy rule can end the campaign.
9. Between editions, the player can hire and fire reporters and buy at least four distinct, persistent options involving fact-checking tools and coverage expansion; each option has a visible price and observable gameplay effect.
10. Every edition produces a styled summary listing published stories and placements, accuracy rate, readership change, reputation change, revenue, costs, and profit/loss, with figures that match the updated campaign state.
11. A continuous campaign supports at least 20 editions, with observable increases in story complexity, competitor pressure, and financial targets, followed by a clear campaign success result if the player avoids failure.
12. The game uses consistent authored newspaper-office art for primary screens and content, styled rather than default UI, distinct reporter and category artwork, and animations for typing, story progress, printing, reputation movement, and deadline pressure.
13. Invalid assignments, placements, purchases, and repeated inputs do not corrupt or duplicate state and return clear visible feedback.
14. Running `godot --headless --path /workspace/game --quit-after 5` exits successfully with no fatal errors.
