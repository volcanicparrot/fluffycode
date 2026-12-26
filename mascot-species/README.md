# Fluffy friends: character and motion studio

Ten original characters, refined with flat colors, clear facial features, and small cel-shaded edges. Nubi keeps its large head, curled feelers, hoodie, and coding badge. Every creature retains a distinct body plan and two head feelers.

## Preview

- [Before and after](review/style-comparison.png)
- [Full character lineup](new-species-lineup.png)
- [Wave, point, and celebration poses](review/action-poses.png)
- [Local character and motion studio](customizer.html)
- [Nubi waving at 60 FPS](review/nubi-wave-60fps.png)
- [Pip pointing at 60 FPS](review/pip-point-60fps.png)
- [Dot celebrating at 60 FPS](review/dot-cheer-60fps.png)

The last three files are looping animated PNGs. A viewer that supports APNG plays them; other viewers show their first frame.

## Characters

| Name | Body plan | Personality |
|---|---|---|
| Nubi | Oversized-head alien with a little hoodie | Welcoming |
| Zip | Tapered teardrop head, narrow torso, long running legs | Restless, daring |
| Mimi | Pear body, small low-set face, floppy feelers | Gentle, quiet |
| Pip | Egg-shaped creature with one enormous eye | Inquisitive |
| Bop | Wide loaf body on four splayed paws | Bouncy, cheeky |
| Sage | Domed shell, small forward head, low four-legged body | Patient, observant |
| Nova | Floating bell body, scalloped rim, hanging limbs | Dreamy |
| Dot | Rounded-square head, block torso, chunky feet | Methodical |
| Lux | Soft five-lobed star with no separate head | Expressive |
| Mochi | Long-snouted baby dragon with a curled tail and folded wing | Cosy |

## Actions and colors

Open customizer.html in Chrome or Edge. Choose a character, then select **Still**, **Wave**, **Point**, or **Cheer**. Each action has an explicit hand/arm pose, and the motion adds a wrist wave, body sway, reaching gesture, or anticipation and bounce.

The complete page is **mascot-species/customizer.html**; it can be opened directly without a server. The HTML under source/ is an authoring template and forwards to the complete page when opened. For a standalone copy, copy customizer.html rather than the source template.

The three base color controls edit skin, clothing/body detail, and accents. Apply a palette to all ten, reset one character, choose a preview background, or hide the ground shadow. Palettes are remembered in local browser storage when it is available.

Exports:

- **SVG**: transparent, recolored still vector.
- **PNG**: 1536 × 1536 transparent still.
- **Animated SVG**: self-contained looping vector with the selected colors and action. If Still is selected, this exports Wave.

The animations directory includes all **30 character/action combinations** with baked colors. Animation uses CSS transforms and opacity without a JavaScript frame loop. Playback follows the browser and display refresh rate; live 60 FPS cannot be guaranteed on every device. The three APNG review clips are deterministic samples at 60 FPS. Timing and hashes are recorded in [the motion receipt](review/motion-validation.json).

All animated SVGs respect the reduced-motion preference and display a static action pose in that mode. Still is available in the studio for an entirely neutral pose.

## Integration

Use a generated file such as animations/nubi-wave.svg through an image element, or inline it. Each file includes its CSS and resolved colors; no network requests, packages, or accounts are needed. The studio also runs offline.

The static SVG sources expose skin, outfit, accent, and derived color variables. For live inline recoloring, apply all tones from the studio. CSS cannot recolor an SVG inside an image element; use the studio export to bake colors for that case.

IDs are namespaced per character. Give duplicate inline instances their own ID prefixes and update fragment and ARIA references. The shared [motion stylesheet](source/motion.css) is the same one embedded in animated exports.

## Rebuild and verification

Requires Python with Pillow, local Chrome, and Node 22+ for browser checks. The scripts do not install dependencies or download anything.

~~~powershell
python -B mascot-species/source/draw_species.py
python -B mascot-species/source/build_animations.py
python -B mascot-species/source/verify_customizer.py --motion
python -B mascot-species/source/package_species.py
~~~

Omit --motion for browser checks and desktop/mobile screenshots without regenerating the APNG clips. Rebuild just one character with draw_species.py --only mochi, then run draw_species.py --sheet-only and build_animations.py.

build_animations.py --comparison optionally regenerates the style comparison using the artwork in the current Git HEAD as its before image; it requires the repository history. Ordinary rebuilds work without Git and preserve that design review image.

The builder verifies vector references, two head feelers, transparency, dimensions, and PNG source hashes. Browser checks cover all characters and actions, palette editing, validation, exports, and responsive controls. The package script checks source/output consistency and rebuilds new-species-mascot-kit.zip atomically. Other mascot kits remain historical snapshots.

## License

The original characters, source code, exports, and studio in this collection are licensed under **CC BY-NC 4.0**. Commercial use requires separate written permission. See the repository [LICENSE](../LICENSE).
