# FluffyCode · Dark learning UI

Revision 3 uses a black background and Nubi's violet, teal, and peach palette. Lesson names, duration, completion status, a current lesson objective, and clear next actions give the path useful density. The controls have a lit face, a darker bevel, a weighted base, and contact shadows. Nubi appears on completion. Hearts and gem currency are excluded.

- [Open the local prototype](dark/index.html).
- [Desktop preview](review/dark/desktop-dashboard.png), 1440 × 1000.
- [Mobile review sheet](review/dark/mobile-flow.png), with three 390 × 844 screens.
- [Design decisions](dark/DESIGN.md).
- [Existing Figma file](https://www.figma.com/design/c2FYr61URRa2df0LPnPI77) **still contains revision 2**. Figma's Starter quota rejected the revision 3 edit.

The HTML prototype runs locally and includes answer selection, a hint, correctness feedback, and the path → question → completion → path sequence. It is a design template with illustrative learner data, not the application learning runtime. DM Sans and Roboto Mono are bundled under the OFL; the filled streak flame comes from Phosphor under MIT. The Nubi asset is a snapshot of the approved committed artwork, preserving changes being made elsewhere in the workspace.

`source/figma-dark/` contains the pending editable Figma scripts. They reconstruct frames, text, vector icons, reusable components, and the approved mascot instance from measured browser layout. They have not been executed or visually reviewed in Figma. No complete-screen raster is imported as the design.

To regenerate the previews and pending Figma source with locally installed Chrome, Node 22+, and Python with Pillow:

```powershell
node ui-template/source/render-dark.mjs
python -B ui-template/source/create-dark-review.py
python -B ui-template/source/prepare-dark-figma.py
```

Revision 2 exports remain in `review/`; the initial Figma authoring source is preserved in `source/build-template.js` and `source/simplify-template.js`. Automatic approval review blocked cleanup of two generated Chrome profiles; those local folders are ignored by Git.

GitHub publication is pending explicit user approval.
