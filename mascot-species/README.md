# Fluffy & friends

**Fluffy is FluffyCode's main mascot.** A mischievous mint cat with soft triangular
ears, whiskers, round paws, a curled tail, an apricot bandana and one tiny fang.
Enormous feelings. Questionable plans. Always on your side.

The ten earlier characters are the supporting cast. Their original body plans
remain distinct; their expressions and acting now reflect their personalities.
The art uses flat colour and restrained cel shadows rather than a glossy 3D look.

## Meet Fluffy

- [Main character artwork](review/meet-fluffy.png)
- [Six expressions and action poses](review/fluffy-expressions.png)
- [Complete cast](new-species-lineup.png)
- [Character and acting direction](DESIGN.md)
- [Open the offline character studio](customizer.html)

## Motion previews

These PNG files are looping APNGs. A compatible browser plays them; some image
viewers display only their first frame.

| Fluffy's action | Acting |
|---|---|
| [Idle](review/fluffy-idle-60fps.png) | Breathe, notice something, glance back |
| [Wave](review/fluffy-wave-60fps.png) | Notice the viewer, lean in, raise a paw, wave, settle |
| [Point](review/fluffy-point-60fps.png) | Look first, lean and indicate with a soft paw |
| [Cheer](review/fluffy-cheer-60fps.png) | Crouch, leap, happy eyes, arms up, soft landing |
| [Think](review/fluffy-think-60fps.png) | Head tilt, searching gaze, raised eyebrow, paw to cheek |
| [Oops](review/fluffy-oops-60fps.png) | Startle, surprised mouth, a wobble, smile and recover |

Fluffy has soft connected limbs and paws, an independent head, expressive eyes
and mouth drawings, and overlapping ear, bandana and tail motion. There is a
neutral beat and recovery in each loop, rather than a continuous idle bounce.

Supporting performances include [Mimi's hesitant wave](review/mimi-wave-60fps.png),
[Zip's running victory leap](review/zip-cheer-60fps.png), and
[Dot's victory dance](review/dot-cheer-60fps.png). Bop wobbles, Nova drifts, Sage
nods slowly, and Mochi stirs a sleepy tail and wing. [All review poses](review/action-poses.png).

## Studio

Open **customizer.html** directly in current Chrome or Edge. No server, package
installation, account or network connection is needed. Fluffy is the default.
The HTML under source/ is an authoring template; opening it forwards to the
working studio and preserves the requested character and action.

Choose **Still**, **Idle**, **Wave**, **Point**, **Cheer**, **Think**, or **Oops!**.
Pause holds a pose, Play resumes it, and Replay restarts the action. The preview
pauses when offscreen or when its browser tab is hidden. Reduced-motion
preferences suppress movement and preserve an intentional static pose.

Change skin, clothing/body detail and accent colours; derived tones follow.
Apply a palette to the whole cast or reset one character. Optional local storage
remembers colours. Preview backgrounds are excluded from exports; the ground
shadow can be included or removed.

- **SVG:** recoloured, editable still vector.
- **PNG:** transparent 1536 × 1536 still artwork.
- **Animated SVG:** portable looping vector using the selected colours and action.
  When Still is selected, the animated export uses Wave.

All **66 character/action combinations** are supplied under animations/ with
baked colours and embedded CSS. No JavaScript animation runtime is required.
Live playback follows the display refresh rate; it is not a universal 60 FPS
performance guarantee. The nine review clips are deterministically sampled at
60 Hz; [the receipt](review/motion-validation.json) records durations and hashes.

## Cast

| Character | Role |
|---|---|
| **Fluffy** | **Main mascot; curious, impulsive, affectionate and resilient** |
| Nubi | Welcoming friend in a familiar hoodie |
| Zip | Restless sprinter with an impatient, confident grin |
| Mimi | Gentle introvert with a shy sideways glance |
| Pip | Wide-eyed cyclops, perpetually asking one more question |
| Bop | Goofy four-pawed loaf and enthusiastic troublemaker |
| Sage | Shelled wanderer with a calm, deliberate nod |
| Nova | Dreamy floating jelly with trailing limbs |
| Dot | Precise automaton with rectangular eyes and a tidy little smile |
| Lux | Exuberant, expressive star creature |
| Mochi | Sleepy curled dragon with a twitching tail and wing |

## Integration

Use animations/fluffy-wave.svg in an image element or inline it. Static vector
art lives in svg/fluffy.svg; transparent PNG art is in png/fluffy.png. Character
metadata marks Fluffy with `flagship: true`. The studio accepts links such as
customizer.html?character=fluffy&motion=cheer.

The source SVG exposes skin, outfit, accent and derived tone variables. Use all
tones from the studio for live inline recolouring. CSS outside an image element
cannot recolour its SVG; export baked colours in that case. IDs are namespaced
by character; duplicate inline instances need unique ID prefixes and updated
fragment/ARIA references. Animated SVGs contain the same CSS as the studio.

## Rebuild

Requires Python with Pillow, local Chrome, and Node 22+. Scripts do not install
dependencies or download assets. Run from the repository root:

```powershell
python -B mascot-species/source/draw_species.py
python -B mascot-species/source/build_animations.py
python -B mascot-species/source/verify_customizer.py --motion
python -B mascot-species/source/compose_fluffy_review.py
python -B mascot-species/source/package_species.py
```

The browser verifier checks every character and all six actions, standalone
exports, file startup, storage failure, palette editing, pause/replay, facial
acting, reduced motion, and desktop/mobile layouts. --motion additionally
renders the nine APNG clips and six principal Fluffy poses. The package script
checks source/output consistency and rebuilds new-species-mascot-kit.zip.

To rebuild only Fluffy, use draw_species.py --only fluffy, followed by
draw_species.py --sheet-only and the remaining commands. Historical mascot kits
and the older review/style-comparison.png remain earlier design snapshots.
