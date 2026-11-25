# Repository Guidelines

## Project Structure & Module Organization

This repository contains source assets and learning materials, not a deployable application. `mascot/` holds the original Nubi artwork; `mascot-collection/` preserves an earlier family; and `mascot-species/` contains the current approved designs, SVG/PNG exports, customizer, drawing sources, and review evidence. `curriculum/` contains readable course guides, machine-readable JSON under `data/`, authoring utilities under `authoring/`, and validation fixtures/reports under `validation/`. Root-level ZIP files are distributable kits; update them only when their contents change intentionally.

## Build, Test, and Development Commands

Run commands from the repository root in PowerShell. Curriculum tools use only Python's standard library:

```text
python -B curriculum/authoring/build_curriculum.py
python -B curriculum/authoring/verify_fixture_oracles.py
python -B curriculum/authoring/validate_curriculum.py
```

The builder regenerates curriculum guides/data; verification checks fixture expectations; validation checks structure and refreshes reports/indexes and the material archive. Mascot artwork requires Python with Pillow and locally installed Chrome:

```text
python mascot-species/source/draw_species.py
python mascot-species/source/verify_customizer.py
```

The second command additionally requires Node 22+. Open `mascot-species/customizer.html` in current Chrome or Edge for manual interaction. These checks do not execute learner programs or validate curriculum runtime compatibility.

## Coding Style & Naming Conventions

Use four spaces and `snake_case` for Python; keep scripts dependency-light and avoid automatic installation or network access. Use UTF-8 Markdown and JSON; retain the curriculum JSON's two-space indentation and trailing newline. Keep course IDs and filenames lowercase kebab-case (for example, `beta-assembly.json`); mascot asset filenames use lowercase character IDs (for example, `nubi.svg`). Treat SVGs and authored source/specifications as source files and regenerate derived exports through their scripts.

## Testing Guidelines

There is no repository-wide test runner or declared coverage threshold. Run the relevant curriculum fixture and validation commands after content/data edits. For mascot source or customizer changes, rebuild and run the local verifier; review desktop/mobile evidence when changing browser behavior. Update validation receipts only by running the corresponding verifier.

## Commit & Pull Request Guidelines

The available Git history has one commit, with an imperative subject (`Add approved mascot family and colour customization tools`); use concise imperative subjects. PRs should summarize affected directories and generated files, list the validation commands run, link related issues when applicable, and include screenshots for visual/browser changes. Keep generated bundles and reports in sync with intentional source changes.
