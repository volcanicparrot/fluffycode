# FluffyCode · Fluffy & friends

Meet **Fluffy**, FluffyCode's main mascot: a mischievous mint cat with whiskers, soft triangular ears, a curled tail, an apricot bandana, and one tiny fang. Ten original friends form the supporting cast, with editable colours and six animated actions each.

![Meet Fluffy](mascot-species/review/meet-fluffy.png)

## Current character collection

The current artwork and review previews are in [mascot-species](mascot-species/). Fluffy leads the brand and the character studio. Nubi remains the welcoming alien; the other nine retain their independent anatomy. The new flagship and acting direction are ready for visual review before publication.

| Mascot | Structural identity |
|---|---|
| **Fluffy** | **Flagship mint cat; whiskers, triangular ears, bandana and curled tail** |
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
- [Complete character kit](new-species-mascot-kit.zip)
- [Fluffy's expressions](mascot-species/review/fluffy-expressions.png)
- [Fluffy waving](mascot-species/review/fluffy-wave-60fps.png)

## Colour studio

Download [the self-contained colour studio](mascot-species/customizer.html) and open the downloaded file in current Chrome or Edge. GitHub displays HTML source; it does not run the studio in the repository viewer.

Choose a mascot, edit its colours, and try Idle, Wave, Point, Cheer, Think or Oops. Pause and replay the performance. The studio supports per-character palettes, apply-to-all, reset, preview backgrounds, optional floor shadows, SVG and transparent PNG export, and animated SVG export.

It runs locally without a server, account, uploads, or third-party scripts. The editable art uses flat vector shapes and restrained cel shadows. Fluffy's vector rig has soft connected limbs, expressive paws, facial acting, and independent ears, bandana and tail.

## Source and verification

The drawing code is [draw_species.py](mascot-species/source/draw_species.py), with Fluffy's original artwork in [fluffy.py](mascot-species/source/fluffy.py). [lighting.py](mascot-species/source/lighting.py) shares rendering tools, not character anatomy.

PNG dimensions, transparency, SVG references, and source provenance are checked by the builder. Browser verification covers all eleven characters, six actions, palette controls, exports, pause/replay, reduced motion, and startup from local files on desktop and mobile. Nine review animations are sampled at 60 Hz; live frame rate depends on the browser and device. Reports and screenshots are included in [the review folder](mascot-species/review/).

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

This repository contains mascot artwork, design tools, export sources and organized curriculum material. It does not yet contain or deploy an application interface.

## Interactive curriculum development

The curriculum now includes distinct prediction/implementation/debugging activities, explicit completion competencies, track-appropriate portfolio projects, and a deterministic checker with Python/JavaScript Docker execution and a local API. AI review is blocked until required deterministic checks pass. Other runtime and original project adapters remain visibly incomplete.

- [Interactive checker and commands](curriculum/checker/README.md)
- [Completion competency gate](curriculum/CORE-COMPETENCIES.md)
- [Recommended language additions](curriculum/LANGUAGE-EXPANSION.md)
