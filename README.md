# FluffyCode mascot collection

Ten approved, original mascot designs with different body plans, soft dimensional lighting, and editable colours.

![Approved mascot family](mascot-species/new-species-lineup.png)

## Current approved collection

The current designs are in [mascot-species](mascot-species/). Nubi is the original welcoming alien; the other nine have independently drawn anatomy rather than sharing Nubi's head-and-hoodie template.

| Mascot | Structural identity |
|---|---|
| Nubi | Classic oversized-head alien |
| Zip | Tall, slender sprinter |
| Mimi | Pear-shaped creature |
| Pip | One-eyed egg creature |
| Bop | Wide four-legged loaf creature |
| Sage | Shelled alien tortoise |
| Nova | Floating jelly creature |
| Dot | Boxy alien automaton |
| Lux | Five-lobed star creature |
| Mochi | Curled baby alien dragon |

- [Character and integration guide](mascot-species/README.md)
- [SVG artwork](mascot-species/svg/)
- [1536 × 1536 transparent PNGs](mascot-species/png/)
- [Silhouette comparison](mascot-species/silhouette-comparison.png)
- [Complete approved download kit](new-species-mascot-kit.zip)

## Colour studio

Download [the self-contained colour studio](mascot-species/customizer.html) and open the downloaded file in current Chrome or Edge. GitHub displays HTML source; it does not run the studio in the repository viewer.

Choose a mascot and change its skin, body/clothing details, and accent colours. Highlights and shadows adjust automatically. The studio supports per-character palettes, apply-to-all, reset, preview backgrounds, optional floor shadows, and SVG or transparent PNG export.

It runs locally without a server, account, uploads, or third-party scripts. The editable art uses SVG gradients and filters for a 2.5D illustration finish; these are not 3D meshes or rigged models.

## Source and verification

The approved drawing code is [draw_species.py](mascot-species/source/draw_species.py). [lighting.py](mascot-species/source/lighting.py) shares rendering materials, not character anatomy.

PNG dimensions, transparency, SVG references, and source provenance were checked. The colour studio passed 56 functional checks each in desktop and mobile Chrome. Reports and screenshots are included in [the review folder](mascot-species/review/).

Rebuilding artwork requires Python with Pillow and a local Chrome installation. The optional real-browser verifier additionally requires Node 22+. The scripts do not install dependencies automatically; see [the collection guide](mascot-species/README.md) for commands and SVG integration notes.

## Earlier design explorations

Earlier iterations are preserved for reference, not marked as the current approved family:

- [Original flat Nubi](mascot/) and [its download kit](nubi-mascot-kit.zip).
- [Earlier dimensional family](mascot-collection/) and [its download kit](fluffy-friends-mascot-kit.zip).

## Programming learning material

A content-only, language-selection curriculum pack is now available. It organizes 31 course choices into eight milestones each, with written/code readings, original activities, projects, fixtures and mastery gates. Source-depth gaps and outstanding editorial/runtime work are explicitly labeled; this is not an exhaustive all-language inventory or an implemented app.

- [Start with the curriculum guide](curriculum/README.md).
- [Browse language choices](curriculum/LANGUAGE-CATALOG.md).
- [Download the organized material pack](fluffycode-learning-materials.zip).

This repository contains mascot artwork, design tools, export sources, and organized curriculum material. It also includes an interactive learning UI prototype, published at the [FluffyCode learning preview](https://volcanicparrot.github.io/fluffycode/). This is a design prototype, not a complete learning application.

## Interactive curriculum development

The curriculum now includes distinct prediction/implementation/debugging activities, explicit completion competencies, track-appropriate portfolio projects, and a deterministic checker with Python/JavaScript Docker execution and a local API. AI review is blocked until required deterministic checks pass. Other runtime and original project adapters remain visibly incomplete.

- [Interactive checker and commands](curriculum/checker/README.md)
- [Completion competency gate](curriculum/CORE-COMPETENCIES.md)
- [Recommended language additions](curriculum/LANGUAGE-EXPANSION.md)

## License

Original FluffyCode artwork, code, curriculum content, and documentation are licensed under **Creative Commons Attribution-NonCommercial 4.0 International (CC BY-NC 4.0)**. Commercial use is prohibited without separate written permission. Third-party assets and linked external source material remain under their own licenses.

See [LICENSE](LICENSE) and https://creativecommons.org/licenses/by-nc/4.0/.
