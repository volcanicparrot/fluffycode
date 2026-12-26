# Pending Figma revision 4

These scripts are generated from the local browser layout, not from a screenshot. They reconstruct editable frames, text, vector icons, and reusable component instances. Nubi uses the existing approved asset component `3:15`.

Run `00-tokens.js`, then the numbered screen scripts, using Figma MCP `use_figma` in the existing template file and the existing file session. Each request is below 100 KiB. The scripts retain screen IDs and author prototype navigation.

This is pending screen authoring source: Figma's Starter quota blocked execution, so appearance and API compatibility have not yet been checked in Figma. Do not report these as applied changes. The browser geometry uses absolute positions for faithful reconstruction; CSS flex layouts remain available in the local prototype source. The local JavaScript state machine, answer checking, storage, and unlock logic are not reproduced by these static screen scripts.

Recreate the source after a local UI change with `node ui-template/source/render-dark.mjs` followed by `python -B ui-template/source/prepare-dark-figma.py`.

## License

The original Figma source and documentation are licensed under **CC BY-NC 4.0**. Commercial use requires separate written permission. See the repository [LICENSE](../../../LICENSE).
