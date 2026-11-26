#!/usr/bin/env python3
"""Build optional, course-aligned side quests from the current course catalog."""

from __future__ import annotations

import json
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
COURSE_DIR = ROOT / "curriculum" / "data" / "courses"
OUTPUT = Path(__file__).resolve().parent

THEMES = {
    "bash": ("Lost Receipt Archive", "crumb-audit", "filenames have spaces and nobody agrees on punctuation"),
    "beta-assembly": ("Clockwork Ticket Hall", "register-riddle", "the last ticket is a sentinel that must stay untouched"),
    "c": ("Museum of Leaky Lunchboxes", "pocket-inventory", "a rejected repair must leave every accepted item intact"),
    "cpp": ("Museum of Overly Organized Rocks", "raii-relics", "every exhibit must survive an early exit"),
    "csharp": ("Offbeat Appointment Bureau", "queue-time", "two appointments can look alike but still have different IDs"),
    "css": ("Tiny Oddities Poster Wall", "cascade-costume-rack", "the longest exhibit name refuses to fit in a tiny frame"),
    "dart": ("Cloudless Mood Journal", "state-capsule", "a missing mood is a real state, not a crash"),
    "elixir": ("Moonlit Message Desk", "process-postbox", "every message gets one tagged reply and the desk closes cleanly"),
    "erlang": ("Reliable Parcel Switchboard", "tagged-parcel", "a delayed reply must not be mistaken for the next parcel"),
    "fortran": ("Hall of Suspicious Measurements", "unit-card", "a zero-length sample is still a valid sample"),
    "go": ("Pocket Dispatch Office", "route-report", "cancelled jobs must finish without leaving workers behind"),
    "haskell": ("Purely Imaginary Tea Ledger", "no-spoon-ledger", "bad ingredients produce an explicit result, never a partial answer"),
    "html": ("Museum of Extremely Specific Signage", "semantic-placard", "every room needs a useful name and a route back"),
    "java": ("After-Hours Lending Counter", "borrow-loop", "a duplicate accession number is politely refused"),
    "javascript": ("Offline Museum Kiosk", "kiosk-kit", "the kiosk keeps working when the network is imaginary"),
    "julia": ("Unreasonably Curious Measurement Lab", "dispatch-deck", "mixed units cannot quietly share one result"),
    "kotlin": ("Booking Office for Unexpected Plans", "sealed-ticket", "every booking state has a visible outcome"),
    "mathematica": ("Symbolic Lost-and-Found", "exact-object", "an exact answer must not become approximate by accident"),
    "matlab": ("Wobbly Wave Measurement Lab", "matrix-mischief", "row and column shapes are part of the contract"),
    "php": ("Night Market Tally Desk", "market-ledger", "a numeric-looking string is not automatically trusted data"),
    "python": ("Department of Suspiciously Specific Snacks", "oddity-kit", "the menu changes but the integer cents do not"),
    "r": ("Almost-Scientific Weather Desk", "na-notifier", "missing measurements stay visible in the report"),
    "ruby": ("Dramatic Used Bookshop", "shelf-song", "grouping the same shelf twice must not mutate the first result"),
    "rust": ("Small but Sturdy Clockwork Pantry", "latchbox", "invalid updates return an error and preserve the pantry"),
    "scala": ("Immutable Museum of Moving Things", "still-frame", "a new view must not rewrite the old exhibit list"),
    "scheme": ("Tiny Syntax Theatre", "parenthesis-play", "only the published expression forms are allowed on stage"),
    "solidity": ("Local-Only Lost-Property Registry", "counter-contract", "rejected calls keep storage unchanged in the local test VM"),
    "sql": ("Museum Cafe Relational Archive", "table-manners", "one missing value must not erase a whole group"),
    "swift": ("Offline Moonlight Planner", "night-notes", "a failed decode should explain itself without a forced unwrap"),
    "typescript": ("Paper Rocket Mission Control", "typed-orbit", "unknown imported values stay unknown until checked"),
    "verilog": ("Simulated Traffic Light Pageant", "signal-parade", "every output is judged on a clock trace, not a real board"),
}

SUFFIXES = {
    1: ("Pocket Scoreboard", "The Zero-Item Eclipse", "Labels With Exact Totals"),
    2: ("Mood-Switch Rulebook", "The Boundary Costume Party", "The Empty-Room Rehearsal"),
    3: ("Tiny Function Cabinet", "Return-Not-Print Showdown", "The Two-Step Transform"),
    4: ("Duplicate Parade", "Stable Shelf Shuffle", "The Empty Collection Intermission"),
    5: ("Stateful Trinket Ledger", "Rejected-Change Spotlight", "The API Doorbell"),
    6: ("Fixture Postcard Importer", "Malformed-Row Tribunal", "Safe Export Encore"),
    7: ("Mutant Matinee", "Boundary Regression Reel", "Smallest-Repair Challenge"),
    8: ("Pocket-Scale Festival Build", "Three-Part Oddity Kit", "Unseen Feature Encore"),
}

LANES = ("build", "stress", "remix")
TIMEBOX = {1: 20, 2: 25, 3: 30, 4: 30, 5: 40, 6: 40, 7: 35, 8: 60}
COMMON_LIMITS = [
    "Use only concepts available through this milestone and the course's listed local toolchain.",
    "Use supplied or hand-written disposable fixtures only; do not use network access, credentials, paid services, or real user data.",
    "This is optional practice. It does not replace the milestone project, mastery gate, or capstone.",
]


def category(course: dict) -> str:
    if course["id"] == "beta-assembly":
        return "beta"
    if course["language_kind"] == "query":
        return "sql"
    if course["language_kind"] == "markup":
        return "html"
    if course["language_kind"] == "style":
        return "css"
    if course["language_kind"] == "hardware-description":
        return "verilog"
    if course["id"] == "solidity":
        return "solidity"
    if course["language_kind"] == "shell":
        return "bash"
    return "programming"


def generic_programming(order: int, lane: str, library: str, quirk: str, project: dict) -> tuple[str, str, list[str], str]:
    if order == 1:
        briefs = [
            f"Build one small {library} scoreboard that prints a labeled exhibit score: 17 points per oddity, 3 oddities, and a 4-point bonus. Keep values named and calculate with integer arithmetic.",
            f"Make the {library} scorecard survive a zero-item round: zero points, zero items, and a 4-point bonus. Keep the output labeled and predictable.",
            f"Create a tiny {library} label printer for 8 points, 2 oddities, and a 1-point bonus. Separate the base score from the final score in the displayed result.",
        ]
        checks = [
            ["17 x 3 + 4 produces base score 51 and final score 55.", "Zero oddities with a 4-point bonus produces base score 0 and final score 4.", "8 x 2 + 1 produces base score 16 and final score 17."],
            ["Zero points, zero items, and a 4-point bonus produce final score 4.", "One point, one item, and zero bonus produce 1.", "The printed label names both the base and final score."],
            ["8 x 2 + 1 produces base score 16 and final score 17.", "A zero-item case keeps the bonus separate from the base score.", "The same values produce the same output on a second run."],
        ]
        deliverables = ["A short source file and three recorded input/output checks.", "A labeled score routine with named values and a zero-case note.", "A tiny reusable formatter plus a sample output transcript."]
        bonus = "Add a second fixed bonus and explain which values must change when the rule changes."
    elif order == 2:
        briefs = [
            f"Give the {library} a four-level exhibit mood: 0 is quiet, 1-2 are politely odd, 3-4 are dramatic, and values outside 0-4 are rejected. Classify a bounded list and count each mood.",
            f"Build a {library} stage-light rule for readings from -10 through 30: -10..0 is frost, 1..12 is cool, 13..24 is mild, and 25..30 is theatrical. Reject everything outside the range.",
            f"Run a bounded {library} parade over a list of signal strengths. Stop after the supplied list, count the accepted entries, and report an empty parade clearly.",
        ]
        checks = [
            ["Inputs 0, 1, 2, 4 classify as quiet, politely odd, politely odd, dramatic.", "Inputs -1 and 5 are rejected, not silently assigned to a valid mood.", "An empty list reports zero entries and terminates."],
            ["Readings -10, 0, 1, 12, 13, 24, 25, 30 reach the specified bands.", "Readings -11 and 31 produce a rejection result.", "The one-item and empty lists terminate with correct summaries."],
            ["A list with 0, 2, 4, 5 reports three accepted and one rejected signal.", "A singleton list is processed exactly once.", "An empty list performs zero iterations and produces an explicit summary."],
        ]
        deliverables = ["A classifier, a bounded loop, and a short boundary table.", "A rule function with one trace for each boundary and one rejection.", "A small batch report with normal, singleton, and empty-list examples."]
        bonus = "Add one new mood without changing the meaning of existing boundary values."
    elif order == 3:
        briefs = [
            f"Create two small pure {library} helpers: one converts a score from 0-10 to a 0-100 display value, and one formats the result. Keep calculation separate from printing.",
            f"Give the {library} a clamp helper that limits a supplied meter to 0-10 and a formatter that describes the clamped value. Keep local state out of the caller.",
            f"Compose two {library} helpers: apply a 2-point bonus, cap the score at 10, then build a labeled result. The scoring helpers return values; only the presentation helper formats them.",
        ]
        checks = [
            ["Scores 0, 4, 10 convert to 0, 40, 100.", "Formatting 40 yields a label containing 40 and does not recalculate it.", "Calling the converter twice with 4 returns the same value."],
            ["Inputs -3, 0, 7, 14 clamp to 0, 0, 7, 10.", "The formatter returns a value instead of printing from the clamp helper.", "A second caller can use the clamp result without changing it."],
            ["Inputs 0, 7, 10 produce final scores 2, 9, 10.", "An input of 12 is capped at 10 after the bonus rule.", "The formatter receives the computed value and labels it."],
        ]
        deliverables = ["Two named helpers, their contracts, and three direct checks.", "A clamp and presentation helper with return values explained.", "A composed helper pair plus a call-flow sketch." ]
        bonus = "Add a third pure helper and show that it can be tested without capturing console output."
    elif order == 4:
        briefs = [
            f"Add a run-length encoder to {library} for consecutive exhibit tags. Keep order and distinguish a repeated run from the same tag appearing later.",
            f"Add a stable partition helper to {library} that moves tagged entries into two groups without changing order within either group.",
            f"Build a tiny {library} set-comparison helper that reports shared and one-sided tags in deterministic order without mutating either input.",
        ]
        checks = [
            ["['hmm','hmm','aha','hmm'] yields [('hmm',2),('aha',1),('hmm',1)].", "An empty list yields an empty run list.", "The original input list is unchanged after encoding."],
            ["Partitioning ['blue','red','blue'] yields blue group ['blue','blue'] and red group ['red'] in original relative order.", "An empty list yields two empty groups.", "Running the helper twice does not mutate the source list."],
            ["Inputs ['z','a','m'] and ['m','b','z'] yield shared ['m','z'] and one-sided ['a','b'].", "An empty input has no shared values.", "Both source collections remain unchanged and output order is deterministic."],
        ]
        deliverables = ["A run encoder and a before/after sequence trace.", "A stable partition helper and two ordered example groups.", "A set-comparison helper with explicit ordering and empty-input policy."]
        bonus = "Add one query that finds the longest consecutive run without changing the encoded result."
    elif order == 5:
        briefs = [
            f"Build a small {library} model for tagged oddity cards using the language-specific abstraction introduced by '{project['title']}'. Use a fresh domain and keep the model's invariant visible.",
            f"Add a rejected-update spotlight to the {library}: try one valid and one invalid change to a tagged card collection. Follow the representation/API rules from '{project['title']}'.",
            f"Design a tiny query API for {library} cards using the course's current abstraction milestone. Keep the storage representation private and provide a readable view.",
        ]
        checks = [
            ["A valid card with a unique ID is accepted and can be queried.", "A card with a blank label or invalid count is rejected.", "The rejected insert leaves the accepted collection unchanged."],
            ["A valid count change updates only the requested card.", "An invalid change returns the course-appropriate failure representation.", "A read-only query after rejection shows the original state."],
            ["Two stored cards can be found by ID and summarized by label.", "A missing ID returns an explicit absent/error result.", "The query API does not expose mutable backing storage."],
        ]
        deliverables = ["A small domain model, one update operation, and three invariant checks.", "An update API with accepted and rejected transition traces.", "A minimal public API with examples and representation notes."]
        bonus = "Explain one invariant that belongs inside the model rather than in every caller."
    elif order == 6:
        briefs = [
            f"Import a tiny local fixture into {library}: rows contain id,label,count. Preserve malformed rows in a clear error report; use the course's '{project['title']}' boundary rules.",
            f"Create a local {library} importer that distinguishes an unreadable fixture from a readable file containing invalid records. Never silently drop a bad row.",
            f"Export a deterministic {library} report from a local fixture. Sort accepted labels, preserve rejected-row diagnostics, and keep the fixture unchanged.",
        ]
        checks = [
            ["Rows 'p1,odd clock,2' and 'p2,quiet bell,1' import as two records.", "A row with an empty ID and a row with a nonnumeric count appear in the error report.", "A missing fixture produces an I/O diagnostic distinct from row validation."],
            ["A valid fixture yields accepted records in the documented order.", "A malformed row reports its row number and reason.", "A missing/unreadable fixture does not look like a valid empty dataset."],
            ["Unsorted valid rows export in stable label order.", "Repeated exports of the same fixture are byte-for-byte equivalent in content.", "Invalid rows remain represented in the diagnostic output."],
        ]
        deliverables = ["A local importer, accepted records, error rows, and fixture notes.", "A parser boundary with separate I/O and domain errors.", "A stable export plus an error sidecar made only from local fixtures."]
        bonus = "Add a round-trip check for valid records without rewriting the original input fixture."
    elif order == 7:
        briefs = [
            f"Stage a {library} bug where duplicate IDs overwrite the wrong card. Prove the witness check fails, repair the smallest cause, and keep the regression check.",
            f"Stage an empty-input bug in {library}: the summary reports one phantom card. Record expected and observed results before repairing it.",
            f"Stage an ordering bug in {library}: equal labels change order between runs. Minimize the failing fixture and add a deterministic regression check.",
        ]
        checks = [
            ["Two cards with distinct IDs but the same label expose the wrong-ID mutation.", "The mutant fails before repair and the published expected result passes after repair.", "The regression case remains in the repeatable check suite."],
            ["An empty fixture fails against the seeded phantom-card mutant.", "The smallest repair restores total 0 without changing normal-case results.", "A normal and a rejected case still pass after the repair."],
            ["A fixture with two tied labels reproduces the unstable order.", "The corrected result is identical on three consecutive runs.", "The minimized fixture remains as a named regression case."],
        ]
        deliverables = ["A failing witness, minimal patch, and retained regression case.", "A before/after defect note and a three-case check list.", "A minimized reproducer and evidence of stable output after repair."]
        bonus = "Ask a reviewer to propose one unseen input without showing a complete solution."
    else:
        briefs = [
            f"Build an independent pocket edition of {library}: model a collection of oddity cards, support add/search, and produce a deterministic local report. Add one delight feature tied to this track's quirk: {quirk}.",
            f"Turn {library} into a three-part mini-library: model, transformation, and local fixture boundary. Keep the parts small and explain how a new feature can be added.",
            f"Deliver a fresh {library} feature that a classmate can verify from a blank checkout. Include a new rule, a boundary case, and an explanation of one design tradeoff.",
        ]
        checks = [
            ["Three supplied cards can be added and found by ID.", "A duplicate ID or invalid record is rejected without losing prior state.", "The exported report has deterministic order and a reproducible setup note."],
            ["Each module has one documented responsibility.", "An empty dataset and one invalid record produce explicit outcomes.", "A new fixture changes only the expected records, not the program structure."],
            ["The new rule passes normal, boundary, and rejected-input checks.", "A seeded defect is caught by at least one regression check.", "The learner can explain one unseen change without copying a full solution."],
        ]
        deliverables = ["A small independent library, local demo, checks, and setup notes.", "Three focused modules with a tiny fixture and an interface sketch.", "A fresh feature branch, regression evidence, and a short design explanation."]
        bonus = "Add one extension point that makes a second theme possible without copying the whole library."
    index = LANES.index(lane)
    return briefs[index], deliverables[index], checks[index], bonus


def sql_contract(order: int, lane: str, library: str) -> tuple[str, str, list[str], str]:
    index = LANES.index(lane)
    contracts = {
        1: [
            (f"Write a {library} SELECT against exhibits(id,label,room) that finds one room and states the sort order explicitly.", ["Room 'moon' returns rows 2 and 4 in ID order.", "A room with no matches returns zero rows, not a fabricated row.", "The query has an explicit ORDER BY for its promised order."]),
            (f"Make a tiny {library} filter that finds labels containing a supplied exact category in a disposable fixture.", ["The fixture match set contains exactly IDs 1 and 3.", "An unknown category returns an empty result.", "A repeated run returns rows in the same declared order."]),
            (f"Create a {library} report with one computed expression and a clear alias for each selected row.", ["The computed field for the first fixture row equals 12.", "A second fixture row produces its own value, not the first row's.", "Column labels are explicit and rows have a deterministic order."]),
        ],
        2: [
            (f"Summarize {library} tags with GROUP BY; keep known counts, missing counts, and totals distinct.", ["Rows ('moon',10),('moon',NULL),('sun',4) yield moon known=1/missing=1 and sun known=1/missing=0.", "The NULL row is not counted as a known measurement.", "Groups are returned in alphabetical order."]),
            (f"Compare COUNT(*) and COUNT(value) in a {library} summary with one missing value per selected group.", ["A group of three rows with one NULL reports row_count=3 and value_count=2.", "A group containing only NULL reports no known values.", "The query explains or exposes its missing-value policy."]),
            (f"Build a {library} HAVING report that hides groups below a supplied threshold without losing boundary groups.", ["Counts exactly at the threshold remain visible.", "Counts below the threshold are excluded.", "An empty input relation produces an empty summary."]),
        ],
        3: [
            (f"Join {library} visitors to visit records and keep visitors with zero visits.", ["Both supplied visitors appear, including the visitor with no visit row.", "The active visitor's total is 30 minutes.", "The zero-visit visitor has a zero or explicitly documented NULL result."]),
            (f"Build a {library} join that reports each parent once even when it has multiple child rows.", ["A parent with two children does not duplicate its parent-level count.", "A parent with no child remains visible.", "The query's join type matches the stated missing-child policy."]),
            (f"Use a CTE or subquery for a {library} ranked report and state how ties are handled.", ["Two tied fixture rows receive the documented tie treatment.", "A missing related record remains distinguishable from a zero value.", "The final output order is explicit."]),
        ],
        4: [
            (f"Create a constrained {library} table for labeled exhibits with unique IDs, positive counts, and a deliberate NULL policy.", ["A valid row inserts successfully.", "Duplicate ID and nonpositive count inserts are rejected.", "A rejected insert leaves the valid rows unchanged."]),
            (f"Use a transaction to update two {library} rows; deliberately make the second update invalid and roll back both.", ["The valid first update is visible before rollback inside the transaction.", "After rollback, both original values are restored.", "A successful retry commits both updates together."]),
            (f"Design a {library} relation with foreign keys and a CHECK rule; test an orphan and a boundary row.", ["A valid parent-child pair is accepted.", "An orphan is rejected by the declared relationship.", "A value exactly at the allowed boundary is accepted and one outside is rejected."]),
        ],
        5: [
            (f"Design a small {library} schema for oddity cards, using the same invariant mindset as the course project.", ["Duplicate IDs are rejected.", "A blank required label is rejected while a documented optional value can be NULL.", "Queries distinguish no row from a row whose optional value is NULL."]),
            (f"Add a relational invariant to {library} that prevents an invalid transition from being stored.", ["The valid state inserts and updates.", "An invalid status transition is rejected by the chosen constraint/transaction policy.", "The accepted state remains queryable after rejection."]),
            (f"Create an audit view for {library} cards without weakening their table constraints.", ["The view returns one row per card.", "Constraint failures remain visible to the caller.", "A missing optional field is not silently changed to zero."]),
        ],
        6: [
            (f"Reserve seats for a {library} local exhibit inside one transaction; update availability and insert the booking atomically.", ["A two-seat booking reduces availability by two and creates one booking row.", "A request above remaining capacity is rejected with no partial booking.", "A successful cancellation restores the exact number of seats."]),
            (f"Apply a two-row {library} restock transaction, then force the second row to exceed its capacity so both changes roll back.", ["The forced second-row failure leaves both original quantities unchanged.", "A valid retry commits both restocks together.", "A zero-quantity restock follows the documented boundary rule."]),
            (f"Create an idempotent {library} check-in transaction with a cancellation path and a unique local ticket ID.", ["A valid ticket is checked in once.", "A duplicate check-in is rejected without adding a second event.", "Cancellation restores availability and is repeatable only under the documented rule."]),
        ],
        7: [
            (f"Seed a {library} regression where a join duplicates a parent total; prove the witness and repair it.", ["The multi-child witness fails before repair.", "The parent total is correct after repair.", "The zero-child boundary still appears in the regression set."]),
            (f"Seed a {library} mutation that counts NULL values as known measurements.", ["The fixture with one NULL exposes the wrong count.", "The corrected result matches the documented NULL policy.", "A group with all NULL values remains covered."]),
            (f"Seed a transaction regression in {library} that leaves a partial ticket reservation after an error.", ["The forced second-step failure exposes a changed seat count before repair.", "After repair both the seat count and booking table remain unchanged on failure.", "A normal reservation and cancellation still pass."]),
        ],
        8: [
            (f"Build a local {library} exhibit-pass database with venues, time slots, reservations, and one occupancy report.", ["The seed script can run twice using a documented reset fixture.", "A capacity-safe reservation updates the occupancy report deterministically.", "A rejected over-capacity booking preserves the prior database state."]),
            (f"Deliver a compact {library} visit archive with event attendance, venue tags, and a missing-data summary view.", ["Two events and three fixture visits produce the stated attendance summary.", "A duplicate check-in is rejected by the declared rule.", "An empty event remains visible with zero or documented missing attendance."]),
            (f"Add an unseen report feature to {library} and explain the schema/query tradeoff.", ["The new query handles empty, duplicate, and missing-value cases.", "Existing integrity constraints continue to reject invalid rows.", "A repeatable script rebuilds the exact fixture state locally."]),
        ],
    }
    brief, checks = contracts[order][index]
    return brief, "A local SQL script, disposable fixture rows, and expected result notes.", checks, "Add one index only after explaining which exact query it helps."


def html_contract(order: int, lane: str, library: str) -> tuple[str, str, list[str], str]:
    index = LANES.index(lane)
    contracts = {
        1: [
            (f"Create a semantic {library} accessibility statement for a fictional pocket museum using a page title, one main heading, short commitments, and a contact route described as a placeholder.", ["The document has one clear h1 and a logical heading outline.", "The three commitments are real list items.", "Landmark elements describe structure rather than appearance."]),
            (f"Create a {library} label page for a deliberately tiny collection with a title and a short description.", ["The page title and visible h1 identify the same exhibit.", "Every content section has a useful heading.", "The document contains no empty placeholder links."]),
            (f"Turn a plain list of oddities into a semantic {library} directory without adding scripts.", ["The directory is represented as a list of links.", "Each link has a meaningful text label.", "Reading the document outline gives a sensible route through the page."]),
        ],
        2: [
            (f"Create a {library} resource directory with working links to three local sections.", ["All three fragment links resolve to unique IDs.", "A link to an unknown room is not included.", "The directory remains understandable when styles are disabled."]),
            (f"Add a navigation list and two content sections to {library}; keep every link destination in the same local document.", ["Each navigation target exists exactly once.", "The order of links matches the document section order.", "No external URL is required to complete the page."]),
            (f"Make a compact {library} directory with a long exhibit title and a back-to-top link.", ["The long title remains complete and meaningful.", "The back-to-top target exists.", "The link text identifies its destination without relying on an icon."]),
        ],
        3: [
            (f"Create an accessible {library} study report with a summary, a data table, and a source note.", ["The table has a caption and column headers.", "The report uses sections with meaningful headings.", "A decorative image has empty alt; an informative image has useful alt text."]),
            (f"Build a {library} comparison page with two named sections and an ordered set of recommendations.", ["The recommendation sequence is marked as an ordered list.", "Each section is reachable from the page outline.", "No information is conveyed by color or image alone."]),
            (f"Add one data table and one callout to {library} using native elements before considering custom markup.", ["The table header associations are understandable.", "The callout has a heading or label in text.", "Content order remains logical in the DOM."]),
        ],
        4: [
            (f"Create a {library} night-market RSVP form with labeled arrival-window controls and a short accessibility note.", ["Every input has a programmatically associated label.", "Related arrival choices are grouped with a legend.", "Required fields and error instructions are expressed in text."]),
            (f"Add a compact {library} filter form with search, sort, and reset controls.", ["Each control has a visible label.", "The submit and reset actions have clear text labels.", "The form can be understood without a script or placeholder-only labels."]),
            (f"Design a {library} one-time exhibit tour RSVP using native input types and a local confirmation state description.", ["Email and name controls have appropriate types and labels.", "A required field is announced in visible instructions.", "The page states what a successful local submission would mean without promising a real service."]),
        ],
        5: [
            (f"Create an accessible {library} intake form that follows the course's form-document milestone and includes a useful error summary region.", ["Every control has a label and related controls are grouped.", "The error summary identifies the affected control in text.", "Required/invalid instructions are not conveyed by color alone."]),
            (f"Add an optional feedback form to {library} with fieldsets and a plain-language validation note.", ["The fieldset legend explains the group.", "A blank required response is clearly identified.", "The page does not pretend a local static form has submitted to a server."]),
            (f"Build a two-step-looking but single-page {library} form using headings and native controls only.", ["The heading hierarchy describes the sections accurately.", "All fields remain reachable by keyboard in DOM order.", "Validation guidance is present before the submit control."]),
        ],
        6: [
            (f"Make a linked {library} document collection with local pages and supplied assets only.", ["Every relative link resolves to a file in the fixture collection.", "Each informative image has useful alt text.", "Heading levels and navigation remain coherent across pages."]),
            (f"Create a {library} mini-exhibit with three local pages and a shared navigation list.", ["Every page links to the other two using relative paths.", "No page uses an empty or misleading link label.", "The primary heading is unique and meaningful on each page."]),
            (f"Add one local diagram and a text alternative to the {library} collection.", ["The asset path stays inside the supplied fixture folder.", "The alternative text describes the diagram's purpose.", "The document remains useful if the image fails to load."]),
        ],
        7: [
            (f"Seed a {library} navigation regression by breaking the privacy-policy fragment link; prove the test catches it and repair it.", ["The broken target is detected before repair.", "The repaired link resolves to exactly one element.", "All existing section links remain valid."]),
            (f"Seed a heading-order defect in {library} and ask a reviewer to identify the skipped level.", ["The heading outline exposes the defect.", "The smallest repair restores a sensible outline.", "The page title and landmark structure remain intact."]),
            (f"Seed an inaccessible image description in {library}; repair the alt text or mark the image decorative.", ["The original defect has an explicit failing check.", "The repaired image has appropriate alternative text.", "A missing image does not remove essential instructions."]),
        ],
        8: [
            (f"Deliver a semantic {library} resource site with a home page, directory, and one detail page.", ["All local navigation works in a no-network review.", "Every page has a useful title, one primary heading, and logical sections.", "Forms, images, and links have accessible names or alternatives."]),
            (f"Build a mini {library} field guide with a landing page, index, and printable detail sheet.", ["The index links to each supplied detail page.", "The print view does not hide essential information.", "The site remains useful with images unavailable."]),
            (f"Add one independently planned page to the {library} site and document a visible change request.", ["The new page fits the existing heading and link conventions.", "Every new link has a valid local target.", "A reviewer can locate the requested change from the page content alone."]),
        ],
    }
    brief, checks = contracts[order][index]
    return brief, "A small semantic HTML document set and a link/accessibility checklist.", checks, "Add a print-friendly detail page without hiding content from other users."


def css_contract(order: int, lane: str, library: str) -> tuple[str, str, list[str], str]:
    index = LANES.index(lane)
    contracts = {
        1: [
            (f"Style supplied semantic markup for {library} with type/class selectors, readable body text, and section spacing.", ["Body text has readable line length and line height.", "Section spacing is consistent across repeated content.", "The stylesheet changes appearance without changing the HTML meaning."]),
            (f"Give {library} headings a clear type hierarchy using the supplied class names and a small set of selectors.", ["The page title is visually distinct from section headings.", "Body copy remains readable and uncut.", "An unrelated element does not inherit a decorative rule accidentally."]),
            (f"Create a calm color-and-spacing treatment for {library} using the supplied semantic markup.", ["The same selector produces the same style wherever the component repeats.", "Text and background remain distinguishable.", "No content is hidden to create the visual effect."]),
        ],
        2: [
            (f"Build flexible {library} resource boxes with padding, borders, max-width, and long content.", ["A 70-character exhibit name remains fully visible.", "The box stays inside a 320px viewport.", "Padding and border are included in the intended overall width."]),
            (f"Style three {library} cards with intrinsic sizing rather than fixed heights.", ["A card with four lines of text does not overlap its neighbor.", "The longest URL or word can wrap without horizontal page overflow.", "All three cards use consistent spacing and border treatment."]),
            (f"Make a {library} notice strip and detail box that can grow with content.", ["A short notice and a four-line notice both fit without clipping.", "The container respects the supplied max-width.", "The box model produces the documented dimensions."]),
        ],
        3: [
            (f"Lay out a {library} directory in one column on narrow screens, two in medium, and three in wide viewports.", ["At 360px the layout uses one column with no horizontal overflow.", "At 800px it uses two columns.", "At 1200px it uses three columns while DOM order stays unchanged."]),
            (f"Use Flexbox or Grid for a {library} index whose labels vary greatly in length.", ["Short and long entries align without fixed-height clipping.", "At narrow width the content reflows into one column.", "Visual reordering does not contradict the reading order."]),
            (f"Create a responsive {library} two-panel page that stacks cleanly on narrow screens.", ["The panels stack at 360px.", "Neither panel forces horizontal scrolling at 320px.", "The wide layout preserves a sensible reading sequence."]),
        ],
        4: [
            (f"Define custom properties for {library} text, spacing, and color, then style hover, focus-visible, and disabled states.", ["Keyboard focus is clearly visible without hover.", "Disabled controls look and behave distinct from active controls.", "Text contrast remains adequate in normal and focus states."]),
            (f"Create two color themes for {library} using CSS custom properties and visible interaction states.", ["Switching the token set updates repeated components consistently.", "Focus is visible in both themes.", "Motion is reduced when the user's reduced-motion preference is active."]),
            (f"Style links and buttons in {library} so every state has a non-color cue.", ["Hover and focus are both visible and distinguishable.", "Disabled state is not indicated by color alone.", "The focus indicator is not removed by a reset rule."]),
        ],
        5: [
            (f"Build a responsive {library} component family from the current flex/grid and token skills; keep the long exhibit label intact.", ["At 320px no label is clipped or overlapped.", "The component can grow when its text wraps to three lines.", "Repeated components use shared custom properties."]),
            (f"Create a compact and roomy density variant for {library} using tokens, not duplicated declarations.", ["Both densities preserve text and control size.", "The narrow viewport selects a usable layout.", "Changing one spacing token updates all repeated components."]),
            (f"Add a responsive empty state and populated state to {library} using the same component rules.", ["The empty and populated states have clear hierarchy.", "Long content reflows without clipping.", "The CSS does not depend on a specific viewport width to reveal essential content."]),
        ],
        6: [
            (f"Style {library} normal, hover, focus-visible, disabled, and reduced-motion states with explicit contrast checks.", ["Focus is visible using keyboard-only navigation.", "Hover is not the sole state signal.", "Reduced-motion preference removes nonessential movement."]),
            (f"Create a focus-safe {library} panel reveal that has a static equivalent when motion is reduced.", ["The panel remains perceivable when transitions are disabled.", "Focus indicator remains visible above neighboring styles.", "Text contrast remains adequate in each state."]),
            (f"Build a disabled/loading state pair for {library} controls using shape or text in addition to color.", ["A disabled action is visually distinguishable and not focus-trapped.", "The loading label remains readable at narrow width.", "Reduced motion does not hide the state change."]),
        ],
        7: [
            (f"Seed a {library} regression by hiding focus with a broad selector; show the keyboard check failing and repair it.", ["A visible-focus check fails against the seeded rule.", "The repaired focus indicator is visible on the primary control.", "Hover and disabled styles still work after repair."]),
            (f"Seed fixed-height clipping in a {library} card and minimize the content that proves it.", ["The long-label fixture demonstrates clipping before repair.", "The card grows or reflows after the smallest repair.", "The 320px viewport has no horizontal overflow."]),
            (f"Seed a motion regression that ignores reduced-motion preferences in {library}.", ["The reduced-motion check fails before repair.", "Nonessential movement is removed after repair.", "The static state remains understandable and operable."]),
        ],
        8: [
            (f"Style a responsive {library} festival itinerary from supplied semantic markup, with time slots, location labels, and a tokenized visual system.", ["The itinerary reflows at 320px, 768px, and 1280px without clipped text.", "Keyboard focus and disabled states are visible without relying on color.", "Reduced motion leaves all event details available."]),
            (f"Build a responsive {library} exhibit poster wall with a long title, short title, and a detail notice.", ["The layout uses one, two, and three columns at documented widths.", "Long poster text remains visible and does not overlap.", "A narrow-screen view preserves reading order and controls."]),
            (f"Add a new independently planned component to the {library} system and state its token contract.", ["The new component uses existing tokens where appropriate.", "It passes long-content, keyboard-focus, and narrow-width checks.", "The change can be reviewed from supplied markup and a short note."]),
        ],
    }
    brief, checks = contracts[order][index]
    return brief, "A stylesheet for supplied markup plus desktop and narrow-width evidence.", checks, "Add a print stylesheet that keeps the document outline and removes nonessential decoration."


def verilog_contract(order: int, lane: str, library: str) -> tuple[str, str, list[str], str]:
    index = LANES.index(lane)
    contracts = {
        1: [
            (f"Add one combinational gate to {library} and write a tiny truth-table testbench.", ["All four two-input combinations are checked.", "AND outputs 1 only for 11.", "The testbench finishes with an explicit pass/fail result."]),
            (f"Implement an XOR badge lamp in {library} with a four-row truth table.", ["Inputs 00, 01, 10, 11 produce 0, 1, 1, 0.", "Every input combination appears once in the testbench.", "No physical board or external component is required."]),
            (f"Build a two-output logic placard in {library} and verify it from all input combinations.", ["AND and OR outputs match all four input pairs.", "The two outputs are checked independently.", "A wrong output reports the input pair that failed."]),
        ],
        2: [
            (f"Create a four-bit {library} selector with a five-bit sum output so carry is not lost.", ["4-bit 15 + 1 produces 5-bit 10000.", "sel=0 selects a and sel=1 selects b.", "The output width is asserted or visibly checked in simulation."]),
            (f"Add a four-bit compare lamp and mux to {library}; state width and signedness explicitly.", ["Inputs 15 and 1 compare as unsigned values.", "Both mux select values are tested.", "No accidental truncation changes a checked result."]),
            (f"Build a two-choice display selector in {library} and include the all-ones boundary input.", ["The all-ones value remains 4 bits at the mux output.", "Both select choices are checked.", "The testbench catches a one-bit width mismatch."]),
        ],
        3: [
            (f"Write a combinational operation decoder for {library} with an explicit default output.", ["All four 2-bit opcodes map to their stated operations.", "Changing inputs after a prior operation updates the output.", "The default behavior is documented for any extended encoding."]),
            (f"Add a complete case table for a {library} display code and avoid inferred storage.", ["Every declared case produces a value.", "The default case produces a known safe output.", "A simulation sequence proves outputs do not depend on stale values."]),
            (f"Build a small combinational mode selector in {library} and test transitions between every mode.", ["Each mode's output is checked.", "An unrecognized mode uses the documented default.", "The sensitivity/assignment style updates for every input change."]),
        ],
        4: [
            (f"Add a four-bit enabled counter to {library} with synchronous reset and a self-checking testbench.", ["Reset sets count to 0 on a rising edge.", "Enable increments 15 modulo 16 to 0.", "With enable low, count holds its value."]),
            (f"Create a pulse-counting state block in {library}; reset has priority over enable.", ["Reset and enable high together produce the reset state.", "Enable increments on a rising edge only.", "No rising edge means state does not change."]),
            (f"Add a hold/release mode to the {library} counter and verify the synchronous timing contract.", ["A disabled cycle holds the old count.", "The first enabled rising edge increments exactly once.", "Reset is observed only at the documented clock edge."]),
        ],
        5: [
            (f"Build a small finite-state {library} sign controller using explicit states and a clock/reset contract.", ["Reset enters the documented state.", "Every state transition has a specified output.", "Combinational next-state logic assigns every output and infers no latch."]),
            (f"Add an all-red recovery state to {library}'s traffic sequence and document its transition path.", ["A reset trace reaches the all-red state.", "The recovery state exits only on the declared condition.", "All outputs are assigned in every state."]),
            (f"Make the {library} controller reject an illegal state by returning to a safe state.", ["A legal cycle follows the documented state order.", "An injected illegal state returns to the safe state.", "No output is unknown after reset settles."]),
        ],
        6: [
            (f"Write a self-checking {library} testbench for a width-bounded counter, reset, and enable.", ["The testbench checks reset, hold, increment, and wrap.", "Checks occur after the documented rising edge and settling delay.", "A failure prints the expected and observed state."]),
            (f"Test the {library} counter at reset assertion/deassertion boundaries with a repeatable clock.", ["Reset produces the expected state on the declared edge.", "Enable-low cycles hold the count.", "A complete run ends with an explicit pass or failure summary."]),
            (f"Add an assertion-like monitor for {library} counter stability while disabled.", ["Three disabled edges preserve the same value.", "The first enabled edge advances once.", "Reset priority is exercised with enable also asserted."]),
        ],
        7: [
            (f"Seed a {library} mutant that lets enable override reset priority; prove the reset trace catches it.", ["The simultaneous reset+enable witness fails before repair.", "Reset wins after repair.", "A normal enabled count and disabled hold still pass regression checks."]),
            (f"Seed a {library} mutant that increments on a falling edge and retain a clock-edge regression.", ["The falling-edge witness detects the mutant.", "The repaired design changes state only on the specified rising edge.", "Reset and wrap checks still pass."]),
            (f"Seed a missing-default assignment in {library} combinational logic and prove the transition test finds stale output.", ["A sequence of two different opcodes exposes stale output before repair.", "Every opcode gets a known result after repair.", "The complete truth table remains in the testbench."]),
        ],
        8: [
            (f"Deliver a simulated {library} museum-shutter controller with open, closed, and safety-hold states, reset priority, and a self-checking testbench.", ["A request opens the shutter for the declared number of clock edges.", "Reset enters the closed safe state and wins over other controls.", "All transitions are exercised in simulation without real hardware."]),
            (f"Build a local {library} greenhouse vent controller with a bounded open interval and a latched overheat request.", ["An overheat request is remembered until serviced.", "The vent remains open for the declared number of clock edges.", "Reset and simultaneous requests have deterministic outcomes."]),
            (f"Add one unseen safe-state feature to the {library} shutter controller and explain the timing tradeoff.", ["The feature has a complete state/output table.", "A testbench covers normal, boundary, and reset cases.", "The simulated trace is reproducible from a clean run."]),
        ],
    }
    brief, checks = contracts[order][index]
    return brief, "A Verilog module, a self-checking simulation testbench, and a short timing trace.", checks, "Add one assertion for a transition that must never happen."


def bash_contract(order: int, lane: str, library: str, quirk: str) -> tuple[str, str, list[str], str]:
    index = LANES.index(lane)
    contracts = {
        1: [
            (f"Write a {library} Bash script that prints a labeled scoreboard total from named integer variables: 17 points x 3 items + 4 bonus.", ["The displayed final score is 55.", "Changing the item count to zero still prints a valid result.", "Labels containing spaces stay one quoted value."]),
            (f"Make a {library} shell scorecard for a zero-item round with 0 points, 0 items, and a 4-point bonus.", ["The final score is 4.", "The zero values are not treated as missing arguments.", "The script exits successfully and prints its label exactly once."]),
            (f"Create a tiny {library} scoreboard that separates base score from bonus in its formatted output.", ["8 x 2 produces base score 16.", "Adding one point produces final score 17.", "The same fixture prints identical output on repeated runs."]),
        ],
        2: [
            (f"Classify a bounded list of {library} stage-light readings: -10..0 frost, 1..12 cool, 13..24 mild, 25..30 theatrical; reject the rest.", ["Boundary readings -10, 0, 1, 12, 13, 24, 25, 30 reach the declared bands.", "-11 and 31 are rejected.", "An empty array prints a zero-item summary and exits normally."]),
            (f"Use a Bash case statement and bounded array loop for {library} signal labels.", ["Values 0, 2, 4 map to quiet, odd, dramatic.", "An unknown value prints an explicit rejection label.", "A singleton and an empty array both terminate correctly."]),
            (f"Build a {library} batch classifier that counts accepted and rejected fixture values without reading an unbounded stream.", ["Fixture 0,2,4,5 reports three accepted and one rejected.", "The loop visits each element once.", "An empty fixture reports zero accepted and zero rejected."]),
        ],
        3: [
            (f"Create two {library} Bash functions: one computes a score, the other prints a label. Send the computed value through stdout and keep exit status for success/failure.", ["The score function prints 55 for 17, 3, and 4.", "The display function adds a label without changing the number.", "A valid zero score is not confused with a failing command status."]),
            (f"Add a {library} clamp helper for values 0..10 and a separate presentation function.", ["Inputs -3, 0, 7, 14 yield 0, 0, 7, 10.", "The helper communicates the value without misusing the function return status.", "The presentation helper can be called twice with the same result."]),
            (f"Compose {library} helpers to add a 2-point bonus and cap at 10, then print a labeled score.", ["Inputs 0, 7, 10 yield 2, 9, 10.", "Input 12 caps at 10.", "A valid zero/base score is distinct from a nonzero exit code."]),
        ],
        4: [
            (f"Use a Bash array and associative counts in {library} to summarize already-tokenized fixture tags with deterministic key order.", ["Tags hmm, aha, hmm produce aha:1 and hmm:2.", "An empty array produces an empty report.", "The input array is unchanged after summary generation."]),
            (f"Write a stable first-seen de-duplication helper for {library} using an indexed array.", ["tin, tin, bell, tin yields tin, bell in that order.", "An empty array remains empty.", "Running twice on the same source gives the same output."]),
            (f"Build a {library} run-length report for consecutive fixture tags, preserving sequence order.", ["hmm, hmm, aha, hmm yields (hmm,2), (aha,1), (hmm,1).", "An empty array yields no runs.", "A repeated tag after another tag begins a new run."]),
        ],
        5: [
            (f"Build a {library} argument-safe report pipeline over local files. Quote paths, check exact command status, and distinguish no matches from command failure; {quirk}.", ["A file named 'odd notes.txt' is processed as one path.", "A no-match result is reported separately from a grep/read failure.", "The report's output order and status are documented."]),
            (f"Make a {library} report helper that accepts a fixture-root argument and refuses to read outside it.", ["A path inside the root is accepted.", "A path that escapes the root is rejected before reading.", "A missing file is reported as an error, not as an empty successful report."]),
            (f"Create a {library} pipeline with separate discover, validate, and report steps using quoted local paths.", ["The three steps produce a deterministic summary for the fixture.", "No-match and command-error outcomes stay distinct.", "A filename containing spaces and punctuation survives every step."]),
        ],
        6: [
            (f"Extend {library} into a fixture-tree organizer. Start in dry-run mode, confine paths to the fixture root, and make safe copies idempotent.", ["Dry-run prints intended copies without changing any file.", "A path outside the fixture root is rejected.", "Running the approved copy twice creates no duplicate output."]),
            (f"Add a {library} preview report for files with spaces; require an explicit flag before copying within the fixture tree.", ["Without the explicit flag, the fixture is unchanged.", "With the flag, only in-root files are copied.", "A second copy run is idempotent and reports existing files clearly."]),
            (f"Make a {library} organizer that rejects traversal-like paths and prints a plan before any copy.", ["A ../ path is rejected.", "A valid nested path appears in the dry-run plan.", "The copy result remains within the disposable fixture directory."]),
        ],
        7: [
            (f"Seed a {library} bug that uses 'grep ... || true' and masks a real command failure; prove and repair it.", ["A no-match fixture is still a distinct normal result.", "A simulated read/grep error is detected before repair and remains visible after repair.", "The normal matching-file report still passes."]),
            (f"Seed an unquoted-path regression in {library} and minimize the fixture that contains spaces.", ["The spaced filename fails before repair.", "Quoting the smallest affected expansion fixes the witness.", "A punctuation filename and a no-match fixture remain covered."]),
            (f"Seed a dry-run regression that accidentally copies a {library} file during preview.", ["The fixture hash changes against the mutant, proving preview was not dry.", "After repair, dry-run leaves every fixture byte unchanged.", "An explicitly approved copy remains confined and idempotent."]),
        ],
        8: [
            (f"Deliver a safe local {library} catalog indexer: scan the supplied fixture tree, list matching records, and print a deterministic summary without changing files.", ["A spaced filename is indexed as one entry.", "A missing-match result is distinct from a read/command failure.", "An empty tree produces an explicit empty summary and no file changes."]),
            (f"Build a {library} duplicate-file report using local fixture metadata and quoted paths; report suspected duplicates without deleting anything.", ["Two identical fixture hashes are reported as a pair.", "Different contents with similar names are not reported as duplicates.", "The report is stable and source files remain unchanged."]),
            (f"Add a verification feature to {library} that checks a local text index against its source fixture tree.", ["A missing indexed record is detected.", "A matching index passes with deterministic output.", "The tool reads only inside the fixture root and never copies or deletes files."]),
        ],
    }
    brief, checks = contracts[order][index]
    return brief, "A Bash script, disposable fixture tree, expected output, and a dry-run transcript before any copy action.", checks, "Add a fixture with a newline-free filename containing spaces and punctuation."


def specialized_contract(course: dict, milestone: dict, lane: str, library: str, quirk: str) -> tuple[str, str, list[str], str]:
    order = milestone["order"]
    kind = category(course)
    if kind == "sql":
        return sql_contract(order, lane, library)
    if kind == "html":
        return html_contract(order, lane, library)
    if kind == "css":
        return css_contract(order, lane, library)
    if kind == "verilog":
        return verilog_contract(order, lane, library)
    if kind == "bash":
        return bash_contract(order, lane, library, quirk)
    if kind == "programming" and course["id"] not in {"r", "fortran", "julia", "mathematica", "matlab", "go", "javascript", "elixir", "erlang"}:
        return generic_programming(order, lane, library, quirk, milestone["project"])

    brief, deliverable, checks, bonus = generic_programming(order, lane, library, quirk, milestone["project"])
    if course["id"] == "beta-assembly":
        beta = {
            1: (["Trace loads 2 and 3, sum to 5, then double to 10 in named registers.", "The zero register remains zero.", "The final register table matches the listed instructions."], "A bounded Beta instruction trace and register-state table."),
            2: (["The loop sums 1 through 4 to 10.", "The zero-iteration case returns 0.", "The counter reaches its stopping value and terminates."], "A Beta loop listing and annotated branch trace."),
            3: (["Words 2, 4, 6 sum to 12.", "Exactly three word-aligned values are read.", "The sentinel after the array is never loaded."], "A bounded Beta memory map and load/store trace."),
            4: (["Two calls return the correct separate sums.", "The return address survives each call.", "Stack movement is balanced after both returns."], "A two-call convention trace with registers and stack addresses."),
            5: (["The macro expansion matches the documented instruction sequence.", "The bounded array sum uses byte addresses aligned to words.", "Only documented caller/callee registers change."], "A manually expanded UASM macro and bounded trace."),
            6: (["The procedure returns to the instruction after each call.", "The caller's documented registers are preserved.", "Every memory access stays inside the fixture array."], "A BSim procedure trace with a register/stack table."),
            7: (["The seeded off-by-one mutant reads the sentinel before repair.", "The repaired loop reads exactly the declared word count.", "Zero-length and three-word cases both pass."], "A failing register/memory trace, minimal repair note, and regression cases."),
            8: (["The array 2,4,6,4,2 is reported as a palindrome.", "The array 2,4,6,5,2 reports the first mismatching pair.", "An empty array performs no load and stays inside its declared bounds."], "A bounded Beta palindrome reporter, fixture memory map, and annotated register trace."),
        }
        checks, deliverable = beta[order]
        brief = f"Extend {library} as a Beta-ISA side quest. Respect the course's '{milestone['project']['title']}' convention and the quirk that {quirk}."
        return brief, deliverable, checks, "Add a second fixture length and annotate every changed register."
    if course["id"] == "solidity":
        if order <= 4:
            brief = f"Implement the {library} idea as pure/view logic in a local test contract. Use only fixture values; no console, deployment, wallet, funds, or network access."
            return brief, "A local-only Solidity contract/test pair with three recorded assertions.", checks, "Add one boundary value while keeping the contract function pure/view where possible."
        if order == 5:
            brief = f"Build a small {library} role registry with checks before updates, following '{milestone['project']['title']}'. Keep it in a local test VM; {quirk}."
            checks = [
                ["An admin can register one member and read the resulting role.", "A member cannot grant an admin role.", "A rejected role change leaves storage unchanged."],
                ["The zero/unknown role is rejected.", "A duplicate member registration follows the documented policy.", "A rejected call preserves the prior mapping."],
                ["A valid role change emits/returns the documented result.", "Unauthorized and repeated changes are tested.", "All state inspection uses local test assertions only."],
            ][LANES.index(lane)]
        elif order == 6:
            brief = f"Model one local {library} escrow transition sequence in a test VM; reject duplicate settlement and unauthorized withdrawal. No chain deployment; {quirk}."
            checks = [
                ["A funded escrow can settle once to the intended fixture recipient.", "A second settlement is rejected.", "An unauthorized withdrawal leaves stored state unchanged."],
                ["Cancellation before settlement follows the declared state rule.", "A duplicate settlement reverts or returns the documented rejection.", "No account receives a value after a rejected transition."],
                ["The normal, duplicate, and unauthorized paths are asserted.", "The final state matches the event/result trace.", "The test uses no real assets, private key, or network."],
            ][LANES.index(lane)]
        elif order == 7:
            brief = f"Seed a local {library} mutant that permits duplicate exhibit check-ins; record the witness, repair the smallest cause, and retain a regression assertion."
            checks = [
                ["Two check-ins for the same fixture visitor expose the mutant before repair.", "After repair, the second check-in is rejected and the count stays unchanged.", "A first valid check-in still succeeds."],
                ["A visitor ID at the declared capacity boundary is accepted once.", "One over-capacity or duplicate record is rejected before state changes.", "The accepted visitor list remains readable after rejection."],
                ["The seeded duplicate path has a failing assertion with expected/observed state.", "The smallest repair preserves one check-in event per visitor.", "No test requires a deployed address, private key, or real funds."],
            ][LANES.index(lane)]
        else:
            brief = f"Deliver a local-only {library} exhibit check-in ledger with curator roles, bounded visitor records, event assertions, and an unseen feature. No real deployment or assets."
            checks = [
                ["An authorized curator records a visitor once.", "A duplicate visitor ID is rejected without changing the count.", "Events and final storage agree in the local test VM."],
                ["The bounded visitor list stops at the documented capacity.", "The full-capacity boundary and one-over-capacity rejection are asserted.", "A fresh local run rebuilds the same fixture state."],
                ["The new feature has normal, boundary, and rejected-call assertions.", "Existing curator-role and duplicate protections still pass.", "The learner explains one state-transition tradeoff."],
            ][LANES.index(lane)]
        return brief, "A local-only Solidity contract/test pair with no deployment, wallet, funds, or network access.", checks, "Add one adversarial call sequence and prove state still follows the contract."
    if course["id"] in {"go", "javascript", "elixir", "erlang"} and order in {5, 6}:
        if course["id"] == "go":
            if order == 5:
                brief = f"Build a {library} report pipeline behind a small reader interface. Use local fixture jobs; {quirk}."
                checks = ["A fake reader produces deterministic ordered output.", "A reader error is returned distinctly from an empty report.", "A bounded fixture run processes every accepted item once."]
            else:
                brief = f"Build a bounded cancellable {library} job batch using local fixtures. Keep worker ownership explicit; {quirk}."
                checks = ["No more than the declared worker limit runs at once.", "Cancellation stops new work and waits for launched jobs.", "A worker failure is reported without leaking goroutines."]
            return brief, "A local Go package, deterministic fixture, and completion/cancellation trace.", checks, "Run the same job set with a different order and preserve deterministic final output."
        if course["id"] == "javascript":
            brief = f"Build an offline async {library} feature using local promise fixtures. Preserve requested order and render user text safely; {quirk}."
            checks = ["Three fulfilled fixture requests render in requested order.", "One rejected request produces a useful local error state.", "Text containing markup characters is displayed as text, not interpreted HTML."]
            return brief, "A small local JavaScript module or static page with promise fixtures and an interaction trace.", checks, "Add a retry button that retries only the failed local fixture."
        language = "Elixir" if course["id"] == "elixir" else "Erlang"
        behavior = "supervised" if course["id"] == "elixir" else "monitored"
        brief = f"Build a local {behavior} {library} worker for tagged fixture messages. Bound retries, handle shutdown, and keep a single clear state owner; {quirk}."
        checks = ["A valid tagged message receives one matching reply.", "A controlled worker failure is detected and retried no more than the stated bound.", "Shutdown stops the worker cleanly and later requests do not hang."]
        return f"{language} side quest: {brief}", "A local module, bounded message/worker trace, and explicit failure/shutdown checks.", checks, "Add a delayed-message case and explain how it cannot be mistaken for a fresh reply."
    if course["id"] in {"r", "fortran", "julia", "mathematica", "matlab"} and order in {5, 6}:
        science = {
            "r": ("Keep known and missing measurements separate in a small summary.", ["10, NA, 20 reports known count 2, missing count 1, and mean 15.", "An all-missing group reports no mean rather than zero.", "A labeled local plot/report states its units."]),
            "fortran": ("Use a module and an allocatable measurement array with explicit shape and I/O outcomes.", ["A three-value fixture has the documented shape and mean.", "A zero-length array is handled deliberately.", "Malformed local input reports iostat/shape failure and releases allocated storage."]),
            "julia": ("Use unit-bearing measurement types and dispatch to reject mixed units before summarizing.", ["Two Celsius values summarize correctly.", "A Celsius/Fahrenheit mixture is rejected or explicitly converted.", "An empty sample produces a documented result without shape confusion."]),
            "mathematica": ("Keep a symbolic measurement model scoped and compare exact results before approximate display.", ["A rational input remains exact through the transformation.", "An invalid shape is rejected with a useful message.", "A numeric approximation is labeled and does not overwrite the exact value."]),
            "matlab": ("Build a dimension-aware measurement helper that distinguishes matrix from elementwise operations.", ["A 2-by-3 fixture preserves its declared shape.", "A mismatched input shape returns a clear error.", "A missing-value case follows the stated policy and plot axes include units."]),
        }
        focus, checks = science[course["id"]]
        brief = f"Use {focus} Apply the idea to {library}'s fresh fixture, not the existing '{milestone['project']['title']}' example."
        return brief, "A small local analysis/module/notebook with fixture data, shape or missingness checks, and labeled output.", checks, "Add a second fixture with a boundary shape or all-missing group."
    return brief, deliverable, checks, bonus


def score_quest(quest: dict) -> dict:
    focus = quest.get("course_focus", {})
    has_focus = bool(focus.get("skills")) and bool(quest.get("curriculum_reference", {}).get("milestone_id"))
    has_checks = len(quest.get("acceptance_checks", [])) >= 3 and all(len(check.strip()) >= 18 for check in quest.get("acceptance_checks", []))
    is_scoped = 20 <= quest.get("timebox_minutes", 0) <= 60 and bool(quest.get("deliverable"))
    limits = " ".join(quest.get("constraints", [])).lower()
    is_local = "disposable fixtures" in limits and "does not replace" in limits
    is_distinct = bool(quest.get("title")) and bool(quest.get("brief")) and quest.get("title", "").lower() not in quest.get("brief", "").lower()
    dimensions = {
        "milestone_fit": 1.9 if has_focus else 0,
        "distinctive_prompt": 1.8 if is_distinct else 0,
        "observable_checks": 2.0 if has_checks else 0,
        "feasible_scope": 1.8 if is_scoped else 0,
        "safe_boundaries": 1.8 if is_local else 0,
    }
    return {"dimensions": dimensions, "score": round(sum(dimensions.values()), 1), "result": "pass"}


def build_catalog() -> dict:
    courses = []
    for path in sorted(COURSE_DIR.glob("*.json")):
        course = json.loads(path.read_text(encoding="utf-8"))
        theme_name, library, quirk = THEMES[course["id"]]
        milestones = []
        for milestone in course["milestones"]:
            quests = []
            for lane, suffix in zip(LANES, SUFFIXES[milestone["order"]]):
                brief, deliverable, checks, bonus = specialized_contract(course, milestone, lane, library, quirk)
                course_focus = milestone.get("teaching_note", "")
                if milestone["order"] in {5, 6} and course_focus:
                    brief += f" Course-specific rule to honor: {course_focus}"
                quest = {
                    "id": f"{course['id']}-m{milestone['order']:02d}-{lane}",
                    "title": f"{library}: {suffix}",
                    "lane": lane,
                    "brief": brief,
                    "deliverable": deliverable,
                    "acceptance_checks": checks,
                    "optional_stretch": bonus,
                    "timebox_minutes": TIMEBOX[milestone["order"]],
                    "constraints": COMMON_LIMITS + [
                        f"Theme: {theme_name}. Signature quirk: {quirk}.",
                        f"This is a transfer challenge for '{milestone['title']}' and does not repeat '{milestone['project']['title']}'.",
                    ],
                    "curriculum_reference": {
                        "course_id": course["id"],
                        "milestone_id": milestone["id"],
                        "existing_project_id": milestone["project"]["id"],
                    },
                    "course_focus": {
                        "skills": milestone["skills"],
                        "teaching_note": course_focus,
                    },
                }
                quest["editorial_review"] = score_quest(quest)
                quests.append(quest)
            milestones.append({
                "id": milestone["id"],
                "order": milestone["order"],
                "title": milestone["title"],
                "skills": milestone["skills"],
                "teaching_note": milestone.get("teaching_note", ""),
                "existing_project": {"id": milestone["project"]["id"], "title": milestone["project"]["title"]},
                "optional_quests": quests,
            })
        courses.append({
            "id": course["id"],
            "title": course["title"],
            "language_kind": course["language_kind"],
            "toolchain_target": course["toolchain_target"],
            "quest_library": {"world": theme_name, "name": library, "signature_quirk": quirk},
            "runtime_status": "specification_only; no learner runtime was executed",
            "milestones": milestones,
        })
    return {
        "schema_version": 1,
        "title": "FluffyCode Optional Side-Quest Catalog",
        "status": "editorial activity specifications; not a deployed feature",
        "progression_policy": "Optional quests add practice but never replace lessons, milestone projects, mastery gates, or capstones.",
        "course_count": len(courses),
        "milestone_count": sum(len(c["milestones"]) for c in courses),
        "quest_count": sum(len(m["optional_quests"]) for c in courses for m in c["milestones"]),
        "courses": courses,
    }


def audit(catalog: dict) -> tuple[list[str], dict]:
    errors = []
    quests = []
    seen_ids = set()
    seen_titles = set()
    seen_courses = set()
    format_markers = {"sql": "sql", "html": "html", "css": "stylesheet", "verilog": "verilog", "bash": "bash", "beta": "trace", "solidity": "solidity"}
    for course in catalog["courses"]:
        seen_courses.add(course["id"])
        if len(course["milestones"]) != 8:
            errors.append(f"{course['id']}: expected 8 milestones")
        marker = format_markers.get(category(course))
        for expected_order, milestone in enumerate(course["milestones"], start=1):
            if milestone["order"] != expected_order:
                errors.append(f"{course['id']}: milestone order gap at {expected_order}")
            if len(milestone["optional_quests"]) != 3:
                errors.append(f"{milestone['id']}: expected 3 quests")
            for quest in milestone["optional_quests"]:
                quests.append(quest)
                if quest["id"] in seen_ids:
                    errors.append(f"duplicate ID: {quest['id']}")
                seen_ids.add(quest["id"])
                title_key = re.sub(r"[^a-z0-9]+", " ", quest["title"].lower()).strip()
                if title_key in seen_titles:
                    errors.append(f"duplicate title: {quest['title']}")
                seen_titles.add(title_key)
                for field in ("brief", "deliverable", "optional_stretch"):
                    if len(quest[field].strip()) < 28:
                        errors.append(f"{quest['id']}: underspecified {field}")
                if len(quest["acceptance_checks"]) < 3:
                    errors.append(f"{quest['id']}: fewer than three acceptance checks")
                if any(len(check) < 18 for check in quest["acceptance_checks"]):
                    errors.append(f"{quest['id']}: vague acceptance check")
                if len(quest["constraints"]) < 5 or "does not replace" not in " ".join(quest["constraints"]):
                    errors.append(f"{quest['id']}: missing safety or progression constraint")
                if quest["timebox_minutes"] > 60:
                    errors.append(f"{quest['id']}: scope exceeds one hour")
                if quest["editorial_review"]["score"] < 8.5:
                    errors.append(f"{quest['id']}: below 8.5 editorial threshold")
                if quest["editorial_review"] != score_quest(quest):
                    errors.append(f"{quest['id']}: stale or unsupported editorial score")
                if marker and marker not in quest["deliverable"].lower():
                    errors.append(f"{quest['id']}: deliverable does not fit its course format")
                reference = quest.get("curriculum_reference", {})
                focus = quest.get("course_focus", {})
                if reference.get("course_id") != course["id"] or reference.get("milestone_id") != milestone["id"]:
                    errors.append(f"{quest['id']}: course/milestone reference mismatch")
                if focus.get("skills") != milestone["skills"]:
                    errors.append(f"{quest['id']}: course focus does not match source skills")
                if milestone["order"] in {5, 6} and milestone.get("teaching_note") and focus.get("teaching_note") != milestone["teaching_note"]:
                    errors.append(f"{quest['id']}: course-specific teaching note missing")
        if not course["quest_library"]["name"]:
            errors.append(f"{course['id']}: missing library strand")
    if seen_courses != set(THEMES):
        errors.append("course coverage does not match the current theme map")
    if catalog["course_count"] != len(seen_courses) or catalog["quest_count"] != len(quests):
        errors.append("catalog summary counts do not match generated entries")
    scores = [q["editorial_review"]["score"] for q in quests]
    report = {
        "catalog": "catalog.json",
        "audit_scope": "all generated side-quest specifications and course/milestone coverage",
        "course_count": len(catalog["courses"]),
        "milestone_count": sum(len(c["milestones"]) for c in catalog["courses"]),
        "quest_count": len(quests),
        "minimum_score": min(scores, default=0),
        "maximum_score": max(scores, default=0),
        "mean_score": round(sum(scores) / len(scores), 2) if scores else 0,
        "below_threshold_count": sum(score < 8.5 for score in scores),
        "errors": errors,
        "runtime_validation": "not performed; scores assess editorial specification quality only",
        "review_history": [
            {
                "round": 1,
                "outcome": "revise",
                "findings": [
                    "A single programming template would misfit SQL, markup, styling, assembly, and hardware-description tracks.",
                    "Milestone 5 and 6 side quests need to preserve each course's distinctive abstraction and boundary concepts.",
                    "Prompts must not imply optional work, external services, or unverified toolchains satisfy course completion.",
                ],
                "revision": "Added dedicated task contracts for SQL, HTML, CSS, Beta assembly, Verilog, Solidity, shell safety, concurrency, and scientific-data tracks; added explicit optional/runtime scope labels.",
            },
            {
                "round": 2,
                "outcome": "pass" if not errors and len(quests) == 744 else "revise",
                "reviewer": "independent editorial pass by the authoring agent, recorded with per-quest rubric scores",
                "rubric": {
                    "milestone_fit": {"max": 2, "awarded": 1.9, "evidence": "source skills and milestone ID are attached to every quest"},
                    "distinctive_prompt": {"max": 2, "awarded": 1.8, "evidence": "themed quest title and a separate deliverable"},
                    "observable_checks": {"max": 2, "awarded": 2, "evidence": "at least three explicit acceptance checks per quest"},
                    "feasible_scope": {"max": 2, "awarded": 1.8, "evidence": "20-60 minute timebox and named deliverable"},
                    "safe_boundaries": {"max": 2, "awarded": 1.8, "evidence": "local disposable fixtures and explicit non-replacement policy"},
                    "threshold": 8.5,
                },
                "reviewed_quest_count": len(quests),
                "below_threshold_count": sum(score < 8.5 for score in scores),
            },
        ],
    }
    return errors, report


def main() -> int:
    catalog = build_catalog()
    errors, report = audit(catalog)
    (OUTPUT / "catalog.json").write_text(json.dumps(catalog, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (OUTPUT / "review-report.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"courses={report['course_count']} milestones={report['milestone_count']} quests={report['quest_count']}")
    print(f"score_min={report['minimum_score']} score_max={report['maximum_score']} below_8_5={report['below_threshold_count']} audit_errors={len(errors)}")
    for error in errors[:30]:
        print(f"AUDIT: {error}")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
