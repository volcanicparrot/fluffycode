# Revision 4 · Learning momentum

The prototype now includes a complete three-session sequence: named values and output, a player profile practice, and a receipt calculator challenge. Each session has a read, fill, and apply activity.

## Interaction changes

- The current skill is the main action. Completed lessons expand on request; future lessons have explicit prerequisites.
- A correct answer gets an explanation, 5 XP, and a progress segment. Later correct answers acknowledge a run of accurate answers.
- An incorrect answer gets a specific hint and immediate retry. The hint can also be opened before checking.
- The fill activity places the chosen token directly in the code preview.
- The session saves after selection, feedback, and progression. Pausing returns to a labeled Resume action. Other lesson drafts survive switching to review.
- Completion shows the demonstrated skill, earned XP, first-try count, active session time, the daily goal outcome, and the newly unlocked practice. It offers a next session and Done for now.
- Daily goal choices, a useful progress panel, keyboard input, visible focus, and reduced-motion treatment support repeat use.

## Review evidence

Chrome rendered the desktop at 1440 and 1280 pixels, a centered desktop lesson, and mobile entry, unanswered question, correct feedback, incorrect feedback, reactive fill, completion, and resume after reload. PNGs show actual UI states. The resume capture includes a full reload with saved state. The completion capture advances through the three real question states; its short elapsed time is the capture's actual active time.

The mechanical UX scan is saved in `ux-scan.json`. Palette and button-depth advisories reflect the requested mascot colors and weighted controls. It also reports one 11px text warning and one flush-edge warning; the detector did not identify exact elements for these. The visible desktop and mobile states were reviewed separately. No formal implementation tests were added or run.

This is interaction and visual review, not evidence of retention or learning effectiveness. The two starting completed lessons, 20 starter XP, and 12-day streak remain illustrative. New answers, XP, session state, and completions save on this device. These local changes have not been synced to Figma or pushed to GitHub.
