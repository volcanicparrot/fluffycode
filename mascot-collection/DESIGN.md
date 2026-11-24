# Fluffy Friends design notes

## Purpose and scope

A family of ten cute alien mascots for a children's-friendly app, plus a local tool for recolouring the artwork. The user requested more dimensional lighting and shadows, distinct personalities, and changeable colours. This collection is not an installed app redesign.

## Illustration direction

**Material:** soft moulded toy / clay-like 2.5D illustration. The visual depth is authored with gradients, masked tube shading, overlapping forms, soft highlights, and cast/contact shadows. No 3D model is implied.

**Identity:** two curled head tentacles, a broad bean-shaped head, tiny rounded feet, soft facial features, and three small moon-freckles on one cheek. Dark cartoon outlines from the original Nubi are replaced by thin material-coloured edges and volumetric shading.

**Light:** upper left, consistently across the family. Broad diffuse illumination is separated from narrow specular reflections. The right edge, underside, clothing folds, and overlapping props carry darker tones. Ground shadow is optional.

**Palette roles:** skin, outfit, and accent are editable. Every base colour generates five matching tones. Eyes, paper, blush, mouth, and neutral cast shadows stay stable to preserve readable expressions.

**Variation:** silhouettes, tentacle curves, expressions, and props carry identity independently of colour. Welcoming wave, energetic raised arms, shy clasped hands, explorer's lens, joker's wink, mentor's spectacles/book, dreamer's star, organiser's checklist, artist's beret/tools, and sleepy pillow hug.

## Colour-studio surface

**Mode:** Operate. A person chooses artwork, changes colours, and exports it. The drawings lead; the UI stays quiet.

**Layout:** desktop roster at left, large artwork in the middle, editing/export controls at right. Mobile uses a horizontally scrollable named roster, followed by the preview and controls. The scroll belongs to the roster, not the whole document.

**UI tokens:** paper `#F2F4F3`, white editing surface, ink `#263F37`, secondary text `#57675F`, rule `#D7DFDA`, action `#28735A`, focus `#13563E`. Native/system workhorse typography is appropriate for this local Windows-oriented utility. Control radii 8–12 px; large artwork stage 24–28 px.

**Interaction:** live base-colour preview, automatic tone calculation, separate remembered palette per mascot, apply-to-all, reset selected, background previews, shadow toggle, real SVG/PNG downloads. No looping animation. Brief colour/press feedback is disabled under reduced-motion preferences.

**Accessibility:** named character buttons, visible selected state, text labels and hex fields, visible keyboard focus, inline invalid-hex messages, an announced export/status area, and touch-sized export actions.

**Implementation:** standalone HTML with embedded original SVG data and plain JavaScript. No framework, third-party scripts, server, account, image uploads, or replacement DSH GUI server. Character-specific SVG ID namespaces prevent definitions from colliding with the colour controls or one another.

## Verification scope

The delivered validation receipts record actual vector reference checks, exactly two tentacles per character, transparent PNG dimensions/bounds, desktop/mobile browser interactions, derived colours, reset/switch/apply behavior, and real SVG/PNG output. Screenshots are visual evidence of the tested local tool, not a claim that it has been integrated into an application.
