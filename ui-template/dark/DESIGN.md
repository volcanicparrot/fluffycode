# FluffyCode dark UI

The current brief is a black default interface with density between the first decorative mockup and the sparse Duolingo revision. Keep the learning loop familiar while giving FluffyCode its own color and control system.

## Color and surfaces

- Page: `#000000`.
- Quiet panels: `#101013` / `#141117`.
- Text: `#F5F3F8`; secondary text: `#A3A0AC`.
- Nubi's violet `#A891E6` and lighter `#C4B4EE`: primary action, current lesson, selected answer.
- Nubi's teal `#65BCA6`: completed learning state.
- Nubi's peach `#F2AF83`: streak and earned XP.

No colored page tint, decorative atmosphere, or glass layers. Colors identify state or action. DM Sans carries UI text and Roboto Mono is confined to code.

## Density and structure

Use lesson names, completion state, duration, objectives, and a visible next action to give the path useful content. The desktop rail holds streak, today's goal, and review practice. The mobile view prioritizes the unit and path.

Hearts and gem currency are excluded. The streak uses the Phosphor filled fire silhouette (MIT), not the earlier hand-drawn outline.

## Weight and lighting

Primary buttons have a broad lit upper face, a darker violet lower bevel, a short extruded base, and a soft contact shadow. Depth follows one light direction. Pressing reduces the base and moves the control down 4px. Completed nodes are quieter; future lessons use low-contrast neutral surfaces.

## Mascot

Nubi appears on lesson completion, where the character celebrates a concrete result. Do not place the character beside each lesson or use it to fill the dashboard.

## Delivery

The local HTML/CSS prototype and PNG exports are revision 4. The connected Figma file remains revision 2; the later revisions have not been synced after its Starter tool quota rejected edits. Measured editable-layer scripts are prepared under `source/figma-dark/`; they are pending execution and visual review in Figma. No flattened UI raster is used in those scripts.

## Learning loop

The home screen leads with the current skill, a concrete outcome, a two or three minute commitment, and one action. Completed lessons collapse into an expandable history. Future lessons preview a useful outcome and unlock in sequence.

Each session has three challenges: read, fill, and apply. Selecting a token in the fill activity also inserts it into the code preview. Answers begin unselected. A correct answer earns 5 XP, fills a progress segment, and explains why it works. A wrong answer gets a specific explanation and an immediate retry. The final step is labeled explicitly.

Completion acknowledges the skill, first-attempt answers, actual elapsed active time, and earned XP. It shows the newly unlocked lesson with a direct action and a clear Done for now option. The mascot and unlock animation belong to this earned result.

Progress, answer selections, feedback state, paused sessions, completion state, and daily goal choice save locally. Switching to a review keeps the other session's draft. A replay earns session XP while unit completion is counted once per lesson. Starter XP, the two previously completed lessons, and the 12-day streak are illustrative data, not a connected account.

The focal motion is the unlock changing state on completion. Routine motion acknowledges selection, answer confirmation, progress, and button press. Reduced-motion settings keep state and feedback visible while removing spatial animation.
