# Different creatures, not Nubi variants

This revision responds to the central design criticism: the earlier collection reused Nubi's large round head, small hoodie body, and short legs. Changing colours, expressions, and accessories did not produce different characters.

**Nubi is preserved. The other nine are redrawn from independent anatomical plans.** They share dimensional lighting and an editable palette system, not a head/body template.

## Review the drawings

- [New species lineup](<new-species-lineup.png>)
- [Solid silhouette comparison](<silhouette-comparison.png>)
- [Local colour studio](<customizer.html>)

The silhouette sheet uses the opaque alpha of each actual illustration, removing colour, shading, and facial detail. It is a visual design check, not a claim that a numerical similarity score proves originality.

## Body plans

| Name | Structural identity | Personality |
|---|---|---|
| Nubi | Original oversized-head alien with little hoodie body | Welcoming |
| Zip | Small tapered teardrop head, narrow torso, long running legs | Restless, daring |
| Mimi | Single pear-shaped body; narrow top, broad lower body, small low-set face | Gentle, quiet |
| Pip | Egg-shaped creature with one enormous eye and broad paddle feet | Inquisitive |
| Bop | Low, wide loaf-like body on four splayed paws | Bouncy, cheeky |
| Sage | Large domed shell, small forward head, low four-legged body | Patient, observant |
| Nova | Floating bell body, scalloped lower rim, four hanging limbs | Dreamy |
| Dot | Rounded-square head, blocky torso, chunky rectangular feet | Methodical |
| Lux | The whole body is a five-lobed star; no separate head/torso | Expressive |
| Mochi | Long-snouted baby dragon, curled tail, small folded wing, sleeping pose | Cosy |

Each still has two soft head feelers/tentacles. Nubi's original silhouette remains one member, rather than the blueprint for every member.

## Editable colours

Download/open [the self-contained colour studio](<customizer.html>) in current Chrome or Edge. Choose a character, then change:

- **Skin**: primary body colour.
- **Body detail / clothing**: clothing for Nubi/Zip/Dot, and body panels, shell, skirt, wing, or foot material for other creatures.
- **Accessory / accent**: secondary coloured details.

Highlights and shadows recalculate with all three colours. You can apply a palette to every creature, reset one, choose a preview backdrop, turn the floor shadow off, and download a coloured SVG or a 1536 × 1536 transparent PNG. The preview backdrop is not exported.

The files use SVG gradients and soft filters to create a **2.5D dimensional illustration**. They are not 3D meshes, Blender models, or rigged/animated characters.

## Assets

Each character is supplied in the SVG and PNG folders:

- [Nubi SVG](<svg/nubi.svg>) / [PNG](<png/nubi.png>)
- [Zip SVG](<svg/zip.svg>) / [PNG](<png/zip.png>)
- [Mimi SVG](<svg/mimi.svg>) / [PNG](<png/mimi.png>)
- [Pip SVG](<svg/pip.svg>) / [PNG](<png/pip.png>)
- [Bop SVG](<svg/bop.svg>) / [PNG](<png/bop.png>)
- [Sage SVG](<svg/sage.svg>) / [PNG](<png/sage.png>)
- [Nova SVG](<svg/nova.svg>) / [PNG](<png/nova.png>)
- [Dot SVG](<svg/dot.svg>) / [PNG](<png/dot.png>)
- [Lux SVG](<svg/lux.svg>) / [PNG](<png/lux.png>)
- [Mochi SVG](<svg/mochi.svg>) / [PNG](<png/mochi.png>)

[Character metadata](<characters.json>) records the species, personality, and default palette. [Asset validation](<asset-validation.json>) checks vector references, two head tentacles, PNG dimensions, transparency, and source provenance. Browser verification results are in the review folder.

The older kits are kept separately. This revision does not delete or overwrite them, and it is not an installed application-interface change.

## Source and integration

[The drawing source](<source/draw_species.py>) contains nine separate creature drawings. [The shared lighting module](<source/lighting.py>) contains only materials, shading primitives, and the local rasterizer: it does not supply a common head or body.

The parameterized SVGs define `--skin`, `--outfit`, `--accent`, and five derived tones for each. Use the colour studio to regenerate a whole tone ramp. Eye whites, pupils, blush, and neutral cast shadows intentionally remain readable and stable.

For `<img>` use, export an SVG from the colour studio to bake the selected tones into ordinary SVG attributes. For live in-app recolouring, inline the parameterized SVG and apply all generated tones. CSS cannot reach variables inside an SVG loaded through `<img>`.

Definitions are namespaced per character. For multiple inline instances of the same character, add a per-instance prefix to IDs, `url(#...)`, and ARIA references. If a design tool or mobile SVG implementation does not support the filter effects, use the transparent PNGs.

## Rebuild

Requires Python with Pillow, local Chrome, and Node 22+ only for the optional browser verifier. No external service or installation is performed by these scripts.

```powershell
python mascot-species/source/draw_species.py
python mascot-species/source/verify_customizer.py
```

To redraw one creature:

```powershell
python mascot-species/source/draw_species.py --only mochi
python mascot-species/source/draw_species.py --sheet-only
```

The included Nubi vector is the unchanged dimensional original. Rebuilds use the preceding kit when it is available, otherwise the included copy. The colour-studio template and verifier are also included. All artwork was produced directly by the root agent without subagents, stock characters, or external image generation.
