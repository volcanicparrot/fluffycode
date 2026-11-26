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

The local HTML/CSS prototype and PNG exports are revision 3. The connected Figma file remains revision 2 because its Starter tool quota rejected edits. Measured editable-layer scripts are prepared under `source/figma-dark/`; they are pending execution and visual review in Figma. No flattened UI raster is used in those scripts.
