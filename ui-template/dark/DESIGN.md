# FluffyCode dark UI

The interface is monochrome and dark, with concise learning steps and an original FluffyCode voice. Use a restrained Liquid Glass-inspired treatment for depth; do not reproduce another product's screens, copy, or identity.

## Color and surfaces

- Page: near-black with soft grayscale ambient light.
- Surfaces: translucent black/white layers with low-contrast white edges.
- Text: white primary, neutral gray secondary.
- Actions and learning states: grayscale only; use shape, labels, and progress to communicate meaning, never hue alone.

Glass surfaces use backdrop blur, specular highlights, and soft edge lighting. Keep content readable if blur is unavailable or reduced transparency is preferred. DM Sans carries UI text and Roboto Mono is confined to code.

## Density and structure

Use lesson names, completion state, duration, objectives, and a visible next action to give the path useful content. The desktop rail holds streak, today's goal, and review practice. The mobile view prioritizes the unit and path.

Hearts and gem currency are excluded. The streak uses the Phosphor filled fire silhouette (MIT), not the earlier hand-drawn outline.

## Weight and lighting

Primary buttons use a lit white upper face, a gray lower bevel, a short extruded base, and a soft contact shadow. Pressing reduces the base and moves the control down 4px. Completed and future states remain distinguishable by icons, labels, and contrast rather than color.

## Mascot

Nubi appears on lesson completion, where the character celebrates a concrete result. Do not place the character beside each lesson or use it to fill the dashboard.

## Delivery

The local HTML/CSS prototype and PNG exports are revision 5. The connected Figma file remains revision 2 and the editable-layer scripts under `source/figma-dark/` still describe an earlier design; they have not been synced or visually reviewed in Figma. No flattened UI raster is used in those scripts.

The web prototype has a monochrome glass skin in `glass.css`. It uses translucent layers, soft specular edges, blur, and a reduced-transparency fallback; the layout and learning states remain readable without color.

## Learning loop

The home screen leads with the current skill, a concrete outcome, a two or three minute commitment, and one action. Completed lessons collapse into an expandable history. Future lessons preview a useful outcome and unlock in sequence.

Each session has three challenges: read, fill, and apply. Selecting a token in the fill activity also inserts it into the code preview. Answers begin unselected. A correct answer earns 5 XP, fills a progress segment, and explains why it works. A wrong answer gets a specific explanation and an immediate retry. The final step is labeled explicitly.

Completion acknowledges the skill, first-attempt answers, actual elapsed active time, and earned XP. It shows the newly unlocked lesson with a direct action and a clear Done for now option. The mascot and unlock animation belong to this earned result.

Progress, answer selections, feedback state, paused sessions, completion state, and daily goal choice save locally. Switching to a review keeps the other session's draft. A replay earns session XP while unit completion is counted once per lesson. Starter XP, the two previously completed lessons, and the 12-day streak are illustrative data, not a connected account.

The focal motion is the unlock changing state on completion. Routine motion acknowledges selection, answer confirmation, progress, and button press. Reduced-motion settings keep state and feedback visible while removing spatial animation.

The first-unit guide is original FluffyCode material with seven short chapters: assignment, value types, output, f-strings, updating values, arithmetic, and a receipt program. A small editable code pad is available from guide examples and quiz questions, with line numbers and Tab indentation. It interprets only a constrained beginner subset locally; it is deliberately not a general-purpose Python runtime.
