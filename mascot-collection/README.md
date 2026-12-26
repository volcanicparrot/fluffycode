# Fluffy Friends: ten dimensional alien mascots

A redesigned Nubi and nine original companions for the app. All ten were drawn independently in this session, without subagents, stock character art, Blender, or an external image-generation service.

## Start here

Open [the colour studio](<customizer.html>) in a current Chrome or Edge browser. It is a self-contained local HTML file: no web server, installation, uploads, accounts, or external scripts are required.

1. Choose one of the ten characters.
2. Change **Skin**, **Clothing**, and **Accessory / accent** with the pickers or six-digit hex fields.
3. Highlights and shadow tones recalculate automatically.
4. Optionally apply the palette to the entire family, or reset just the selected character.
5. Download a recoloured SVG or a 1536 × 1536 transparent PNG.

The preview background is not baked into exports. The **Include ground shadow** checkbox controls whether the soft floor shadow is exported. Browser storage remembers each character's palette when local storage is available.

## What changed from the first Nubi

The original flat-cartoon direction has been replaced with a **2.5D clay-toy illustration finish**:

- A consistent upper-left key light, with darker right-hand sides and undersides.
- Broad curved highlights, narrow soft specular reflections, and gentle rim light.
- Volumetric head, tentacles, sleeves, feet, and props rather than thick dark outlines.
- Shading around the eyes, glossy pupils, a raised nose, and shaded facial details.
- Cast shadows under overlapping shapes and contact shading where the head meets the clothing.
- A soft, optional grounding shadow.

These are dimensional illustrations, not 3D meshes. The kit does not contain rigged models, camera rotation, or animation. The editable vector system is what makes reliable recolouring possible.

See [Nubi before and after](<nubi-before-after.png>) and [the full family lineup](<fluffy-friends-lineup.png>).

## The ten personalities

Each character keeps the shared two-tentacle alien identity but differs in expression, pose, tentacle shape, and personality-bearing props. Colour is not the only way to tell them apart.

| Character | Personality | Visual signature | Vector | PNG |
|---|---|---|---|---|
| Nubi | Welcoming, encouraging | Waving mitten and coding badge | [SVG](<svg/nubi.svg>) | [PNG](<png/nubi.png>) |
| Zip | Energetic, fearless | Both arms raised, lightning patch, springy feet | [SVG](<svg/zip.svg>) | [PNG](<png/zip.png>) |
| Mimi | Shy, observant | Hands together, snug scarf, inward curls | [SVG](<svg/mimi.svg>) | [PNG](<png/mimi.png>) |
| Pip | Curious, adventurous | Magnifying glass and inquisitive raised brow | [SVG](<svg/pip.svg>) | [PNG](<png/pip.png>) |
| Bop | Playful, cheeky | Wink, tongue, peace sign, mismatched tentacles | [SVG](<svg/bop.svg>) | [PNG](<png/bop.png>) |
| Sage | Patient, thoughtful | Round spectacles, contented eyes, open book | [SVG](<svg/sage.svg>) | [PNG](<png/sage.png>) |
| Nova | Hopeful, imaginative | Looking up and holding a little star | [SVG](<svg/nova.svg>) | [PNG](<png/nova.png>) |
| Dot | Precise, reliable | Level brows, matching curls, checklist | [SVG](<svg/dot.svg>) | [PNG](<png/dot.png>) |
| Lux | Expressive, inventive | Beret, brush, paint palette | [SVG](<svg/lux.svg>) | [PNG](<png/lux.png>) |
| Mochi | Gentle, sleepy | Drooping tentacles, closed eyes, cuddled pillow | [SVG](<svg/mochi.svg>) | [PNG](<png/mochi.png>) |

## Colour system

Each default SVG defines three base colours and five derived tones per base in its root `style` attribute:

- `--skin`: head, tentacles, hands, and feet.
- `--outfit`: clothing; also some secondary prop details.
- `--accent`: primary accessories and patches.
- `--ground-opacity`: `1` for the floor shadow, `0` without it.

The derived suffixes are `-hi`, `-light`, `-mid`, `-dark`, and `-deep`. Change the base through the customizer rather than changing one raw variable alone, so the full tonal ramp follows it.

The following materials intentionally remain stable: eye whites, dark pupils, paper, blush, mouth, and neutral cast shadows. This preserves readability and avoids recolouring a smile into an indistinct blob.

### App integration

An exported SVG from the colour studio has its selected tones baked into ordinary SVG attributes and is convenient for `<img>` usage:

```html
<img src="/assets/nubi-custom.svg" width="240" height="240"
     alt="Nubi, a smiling alien with two curled tentacles, waving hello.">
```

## License

The original artwork and source files in this collection are licensed under **CC BY-NC 4.0**. Commercial use requires separate written permission. See the repository [LICENSE](../LICENSE).

For live in-app recolouring, inline the supplied parameterized SVG and set **all** generated tone variables on its root. External CSS cannot change an SVG's internal variables when it is loaded through `<img>`. Use the `tones()` function in the colour studio, or the matching `palette()` / `mix()` helpers in [the drawing source](<source/draw_collection.py>), as the reference calculation.

The supplied SVG definitions are already namespaced per character. If the same character is inlined more than once in the same document, prefix its filter, gradient, mask, and clip-path IDs per instance and update the corresponding `url(#...)` and ARIA references. As separate `<img>` sources, their IDs are naturally isolated.

SVG gradients and filter effects are supported in current browsers. Some design tools or mobile SVG libraries implement filters incompletely; use the transparent PNG exports when identical appearance matters.

## Kit contents

- Ten parameterized SVGs in [the SVG folder](<svg/>).
- Ten 1536 × 1536 RGBA PNGs in [the PNG folder](<png/>).
- [Self-contained colour customizer](<customizer.html>).
- [Character metadata and default palettes](<characters.json>).
- [Family comparison sheet](<fluffy-friends-lineup.png>).
- [Nubi before/after comparison](<nubi-before-after.png>).
- [Asset validation receipt](<validation.json>).
- Browser verification receipts and screenshots in [the review folder](<review/>).
- [Original drawing/export source](<source/draw_collection.py>), [customizer template](<source/customizer-template.html>), [functional browser tests](<source/browser-tests.js>), and [local verifier](<source/verify_customizer.py>).

The first Nubi kit remains untouched in the original sibling folder. No application interface was installed or replaced; this is an asset collection and customization tool.

## Usage guidelines

Use the full-body art at roughly 160 px or larger, keep both tentacles visible, and preserve the transparent padding. For smaller avatar use, crop thoughtfully rather than stretching the full silhouette. Do not rely only on colour to identify a character: pair small artwork with its name or role. Use empty alt text for decorative placement, or a short character-specific description when the illustration conveys meaning.

These roles describe character personalities, not rigid labels for children. Let people pick the character they enjoy; do not assign a child a fixed personality category.

## Rebuilding

The drawing/export script requires Python with Pillow and a locally installed Chrome at the path declared in its source. The optional browser verifier also requires Node 22+ for its built-in WebSocket API. Nothing is installed automatically. One browser render runs at a time.

```powershell
python mascot-collection/source/draw_collection.py
python mascot-collection/source/verify_customizer.py
```

To edit one character and render only that PNG:

```powershell
python mascot-collection/source/draw_collection.py --only pip
python mascot-collection/source/draw_collection.py --sheet-only
```

The PNGs carry the source filename, SVG digest, and original-artwork provenance in their image metadata. The SVGs remain the source of truth.
