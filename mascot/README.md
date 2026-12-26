# Meet Nubi

An original cartoon alien mascot for FluffyCode: a curious, cuddly little coding companion.

## Character direction

Nubi is friendly rather than futuristic. A big bean-shaped head, two soft curled tentacles, short limbs, sparkling eyes, and a small open smile make him feel approachable to children. The mint hoodie connects him to the app without turning him into a robot or an astronaut. His raised mitten-like hand is a welcoming hello.

His signature features are:

- **Exactly two head tentacles**, with organically curled tips, not antenna bulbs.
- An oversized **lilac head** and small rounded feet.
- Cream-colored eyes with plum pupils and little catchlights.
- Rose-pink cheeks and a joyful, tooth-free smile.
- A **mint hoodie** with a tiny `</>`-inspired coding patch.
- Thick, rounded plum outlines that stay legible on light backgrounds.

The artwork was drawn as custom SVG paths. It does not use stock character art, external images, or a licensed character template.

## Files

| Asset | Format / size | Use |
|---|---|---|
| [Full-body vector](<nubi-mascot.svg>) | Editable SVG, square viewBox | Main mascot, onboarding, welcome screens, stickers |
| [Full-body transparent PNG](<nubi-mascot.png>) | 2048 × 2048, RGBA | Drop-in artwork for design tools and applications |
| [App avatar vector](<nubi-avatar.svg>) | SVG, mint rounded-square background | Profile avatar and app identity |
| [App avatar PNG](<nubi-avatar.png>) | 1024 × 1024, RGBA | App/avatar mockups; transparent outside rounded corners |
| [Head vector](<nubi-head.svg>) | SVG, transparent | Chat bubble, small companion illustration |
| [Head transparent PNG](<nubi-head.png>) | 1024 × 1024, RGBA | Overlay the face on your own background |
| [Character presentation](<nubi-character-sheet.png>) | 1800 × 1280, RGB | Review the character and palette together |
| [Export checks](<export-validation.json>) | JSON | XML, internal references, PNG dimensions, transparency, and bounds |
| [Local renderer](<source/render_mascot.py>) | Python + Pillow + local Chrome | Reproduce raster exports after editing the master |

The SVG remains the source of truth. The avatar and head exports reuse its original face and tentacle groups.

## License

This original artwork is licensed under **CC BY-NC 4.0**. Noncommercial use may include copying and adaptation with attribution; commercial use requires separate written permission. See the repository [LICENSE](../LICENSE).

## Palette

| Name | Hex | Role |
|---|---|---|
| Lilac | `#C5A1F3` | Alien skin |
| Mint | `#8DDCBD` | Hoodie and supporting app accents |
| Rose | `#F3A3BD` | Cheeks and tongue |
| Plum | `#49345D` | Outlines, eyes, and mouth |
| Milk | `#FFF9F1` | Eye whites and coding patch |

The face and clothing use restrained tonal gradients to give the illustration a soft, rounded cartoon finish. The main mascot and head exports have no background or baked-in ground shadow.

## Usage

- Prefer the full body at approximately **160 px or larger**. Use the avatar/head for smaller placements.
- Keep both tentacle curls visible. Do not crop them off to fill an avatar.
- Keep a little breathing room around the silhouette; the full-body export already has transparent padding.
- At very small favicon sizes, use a purpose-made simplified mark rather than shrinking the full illustration without review.
- Avoid stretching, flipping the coding patch, harsh dark backgrounds without an additional separation treatment, or recoloring the eyes and outline independently.
- Suggested accessible text: **“Nubi, a smiling lilac alien with two curled tentacles, wearing a mint hoodie and waving hello.”** For purely decorative use, an empty alt value is appropriate.

### Web example

```html
<img
  src="/assets/nubi-mascot.svg"
  width="320"
  height="320"
  alt="Nubi, a smiling lilac alien with two curled tentacles, waving hello."
/>
```

No app interface files were present in this workspace. These are standalone design assets, not an installed UI change or a platform-specific app-icon build.

## Re-export locally

The renderer uses the locally installed Chrome at the path defined in its source and Pillow from the provided Python environment. It makes no downloads and starts no web server.

```powershell
python mascot/source/render_mascot.py
```

From a Python environment with Pillow available, this regenerates the avatar/head SVGs, PNGs, character presentation, and validation receipt. To rebuild only the presentation after changing its layout:

```powershell
python mascot/source/render_mascot.py --sheet-only
```
