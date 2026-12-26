# FluffyCode · Dark learning UI

Revision 5 builds on the learning loop with a monochrome, Liquid Glass-inspired treatment: translucent grayscale surfaces, soft blur, reflective edges, and readable reduced-transparency fallbacks. The interface keeps three short challenges, immediate explanations, earned progress, and a next skill that unlocks when you finish. Nubi still appears on completion, rendered in grayscale.

- [Open the local prototype](dark/index.html).
- [Open the hosted prototype](https://volcanicparrot.github.io/fluffycode/).
- [Desktop preview](review/dark/desktop-dashboard.png), 1440 × 1000.
- [Mobile Learn](review/dark/mobile-learn.png), [quiz feedback](review/dark/mobile-feedback.png), and [completion](review/dark/mobile-complete.png).
- [Field guide](review/dark/field-guide.png), [mobile guide](review/dark/mobile-field-guide.png), and [mobile mini sandbox](review/dark/mobile-mini-sandbox.png).
- [Fill activity](review/dark/mobile-fill.png), [retry feedback](review/dark/mobile-retry.png), and [resume after reload](review/dark/mobile-resume.png).
- [Design decisions](dark/DESIGN.md).
- [Existing Figma file](https://www.figma.com/design/c2FYr61URRa2df0LPnPI77) **still contains revision 2**. The dark and UX revisions remain pending after Figma's Starter quota rejected edits.

The GitHub Actions workflow publishes a static, mobile-accessible preview at the hosted link above. It contains only the prototype and its runtime assets. The HTML prototype includes nine authored challenges in three sequential sessions, contextual hints, retry explanations, a token inserted into code, keyboard controls, a saved return point, daily goal choices, and completion that unlocks practice. Its seven-part first-unit field guide covers assignment, value types, output, f-strings, reassignment, arithmetic, and a small receipt program. Every guide example and quiz opens a lightweight code pad backed by a deliberately small Python-like interpreter with line numbers and Tab indentation. The interpreter supports assignments, numbers, quoted text, arithmetic, `print()` and f-strings; it does not evaluate arbitrary Python or access files, the network, or the host. Browser localStorage holds progress under `fluffycode-learning-loop-v4`. This remains a design prototype with illustrative starter data, not the application learning runtime. The learning content and interaction patterns are original FluffyCode material; they do not reproduce another app's screens, copy, or branding. DM Sans and Roboto Mono are bundled under the OFL; the filled streak flame comes from Phosphor under MIT. The Nubi asset is a snapshot of the approved committed artwork, preserving changes being made elsewhere in the workspace.

For a browser preview with consistent storage, serve this directory locally:

```powershell
python -B -m http.server 8766 --bind 127.0.0.1 --directory E:/FluffyCode/ui-template
```

Then open `http://127.0.0.1:8766/dark/index.html`. The default route adapts to desktop or mobile. The `#lesson` route opens the active session. Pausing with the close control saves your position and returns to the path.

`source/figma-dark/` contains pending editable Figma screen scripts. They reconstruct frames, text, vector icons, reusable components, and the approved mascot instance from measured browser layout. They have not been executed or visually reviewed in Figma. The JavaScript learning state machine lives in the local prototype; generated Figma screens do not implement that state machine. No complete-screen raster is imported as the design.

To regenerate the desktop/mobile previews and pending Figma source with locally installed Chrome, Node 22+, and Python with Pillow:

```powershell
node ui-template/source/render-dark.mjs
python -B ui-template/source/create-dark-review.py
python -B ui-template/source/prepare-dark-figma.py
```

Revision 2 exports remain in `review/`; the initial Figma authoring source is preserved in `source/build-template.js` and `source/simplify-template.js`.

## License

The original prototype, source, and documentation are licensed under **CC BY-NC 4.0**. Commercial use requires separate written permission. Bundled font and icon assets remain under the OFL and MIT licenses noted above. See the repository [LICENSE](../LICENSE).
