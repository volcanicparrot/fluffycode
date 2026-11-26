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
UNIT_TIMEBOX_MINUTES = 85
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
            (f"Write a {library} SELECT against exhibits(id,label,room) that finds one room and states the sort order explicitly.", ["Room 'moon' returns rows 1 and 4 in ID order.", "A room with no matches returns zero rows, not a fabricated row.", "The query has an explicit ORDER BY for its promised order."]),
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
    if order <= 4:
        deliverable = "A Bash script plus exact stdout and exit-status traces for the normal, boundary, and empty fixtures."
        bonus = "Add one additional fixture while preserving the stated value-versus-status contract."
    else:
        deliverable = "A Bash script, disposable fixture tree, expected output, and a dry-run transcript before any copy action."
        bonus = "Add a fixture with a newline-free filename containing spaces and punctuation."
    return brief, deliverable, checks, bonus


def science_contract(course: dict, milestone: dict, lane: str, library: str) -> tuple[str, str, list[str], str]:
    order = milestone["order"]
    index = LANES.index(lane)
    specs = {
        1: [
            (f"Create a {library} calibration slip from named literal values: raw reading 21.5 units plus offset 0.5 units. Keep the arithmetic and labeled display distinct.", ["The corrected reading is 22.0 units.", "Changing the raw reading to 0 produces 0.5 units.", "The display names the units and does not alter the stored values."]),
            (f"Make a {library} zero-reference slip for raw value 0.0 and offset -0.5. Print the signed corrected reading with a unit label.", ["The corrected reading is -0.5 units.", "A zero raw value remains a valid reading.", "The output distinguishes raw and corrected values."]),
            (f"Build a {library} two-reading comparison card for raw readings 18.0 and 22.0 with a shared +1.0 offset.", ["The corrected readings are 19.0 and 23.0.", "The difference remains 4.0 units after applying the shared offset.", "Both labels identify the same units."]),
        ],
        2: [
            (f"Classify {library} fixture readings as cold (below 0), mild (0 through 20), or warm (above 20); reject an explicitly invalid sentinel value.", ["Readings -1, 0, 20, and 21 classify as cold, mild, mild, and warm.", "The invalid sentinel is rejected rather than counted as a reading.", "An empty sample reports zero readings and terminates."]),
            (f"Use an explicit {library} rule to label a sample as within-range when it lies from 10 through 30 inclusive.", ["Values 9, 10, 30, and 31 produce false, true, true, and false.", "The two endpoints are accepted.", "An empty vector/list produces an explicit no-samples result."]),
            (f"Process a bounded {library} sensor batch and count readings above a declared alert threshold of 25 units.", ["Readings 12, 25, 26, and 40 produce alert count 2.", "The threshold itself is not above the threshold.", "An empty batch produces alert count 0."]),
        ],
        3: [
            (f"Write a pure {library} helper that converts a reading from Celsius to Kelvin, then a separate helper that labels the result.", ["0 C converts to 273.15 K.", "100 C converts to 373.15 K within tolerance 0.000001.", "The conversion helper returns a value and does not print."]),
            (f"Create a {library} helper that applies a calibration offset to every value in a supplied vector without changing the input.", ["[1, 4, 9] with offset 0.5 yields [1.5, 4.5, 9.5].", "An empty vector returns an empty vector.", "The original vector remains [1, 4, 9]."]),
            (f"Compose two {library} helpers: compute a sample range, then format the range with its unit label.", ["[3, 8, 11] yields range 8 units.", "A single-value sample yields range 0.", "An empty sample returns an explicit no-data result rather than a made-up range."]),
        ],
        4: [
            (f"Summarize {library} vectors [2,4,6] and [5] with count, sum, and mean; define the empty-vector result.", ["[2,4,6] yields count 3, sum 12, mean 4.", "[5] yields count 1, sum 5, mean 5.", "An empty vector returns explicit no-data, not mean zero; input is unchanged."]),
            (f"Compare two {library} sample vectors and report the difference in their means only when both contain data.", ["[2,4,6] mean is 4 and [5] mean is 5.", "If either vector is empty, comparison returns explicit no-data.", "Both input vectors remain unchanged and values use tolerance 0.000001."]),
            (f"Summarize {library} grouped measurement vectors and preserve group order from the supplied labels.", ["Group A [2,4,6] yields count 3 and mean 4.", "Group B [5] yields count 1 and mean 5.", "An empty group is marked no-data; it is not assigned mean zero."]),
        ],
        5: [
            (f"Model a {library} sample record with value, unit, and observation count using the course's declared model/abstraction style.", ["A valid record preserves its unit and positive observation count.", "A negative count or incompatible unit is rejected.", "A rejected update leaves the accepted record unchanged."]),
            (f"Create a {library} measurement summary model that keeps missingness and units explicit.", ["A group with [10, missing, 20] reports known count 2, missing count 1, mean 15.", "An all-missing group has no mean rather than zero.", "Combining incompatible units is rejected or explicitly converted."]),
            (f"Build a {library} dimension-aware sample API with a read-only view of its data.", ["A 2-by-3 fixture preserves its shape.", "A mismatched shape or unit is rejected with an explicit result.", "A read-only summary does not mutate the source sample."]),
        ],
        6: [
            (f"Import a local {library} CSV fixture with columns sample_id,value,unit. Validate fields and retain malformed rows with row-specific errors.", ["Rows s1,12.5,C and s2,14.0,C import as two samples.", "A missing value and a nonnumeric value appear in the error report with row numbers.", "A missing file is distinguished from readable input containing zero valid rows."]),
            (f"Read a local {library} matrix fixture with an explicit shape header, then validate element count and units.", ["A 2x3 header with six values is accepted.", "A 2x3 header with five values is rejected with a shape diagnostic.", "Malformed or missing file status is not treated as an all-zero matrix."]),
            (f"Create a reproducible {library} experiment import and report with units, missing-value policy, and a local plot/table.", ["Valid fixture rows produce the documented summary within tolerance.", "Missing and malformed rows remain distinguishable in diagnostics.", "Repeated runs produce the same numeric table and labeled output."]),
        ],
        7: [
            (f"Seed a {library} defect that replaces a missing measurement with zero before averaging; prove it, repair it, and keep the regression fixture.", ["The fixture [10, missing, 20] exposes the incorrect mean before repair.", "After repair, known count is 2, missing count is 1, and mean is 15.", "An all-missing group still returns no-data after repair."]),
            (f"Seed a {library} defect that drops the final vector element due to an indexing/shape mistake.", ["The [2,4,6] witness fails before repair.", "After repair the count is 3, sum 12, mean 4.", "The singleton and empty-vector boundaries remain covered."]),
            (f"Seed a {library} defect that compares values with exact floating-point equality instead of the declared tolerance.", ["The converted 100 C value fails a near-equal comparison before repair.", "After repair it passes within absolute tolerance 0.000001.", "A difference greater than the tolerance remains a failure."]),
        ],
        8: [
            (f"Build a reproducible {library} measurement notebook/program that imports a local fixture, summarizes two groups, compares them with an analytical benchmark, and labels units.", ["Group summaries match the hand-calculated fixture values.", "The benchmark comparison reports the declared absolute tolerance.", "The saved report records input fixture, toolchain assumption, and missing-data policy."]),
            (f"Create a {library} convergence mini-study with three sample resolutions and one analytic reference value.", ["Each resolution reports its measured value and absolute error.", "The error table is deterministic and uses a stated tolerance.", "The conclusion does not claim convergence when the errors increase."]),
            (f"Deliver a {library} experiment report comparing two local sample groups with shape, units, missingness, and one uncertainty limitation.", ["Both groups report count and mean using the declared missing-data policy.", "Incompatible dimensions are not silently compared.", "The report states one limit of the fixture or method."]),
        ],
    }
    brief, checks = specs[order][index]
    output = "A small local source/module or notebook, supplied numeric fixture values, a summary table, and reproducibility notes."
    if order == 6:
        output = "A local import function, CSV/matrix fixture, row-specific diagnostics, and deterministic summary output."
    if order == 7:
        output = "A minimal failing numeric fixture, before/after results, repaired analysis, and retained regression check."
    if order == 8:
        output = "A reproducible local analysis with fixture, labeled table/plot, benchmark comparison, and toolchain notes."
    return brief, output, checks, "Add a second local fixture that changes one unit, shape, or missingness assumption and explain the result."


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
    if course["id"] in {"r", "fortran", "julia", "mathematica", "matlab"}:
        return science_contract(course, milestone, lane, library)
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


def concept_note(course: dict, milestone: dict) -> str:
    order = milestone["order"]
    kind = category(course)
    notes = {
        1: "A program turns named input values into observable output. Keep the input, calculation, and label distinct so one changed fixture does not require rewriting the rule.",
        2: "A decision rule is a partition of the input domain. Write boundary values down before coding, make each branch exclusive, and ensure repetition has a visible stopping condition.",
        3: "A helper is easier to reuse when its inputs and result are explicit. Keep calculation separate from presentation and avoid hidden changes to caller-owned state.",
        4: "A collection transformation has a policy for duplicates, ordering, empty input, and mutation. State those policies before choosing a representation or algorithm.",
        5: "A domain model should make valid state easy to represent and invalid changes visible. Put invariants near the operation that can break them; expose a small interface rather than raw storage.",
        6: "External text or fixture values start untrusted. Parse and validate at the boundary, keep useful diagnostics, and distinguish tool/I/O failure from a valid empty result.",
        7: "A regression check is strongest when it fails for a named reason before repair and passes after the smallest repair. Preserve the witness as a permanent contract example.",
        8: "An independent deliverable begins with a written contract and a small decomposition. Implement one verified behavior at a time and explain a fresh change without copying a solution.",
    }
    specialized = {
        "sql": {
            1: "A relation is a set of rows, and SQL result order is unspecified unless ORDER BY says otherwise.",
            2: "Aggregates treat NULL differently from ordinary values; report row counts and known-value counts deliberately.",
            3: "Join cardinality follows matching rows. Choose inner/outer behavior explicitly and aggregate at the correct grain to avoid duplicate totals.",
            4: "Constraints make invalid states harder to store. A transaction groups related updates so a failure cannot leave a partial result.",
            5: "Primary, foreign, unique, and check constraints each protect a different invariant. NULL policy is part of the schema contract.",
            6: "A transfer or reservation is one atomic state change. Validate capacity/balance inside a transaction and prove rollback with a rejected fixture.",
            7: "SQL regressions should use small seed rows that expose cardinality, NULL, ordering, or rollback mistakes.",
            8: "A small local database is a set of explicit schema, seed, query, and transaction contracts; repeatable setup matters as much as the report.",
        },
        "html": {
            1: "Semantic HTML gives headings, lists, links, and landmarks meaning that remains available without visual styling.",
            2: "A link is a promise of navigation. Its destination must exist, and its text should make sense out of context.",
            3: "Document order and heading structure communicate the content outline to both visual and assistive readers.",
            4: "Labels, fieldsets, legends, and visible instructions connect each input to its purpose and validation expectations.",
            5: "An accessible form needs names, grouping, required-state instructions, and an understandable error route.",
            6: "A linked collection is a graph of local documents and assets; paths, headings, and text alternatives are part of its behavior.",
            7: "A small link or heading regression can break navigation for a whole page. Validate targets and outline after edits.",
            8: "A useful site has a clear document hierarchy, complete local navigation, informative alternatives, and no hidden dependency on a remote service.",
        },
        "css": {
            1: "Selectors choose which elements receive rules; the cascade resolves competing declarations. Keep repeated visual rules predictable.",
            2: "The box model includes content, padding, borders, and intrinsic size. Content should be allowed to grow instead of being clipped to a fixed height.",
            3: "Grid, Flexbox, and intrinsic sizing can reflow content while preserving the document's reading order.",
            4: "Custom properties keep repeated tokens consistent. Focus, disabled, and reduced-motion states must remain perceivable.",
            5: "A component system needs stable tokens and responsive dimensions that tolerate long content and changing state.",
            6: "Interaction styling must cover keyboard focus and reduced motion; hover alone is not an accessible state.",
            7: "A visual regression should name the viewport and state that exposes it, then retain that observation after repair.",
            8: "A responsive page is a set of stable layouts across widths and states, not one screenshot-sized arrangement.",
        },
        "verilog": {
            1: "A combinational module maps current inputs to outputs. A truth table is the complete contract for a small gate.",
            2: "Vector width and signedness determine arithmetic results. Preserve carry bits when the output contract requires them.",
            3: "Combinational logic must assign outputs for every branch; an omitted assignment can infer storage or preserve stale values.",
            4: "Clocked state changes on a specified edge. Reset priority, enable behavior, and hold behavior belong in a timed trace.",
            5: "An FSM needs explicit states, a reset contract, complete next-state/output assignments, and a safe response to illegal state.",
            6: "A testbench must sample after the declared clock edge and settling point, checking reset, hold, increment, and boundaries.",
            7: "A useful hardware regression records the clock/input sequence and the expected state/output at each sample point.",
            8: "A simulated controller is complete when its state table, timing rules, reset behavior, and self-checking trace agree.",
        },
        "bash": {
            1: "Shell variables hold text, arithmetic needs an explicit arithmetic context, and quoting keeps values with spaces intact.",
            2: "A shell condition has both a value/domain meaning and an exit status. Bound loops to known fixture inputs and state the rejected range.",
            3: "Bash function output travels through stdout; the function's return status reports success or failure and has a small numeric range.",
            4: "Indexed arrays preserve sequence; associative arrays model keys. Sorting output explicitly avoids depending on map iteration order.",
            5: "A pipeline must preserve exact command status. No match, unreadable input, and a real command failure are different outcomes.",
            6: "Safe file work starts with a dry-run, quoted paths, root confinement, and an idempotent copy rule.",
            7: "A shell regression should exercise spaces, no matches, command errors, and dry-run side effects separately.",
            8: "A local file tool should inventory first, show its plan, confine all paths, verify results, and never delete source data.",
        },
        "beta": {
            1: "A Beta instruction changes registers according to a fixed ISA rule. Trace each state explicitly and preserve the always-zero register.",
            2: "A branch target and loop counter determine termination. Include the zero-iteration case in the trace.",
            3: "Word values live at aligned byte addresses. A declared length bounds loads; the following sentinel is not part of the array.",
            4: "Calls and returns rely on a documented return-address and stack convention. Trace caller-visible registers at each boundary.",
            5: "Macro expansion is a concrete instruction sequence. Verify addresses, bounds, and the chosen calling convention after expansion.",
            6: "A simulator trace is evidence for procedure behavior only when call/return, memory, and register preservation are visible.",
            7: "A one-step loop mutant is exposed by a bounded witness array and a sentinel that must not be read.",
            8: "An independent Beta program is a bounded state trace with a clear memory layout and no assumed operating-system service.",
        },
        "solidity": {
            1: "Solidity functions describe deterministic state or return values in a contract test; no ordinary console or file boundary is implied.",
            2: "Branch and loop bounds matter in contract code. Test accepted and rejected values in the local VM.",
            3: "Pure/view helpers make calculation contracts visible without changing storage.",
            4: "Array and mapping operations need an explicit duplicate, ordering, and empty-state policy.",
            5: "Authorization checks should precede writes so a rejected role change preserves storage.",
            6: "Contract transitions should be atomic and guarded against unauthorized or repeated settlement.",
            7: "A local test should prove a malicious or duplicate call fails and leaves state unchanged.",
            8: "A contract capstone here is local simulation only; roles, bounds, events, and rejected paths form its contract.",
        },
        "go": {
            5: "An interface separates fixture reading from domain transformation. Return an explicit error so a failed read cannot look like a valid empty report.",
            6: "A worker pool needs a bound, a cancellation signal, and a join point. Cancellation stops new work; callers still wait for started work to finish.",
        },
        "javascript": {
            5: "Promise completion order can differ from request order. Preserve the requested index when assembling results, and handle rejection as a separate outcome.",
            6: "Keep one application state object as the source of truth. Render untrusted strings as text, and keep import/export local and explicit.",
        },
        "elixir": {
            5: "A process can own state and accept tagged messages. Bounded receives and explicit stop messages make replies and shutdown observable.",
            6: "A supervisor can recover a worker, but retry policy must be bounded and failure must remain visible to the caller.",
        },
        "erlang": {
            5: "One owner process serializes state changes. Match replies by a request tag and handle timeout instead of trusting message arrival order.",
            6: "Monitor worker failure and cap retries. A controlled restart must not leave the caller waiting forever or spawn unbounded workers.",
        },
    }
    science_notes = {
        "r": [
            "A measurement vector in R can silently recycle values, and NA represents missingness rather than zero. Keep units and missing-value policy explicit.",
            "R comparisons over vectors need a clear NA policy; report which readings were accepted and why boundary values enter a category.",
            "R functions return values under lexical scope. Keep transformations pure and compare floating-point results with an explicit tolerance.",
            "R data frames are column-based; factor labels differ from numeric codes. Count known values separately and define empty and NA behavior.",
            "An R summary model should preserve units and missingness instead of converting unknown measurements to zero.",
            "Base R CSV import needs explicit type/missing checks; plots should carry units and randomized work should set a seed.",
            "A small R regression fixture should expose recycling, NA, type, or tolerance errors before repair.",
            "A reproducible R report needs clean fixture data, stable transformations, labeled plots, and limits on what the sample supports.",
        ],
        "fortran": [
            "Fortran source should use implicit none, declared kinds, and explicit output units so precision and formatting are intentional.",
            "Fortran branches and loops should include exact inclusive boundaries and a documented loop limit.",
            "Module procedures with intent(in/out/inout) make data flow visible and reduce accidental mutation.",
            "Fortran arrays have a declared shape and may use explicit lower bounds. Empty input needs an explicit no-data outcome.",
            "Derived types and allocatable arrays give a numerical model structured fields and clear storage ownership.",
            "Use explicit formats, units, iostat checks, and shape validation when reading a local scientific fixture.",
            "A Fortran regression should check array bounds, iostat failures, and tolerance-based numeric results.",
            "A numerical Fortran report should compare against an analytical benchmark and disclose precision assumptions.",
        ],
        "julia": [
            "Julia values and array shapes should be named clearly; units belong with the measurement rather than in an unlabeled number.",
            "Julia predicates should define exact threshold behavior and process only the supplied bounded sample.",
            "Multiple dispatch can select a measurement transformation by type; keep return values and units explicit.",
            "Julia array shape and element type affect summaries. Empty samples and mixed units need deliberate outcomes.",
            "A Julia measurement model can use types and dispatch to prevent incompatible units from being combined silently.",
            "A reproducible Julia notebook states its local data dependencies and plot dimensions; repeated evaluation should not rely on hidden state.",
            "A Julia regression fixture should expose shape, type, unit, or tolerance mistakes with a small example.",
            "A computational report should compare measured output with a known benchmark and state environment assumptions.",
        ],
        "mathematica": [
            "Wolfram Language keeps exact values when the inputs are exact; label units and avoid approximation until display requires it.",
            "A symbolic rule should state its domain and endpoints instead of relying on a visually plausible plot.",
            "Module-local symbols prevent a helper from changing unrelated notebook state; exact results can remain separate from numeric display.",
            "Lists and symbolic expressions can have different shapes. Report empty data deliberately and preserve exact arithmetic where possible.",
            "Scoped symbolic models should keep assumptions, units, and transformations explicit.",
            "A local notebook import should validate dimensions and distinguish exact symbolic output from approximate numeric output.",
            "A Wolfram regression should include exact expected values and a separate tolerance check for numerical approximation.",
            "A symbolic/numerical experiment should show the exact derivation, numeric comparison, and fixture/tool assumptions separately.",
        ],
        "matlab": [
            "MATLAB variables and arrays have explicit shapes; keep units visible and distinguish matrix from elementwise arithmetic.",
            "MATLAB conditions should classify each supplied reading with stated inclusive boundaries and no accidental vector ambiguity.",
            "A MATLAB function should accept documented dimensions and return values without hidden workspace dependencies.",
            "Array shape, indexing, and empty-vector behavior are part of the measurement summary contract.",
            "Numerical functions need unit/shape checks, conditioning awareness, and clear tolerance-based comparisons.",
            "Import supplied numeric data, validate dimensions, and label plots; save only within the supplied workspace.",
            "A numerical regression should include shape boundaries and compare floating-point values using a declared tolerance.",
            "A reproducible report should compare against an analytical benchmark and show convergence without overstating results.",
        ],
    }
    if course["id"] in science_notes:
        return science_notes[course["id"]][order - 1]
    if course["id"] in specialized and order in specialized[course["id"]]:
        return specialized[course["id"]][order]
    if kind in specialized and order in specialized[kind]:
        return specialized[kind][order]
    return notes[order]


def fixture_packet(course: dict, milestone: dict, quest: dict) -> dict:
    order = milestone["order"]
    lane = quest["lane"]
    kind = category(course)
    common = {
        "fixture_policy": "Use these values as disposable local fixtures. Do not use learner, production, account, or network data.",
        "cases": [],
    }
    if course["id"] in {"r", "fortran", "julia", "mathematica", "matlab"}:
        science_inputs = {
            1: [{"raw": 21.5, "offset": 0.5}, {"raw": 0.0, "offset": -0.5}, {"raw": 18.0, "offset": 1.0}],
            2: [[-1, 0, 20, 21], [9, 10, 30, 31], [12, 25, 26, 40]],
            3: [[0, 100], [1, 4, 9], [3, 8, 11]],
            4: [[2, 4, 6], [5], []],
            5: {"valid": {"value": 18.5, "unit": "C", "count": 3}, "missing_group": [10, None, 20], "bad_shape": {"shape": [2, 3], "values": [1, 2, 3]}},
            6: {"csv": ["sample_id,value,unit", "s1,12.5,C", "s2,14.0,C", "s3,,C", "s4,not-a-number,C"], "matrix_header": "2x3", "matrix_values": [1, 2, 3, 4, 5, 6]},
            7: {"normal": [2, 4, 6], "missing": [10, None, 20], "near_equal": {"actual": 373.1500001, "expected": 373.15}},
            8: {"group_a": [2, 4, 6], "group_b": [5], "analytic_reference": 4.0, "tolerance": 0.000001},
        }
        common["seed_data"] = science_inputs[order]
        common["cases"] = [{"id": f"science-case-{i + 1}", "input": science_inputs[order], "expected_observation": check} for i, check in enumerate(quest["acceptance_checks"])]
    elif course["id"] == "bash":
        bash_inputs = {
            1: {"points_per_item": 17, "item_count": 3, "bonus_points": 4},
            2: {"build": [0, 1, 2, 4, -1, 5], "stress": [-10, 0, 1, 12, 13, 24, 25, 30, -11, 31], "remix": [0, 2, 4, 5]}[lane],
            3: {"arguments": [17, 3, 4], "zero_result": 0},
            4: {"tags": ["hmm", "hmm", "aha", "hmm"]},
            5: {"paths": ["fixtures/odd notes.txt", "fixtures/subfolder/paper-comet.txt"], "missing_pattern": "not-present"},
            6: {"fixture_tree": {"fixtures/odd notes.txt": "moon clock\nquiet bell\n", "fixtures/subfolder/paper-comet.txt": "local fixture only\n"}, "copy_destination": "fixtures/output"},
            7: {"normal_match": "moon", "no_match": "not-present", "simulated_failure": "unreadable fixture", "spaced_path": "fixtures/odd notes.txt"},
            8: {"fixture_tree": {"fixtures/odd notes.txt": "moon clock\nquiet bell\n", "fixtures/subfolder/paper-comet.txt": "local fixture only\n"}},
        }
        common["seed_data"] = bash_inputs[order]
        common["cases"] = [{"id": f"bash-case-{i + 1}", "input": bash_inputs[order], "expected_observation": check} for i, check in enumerate(quest["acceptance_checks"])]
        if order >= 5:
            common["starter_packet"] = {"fixture_tree": bash_inputs[order].get("fixture_tree", bash_inputs[5].get("fixture_tree")), "root": "fixtures", "dry_run_default": True}
    elif kind == "programming" and order <= 4:
        if order == 1:
            common["cases"] = [
                {"id": "normal", "input": {"points_per_item": 17, "item_count": 3, "bonus_points": 4}, "expected": {"base_score": 51, "final_score": 55}},
                {"id": "empty-round", "input": {"points_per_item": 17, "item_count": 0, "bonus_points": 4}, "expected": {"base_score": 0, "final_score": 4}},
                {"id": "small", "input": {"points_per_item": 8, "item_count": 2, "bonus_points": 1}, "expected": {"base_score": 16, "final_score": 17}},
            ]
        elif order == 2:
            values = [0, 1, 2, 4, -1, 5] if lane == "build" else [-10, 0, 1, 12, 13, 24, 25, 30, -11, 31] if lane == "stress" else [0, 2, 4, 5]
            common["cases"] = [{"id": "classification", "input": values, "expected": quest["acceptance_checks"][0]}, {"id": "invalid-bounds", "input": [-11, 31], "expected": "both values are rejected"}, {"id": "empty", "input": [], "expected": "zero processed values and normal termination"}]
        elif order == 3:
            common["cases"] = [
                {"id": "low", "input": 0, "expected": 2 if lane == "remix" else 0},
                {"id": "middle", "input": 7 if lane != "build" else 4, "expected": 9 if lane == "remix" else 7 if lane == "stress" else 40},
                {"id": "upper", "input": 12 if lane == "remix" else 10 if lane == "build" else 14, "expected": 10 if lane == "remix" else 100 if lane == "build" else 10},
            ]
        else:
            if lane == "build":
                values, expected = ["hmm", "hmm", "aha", "hmm"], [("hmm", 2), ("aha", 1), ("hmm", 1)]
            elif lane == "stress":
                values, expected = ["blue", "red", "blue"], {"blue": ["blue", "blue"], "red": ["red"]}
            else:
                values, expected = ["z", "a", "m"], {"shared": ["m", "z"], "one_sided": ["a", "b"]}
            common["cases"] = [{"id": "normal", "input": values, "expected": expected}, {"id": "empty", "input": [], "expected": "empty output; no error"}, {"id": "source-preserved", "input": values, "expected": "source sequence is unchanged after operation"}]
    elif kind == "sql":
        rows = {
            1: {"exhibits": [[1, "moon clock", "moon"], [2, "quiet bell", "sun"], [4, "paper comet", "moon"]]} if lane == "build" else {"exhibits": [[1, "odd clock", "odd"], [2, "quiet bell", "quiet"], [3, "paper comet", "odd"]]} if lane == "stress" else {"exhibits": [[1, "moon clock", "moon", 12], [2, "quiet bell", "sun", 7]]},
            2: {"visits": [[1, "moon", 10], [2, "moon", None], [3, "sun", 4]]},
            3: {"visitors": [[1, "Ada"], [2, "Bo"]], "visits": [[1, 1, 20], [2, 1, 10]]},
            4: {"slots": [[1, 4], [2, 3]]},
            5: {"cards": [["c1", "moon clock", 2]]},
            6: {"venues": [["v1", 3]], "reservations": []},
            7: {"witness": [[1, "parent-a", 10], [2, "parent-a", 10], [3, "parent-b", None]]},
            8: {"events": [["e1", "moon room", 4], ["e2", "quiet room", 0]], "visits": [["u1", "e1"], ["u2", "e1"]]},
        }
        common["seed_data"] = rows[order]
        common["cases"] = [{"id": f"case-{i + 1}", "setup": "Load the seed rows into a disposable local database using the course's declared SQL engine.", "expected_observation": check} for i, check in enumerate(quest["acceptance_checks"])]
    elif kind == "html":
        if order in {4, 5}:
            starter_markup = '<main><h1>Moonlight Tour RSVP</h1><form><fieldset><legend>Choose an arrival window</legend><label><input type="radio" name="arrival" value="early"> Early tour</label><label><input type="radio" name="arrival" value="late"> Late tour</label></fieldset><label for="email">Contact email</label><input id="email" name="email" type="email" required><p id="email-help">A local exercise only; no information is sent anywhere.</p><button type="submit">Save RSVP</button></form></main>'
        else:
            starter_markup = "Create a document with title 'Oddity Field Notes', a main landmark, and three local oddity records named Moon Clock, Quiet Bell, and Paper Comet."
        common["starter_packet"] = {"files": ["index.html"], "starter_markup": starter_markup}
        common["cases"] = [{"id": f"browser-check-{i + 1}", "action": "Open the local page, inspect the document outline or keyboard path named in the check.", "expected_observation": check} for i, check in enumerate(quest["acceptance_checks"])]
    elif kind == "css":
        if order in {4, 6, 8}:
            controls = '<nav><a href="#details">Details</a></nav><button type="button">Save filter</button><button type="button" disabled>Loading</button><label><input type="checkbox" name="reduce-motion"> Reduce motion preview</label>'
        else:
            controls = ""
        common["starter_packet"] = {"files": ["index.html", "styles.css"], "starter_markup": '<main><h1>Oddity Field Notes With A Surprisingly Long Display Title</h1>' + controls + '<section class="oddity-grid"><article class="oddity"><h2>Moon Clock</h2><p>Chimes only on cloudy nights.</p></article><article class="oddity"><h2>Paper Comet With A Surprisingly Long Name</h2><p>Needs room to wrap over several lines.</p></article><article class="oddity"><h2>Quiet Bell</h2><p>Never rings during the tour.</p></article></section><section id="details"><h2>Visit details</h2><p>All content is local fixture text.</p></section></main>'}
        common["cases"] = [{"id": f"visual-check-{i + 1}", "required_viewports": ["320px", "768px", "1280px"], "required_states": ["keyboard focus", "disabled", "reduced motion"], "expected_observation": check} for i, check in enumerate(quest["acceptance_checks"])]
    elif kind == "verilog":
        common["seed_data"] = {"clock": "10 time-unit period", "reset": "asserted for two rising edges", "testbench_rule": "sample after each rising edge and the declared settling delay"}
        common["cases"] = [{"id": f"trace-{i + 1}", "input_sequence": "Apply the reset/control/opcode values named by the check.", "expected_observation": check} for i, check in enumerate(quest["acceptance_checks"])]
    elif kind == "beta":
        common["seed_data"] = {"word_array": [2, 4, 6, 4, 2], "word_bytes": 4, "sentinel": 99, "array_length": 5, "starting_byte_address": 256}
        common["cases"] = [{"id": f"trace-{i + 1}", "input": common["seed_data"]["word_array"], "expected_observation": check} for i, check in enumerate(quest["acceptance_checks"])]
    elif course["id"] == "bash":
        common["starter_packet"] = {"fixture_tree": {"fixtures/odd notes.txt": "moon clock\nquiet bell\n", "fixtures/subfolder/paper-comet.txt": "local fixture only\n"}, "copy_destination": "fixtures/output"}
        common["cases"] = [{"id": f"shell-check-{i + 1}", "command_scenario": "Run only against the disposable fixture tree and capture stdout plus exit status.", "expected_observation": check} for i, check in enumerate(quest["acceptance_checks"])]
    elif course["id"] == "solidity":
        common["seed_data"] = {"test_accounts": ["curator-A", "visitor-B", "visitor-C"], "test_values_only": True, "deployment": "local test VM only"}
        common["cases"] = [{"id": f"local-vm-check-{i + 1}", "call_sequence": "Execute the named action using only the local test accounts.", "expected_observation": check} for i, check in enumerate(quest["acceptance_checks"])]
    elif course["id"] == "go" and order in {5, 6}:
        common["seed_data"] = {"jobs": [{"id": "job-c", "delay_ms": 30}, {"id": "job-a", "delay_ms": 5}, {"id": "job-b", "delay_ms": 15}], "worker_limit": 2, "cancel_after_ms": 10}
        common["cases"] = [{"id": f"worker-case-{i + 1}", "job_fixtures": common["seed_data"], "expected_observation": check} for i, check in enumerate(quest["acceptance_checks"])]
    elif course["id"] == "javascript" and order in {5, 6}:
        common["seed_data"] = {"requests": [{"id": "first", "delay_ms": 30, "result": "Moon Clock"}, {"id": "second", "delay_ms": 5, "result": "<img src=x>"}, {"id": "third", "delay_ms": 15, "result": "Quiet Bell"}], "requested_order": ["first", "second", "third"]}
        common["cases"] = [{"id": f"async-case-{i + 1}", "request_fixtures": common["seed_data"], "expected_observation": check} for i, check in enumerate(quest["acceptance_checks"])]
    elif course["id"] in {"elixir", "erlang"} and order in {5, 6}:
        common["seed_data"] = {"messages": [{"ref": "r1", "action": "lookup", "value": "moon"}, {"ref": "r2", "action": "lookup", "value": "bell"}], "worker_failure": "one controlled fixture failure", "retry_limit": 1}
        common["cases"] = [{"id": f"message-case-{i + 1}", "message_fixtures": common["seed_data"], "expected_observation": check} for i, check in enumerate(quest["acceptance_checks"])]
    else:
        common["seed_data"] = {"records": [["card-01", "Moon Clock", 2], ["card-02", "Quiet Bell", 1]], "invalid_records": [["", "Missing ID", 3], ["card-bad", "Bad Count", "many"]]}
        common["cases"] = [{"id": f"case-{i + 1}", "input": common["seed_data"], "expected_observation": check} for i, check in enumerate(quest["acceptance_checks"])]
    common["evaluation_mode"] = {
        "sql": "run manually against disposable local database and compare rows/state",
        "html": "inspect local document structure, links, and keyboard route",
        "css": "inspect browser at stated viewport and interaction state",
        "verilog": "run local simulator testbench if available, otherwise produce an explicit timing trace",
        "beta": "run BSim if available, otherwise produce an address/register trace",
        "bash": "run in an existing Unix shell against the disposable fixture tree",
        "solidity": "run in a local test VM only; no deployment",
    }.get(kind, "use the language's locally available toolchain and manually compare every fixture; unavailable adapters do not count as passes")
    return common


def debug_challenge(course: dict, milestone: dict, quest: dict) -> dict:
    order = quest["curriculum_reference"]["milestone_id"].rsplit("-m", 1)[-1]
    number = int(order)
    kind = category(course)
    course_id = course["id"]
    specific = {
        "bash": ["Split one spaced filename by omitting quotes.", "Shift a range boundary by one reading.", "Use function exit status where a computed value belongs.", "Mutate the input array while producing a report.", "Mask a command failure with unconditional success.", "Perform a copy during dry-run preview.", "Collapse no-match and command-error outcomes.", "Allow a destination path outside the fixture root."],
        "sql": ["Omit explicit ORDER BY from a query that promises a stable order.", "Use COUNT(*) where known-value count is required.", "Use an inner join where zero-related-row parents must remain.", "Remove a check/foreign-key constraint from the schema.", "Allow one invalid domain state through the table constraint.", "Commit the first update before the related update can fail.", "Reintroduce the join/NULL/partial-transaction bug named in the quest.", "Remove a required integrity constraint from the database."],
        "html": ["Remove the main landmark from the document.", "Change one fragment target so a navigation link is broken.", "Remove the header association from the data table.", "Detach a form control from its visible label.", "Remove the legend or plain-language error instruction.", "Break one relative page or asset path.", "Break the named fragment link and retain its failing check.", "Remove a useful alternative or local navigation destination."],
        "css": ["Apply a broad selector that changes unrelated elements.", "Give a content box a fixed height that clips the long label.", "Force desktop columns at the narrow viewport.", "Remove the visible focus rule.", "Fix component width so intrinsic text cannot reflow.", "Ignore the reduced-motion preference for the reveal.", "Seed the focus/clipping/motion regression named in the quest.", "Clip the long itinerary/poster title at a supported viewport."],
        "verilog": ["Invert one gate output in the truth table.", "Truncate the carry bit from the sum.", "Omit a default assignment so output retains stale state.", "Update state on the wrong clock edge.", "Leave one FSM state without a safe next-state/output assignment.", "Sample outputs before the declared settling point.", "Seed the reset/edge/default mutant named in the quest.", "Let a request override reset priority."],
        "beta": ["Overwrite a source register before its value is consumed.", "Move the loop branch boundary so one iteration is skipped or repeated.", "Read the sentinel word just beyond the declared array.", "Overwrite the return address during the second call.", "Expand the macro with one incorrect byte offset.", "Fail to restore a documented caller register or stack position.", "Add one extra load past the declared length.", "Compare the final pair by reading beyond the array bound."],
        "solidity": ["Change one pure calculation result for every input.", "Move an inclusive role/range boundary by one value.", "Write storage inside an operation that should only return a value.", "Permit a duplicate record in the local contract state.", "Perform the role/state write before authorization is checked.", "Permit duplicate settlement or unauthorized withdrawal.", "Bypass the one-time transition guard.", "Allow a non-curator to record a visitor."],
        "programming": [
            "Return a fixed result instead of computing from the current fixture.",
            "Move one branch boundary by one value.",
            "Print from the calculation helper and return no reusable value.",
            "Mutate or reorder the source collection during transformation.",
            "Allow an invalid record to change accepted domain state.",
            "Treat malformed input or I/O failure as a valid empty result.",
            "Recreate the named mutant from this quest and keep its smallest failing input.",
            "Remove one required capstone behavior and check it with unseen input.",
        ],
    }
    if course_id in {"r", "fortran", "julia", "mathematica", "matlab"}:
        mutations = [
            "Reuse the first raw measurement for every record instead of applying the offset.",
            "Move one inclusive measurement threshold by a single unit.",
            "Change the input vector while computing the calibrated output.",
            "Divide by the wrong count or return a fake mean for an empty vector.",
            "Drop unit metadata or accept an incompatible shape.",
            "Replace malformed/missing input with numeric zero.",
            "Recreate the missingness/index/tolerance mutant named by this quest.",
            "Hard-code the benchmark output instead of calculating from the fixture.",
        ]
    else:
        mutations = specific[kind]
    if course_id == "go" and number == 6:
        mutation = "Ignore context cancellation and continue scheduling fixture jobs after cancellation."
    elif course_id == "go" and number == 5:
        mutation = "Return an empty successful report after the reader interface returns an error."
    elif course_id == "javascript" and number == 5:
        mutation = "Append asynchronous results in completion order instead of requested order."
    elif course_id == "javascript" and number == 6:
        mutation = "Render imported user text through an HTML-interpreting sink instead of text content."
    elif course_id in {"elixir", "erlang"} and number == 5:
        mutation = "Reply without the request tag so a delayed response can satisfy the wrong caller."
    elif course_id in {"elixir", "erlang"} and number == 6:
        mutation = "Retry worker failure without a bound or leave the failed worker running."
    else:
        mutation = mutations[number - 1]
    witness_indices = {
        "bash": [0, 1, 2, 0, 2, 0, 1, 2],
        "sql": [0, 1, 0, 1, 1, 1, 0, 2],
        "html": [2, 0, 1, 0, 1, 0, 0, 2],
        "css": [0, 0, 0, 0, 0, 0, 0, 0],
        "verilog": [0, 0, 1, 0, 2, 1, 0, 1],
        "beta": [0, 1, 2, 0, 0, 2, 0, 1],
        "solidity": [0, 1, 0, 1, 1, 1, 0, 1],
        "programming": [1, 1, 1, 2, 1, 1, 0, 0],
    }
    if course_id in {"r", "fortran", "julia", "mathematica", "matlab"}:
        witness_index = [1, 0, 1, 0, 2, 1, 0, 1][number - 1]
    else:
        witness_index = witness_indices[kind][number - 1]
    if course_id == "go" and number == 5:
        witness_index = 1
    elif course_id == "go" and number == 6:
        witness_index = 1
    elif course_id == "javascript" and number == 6:
        witness_index = 2
    elif course_id in {"elixir", "erlang"} and number == 6:
        witness_index = 1
    return {
        "mutation": mutation,
        "witness": quest["acceptance_checks"][witness_index],
        "procedure": [
            "Record the expected result before changing the implementation.",
            "Apply only the named defect and run the witness fixture.",
            "Write down expected versus observed behavior and identify the smallest responsible rule.",
            "Repair that rule, run every fixture again, and retain the witness as a regression check.",
        ],
        "expected_learning_evidence": "The learner can explain why the witness failed before repair and why the minimal repair restores the contract.",
    }


def build_full_unit(course: dict, milestone: dict, quest: dict) -> dict:
    note = concept_note(course, milestone)
    skills = milestone["skills"]
    lesson_concepts = [skills[0], skills[1] if len(skills) > 1 else skills[0], skills[-1]]
    source_readings = []
    for lesson in milestone["lessons"]:
        for assignment in lesson.get("reading_assignments", []):
            if assignment not in source_readings:
                source_readings.append(assignment)
    tests = fixture_packet(course, milestone, quest)
    implementation_steps = [
        f"Write the smallest {skills[0].lower()} behavior that handles the normal fixture.",
        f"Add the boundary and rejection rules required by {skills[1].lower() if len(skills) > 1 else skills[0].lower()}.",
        f"Keep the interface and state policy from {skills[-1].lower()} visible in the design.",
        "Run or inspect every provided case; record expected and observed results separately.",
    ]
    if category(course) == "html":
        implementation_steps = ["Create the named local document and semantic landmarks.", "Add the required content and complete in-page/local links.", "Check labels, headings, alternatives, and keyboard reading order.", "Open locally and record each browser observation."]
    elif category(course) == "css":
        implementation_steps = ["Create the supplied markup and attach the local stylesheet.", "Implement the layout with intrinsic sizing and named tokens.", "Add keyboard, disabled, and reduced-motion states where required.", "Inspect every named viewport and record clipping, overflow, and focus results."]
    elif category(course) == "sql":
        implementation_steps = ["Create only the disposable local schema and seed rows.", "Write the simplest query/constraint/transaction that matches the contract.", "Run normal, boundary, and rejection cases; inspect the rows after each action.", "Reset the fixture and repeat to prove setup and output are deterministic."]
    elif category(course) == "verilog":
        implementation_steps = ["Write the module interface, widths, and reset/clock contract.", "Implement one truth-table row or state transition at a time.", "Complete every combinational branch and state hold/reset path.", "Run the timed trace and record expected/observed outputs at each sample."]
    elif course["id"] == "beta-assembly":
        implementation_steps = ["Draw the register and memory contract before writing instructions.", "Trace the normal case one instruction at a time.", "Add the declared boundary case and prove addresses stay in bounds.", "Compare the final register/stack state with the fixture oracle."]
    elif course["id"] == "bash":
        bash_steps = {
            1: ["Assign the points, item count, and bonus to named shell variables.", "Use an arithmetic context to calculate the base and final scores.", "Print labels using quoted expansions.", "Change one value and rerun to prove the calculation is not hard-coded."],
            2: ["Store the finite fixture values in an array.", "Write explicit case/range handling for each accepted band.", "Count accepted and rejected values separately.", "Run the boundary and empty-array fixtures and confirm termination."],
            3: ["Write one function that emits a computed number and one that prints a label.", "Capture the function's stdout separately from its exit status.", "Handle a valid zero result without treating it as failure.", "Call the helpers twice to prove they do not rely on hidden global state."],
            4: ["Represent the sequence with an indexed array and keyed counts with an associative array.", "Choose and document a duplicate/order policy.", "Sort report keys explicitly where stable order is promised.", "Verify the source array is unchanged and test an empty array."],
            5: ["Resolve and quote fixture paths, including a name with spaces.", "Capture each command's exact exit status immediately.", "Represent no-match, unreadable file, and command failure as separate outcomes.", "Repeat the report and compare output ordering."],
            6: ["Create a disposable fixture root and resolve its canonical path.", "Print a dry-run plan before any copy operation.", "Reject out-of-root paths and require an explicit copy flag.", "Run twice and verify the operation is confined and idempotent."],
            7: ["Record the expected result for normal, no-match, and failure fixtures.", "Apply only the named shell mutation and capture stdout plus status.", "Repair the smallest quoting/status/root rule that caused the failure.", "Rerun the complete fixture set and retain the witness regression."],
            8: ["Inventory only the supplied fixture tree and produce a deterministic report.", "Keep source paths quoted and distinguish empty results from errors.", "Verify the report without copying or deleting source files.", "Run twice and compare the output and fixture tree state."],
        }
        implementation_steps = bash_steps[milestone["order"]]
    elif course["id"] == "solidity":
        implementation_steps = ["Define the local state variables and accepted transition first.", "Put authorization, capacity, and duplicate checks before storage writes.", "Exercise normal and rejected calls with local test accounts.", "Compare emitted results and final storage after each call sequence."]
    elif course["id"] == "go" and milestone["order"] == 5:
        implementation_steps = ["Define a small reader interface and a fixture-backed implementation.", "Return parsed records and read failures as distinct outcomes.", "Transform records into a stable report behind the interface.", "Use a fake reader to verify normal, empty, and failed-read behavior."]
    elif course["id"] == "go" and milestone["order"] == 6:
        implementation_steps = ["Set a maximum number of active workers and make each job use the supplied context.", "Stop scheduling when cancellation arrives, then wait for already-started jobs.", "Collect worker errors without losing successful result identity.", "Run the delayed fixture with cancellation and verify no work remains after return."]
    elif course["id"] == "javascript" and milestone["order"] == 5:
        implementation_steps = ["Create three local promises with different completion delays.", "Keep the request index with each result so final order follows the request list.", "Represent one rejection as an explicit result without discarding fulfilled items.", "Repeat with different delays and verify order remains stable."]
    elif course["id"] == "javascript" and milestone["order"] == 6:
        implementation_steps = ["Represent the reading-list state in one object and update it through named actions.", "Render text using textContent and controls with semantic DOM elements.", "Implement local JSON import/export with malformed-input feedback.", "Exercise keyboard controls, empty state, and text containing markup characters."]
    elif course["id"] in {"elixir", "erlang"} and milestone["order"] == 5:
        implementation_steps = ["Define the owner process API and tagged request/reply message shape.", "Keep mutable process state private to the owner.", "Bound waits and handle unknown messages without corrupting state.", "Send two overlapping tagged requests and match each reply to its request."]
    elif course["id"] in {"elixir", "erlang"} and milestone["order"] == 6:
        implementation_steps = ["Start one local worker under the course's supervision/monitoring approach.", "Trigger the supplied controlled failure and observe the owner/supervisor outcome.", "Apply the stated retry limit and give up with an explicit failure result.", "Stop the worker tree cleanly and verify no request remains waiting."]
    else:
        implementation_steps[0] = f"Restate the contract for {quest['title']} in a comment or short design note."
    checkpoint = [
        {"id": "q1", "kind": "explain", "question": "Which course-specific teaching rule or invariant must this quest preserve?", "expected_answer": milestone.get("teaching_note", note), "points": 20},
        {"id": "q2", "kind": "predict", "question": "Before running the normal fixture, predict the output/state and name the rule that determines it.", "expected_answer": tests["cases"][0].get("expected", tests["cases"][0].get("expected_observation")), "points": 20},
        {"id": "q3", "kind": "case-analysis", "question": "What does the second fixture prove, and which expected observation should your work match?", "expected_answer": tests["cases"][min(1, len(tests["cases"]) - 1)].get("expected", tests["cases"][min(1, len(tests["cases"]) - 1)].get("expected_observation")), "points": 20},
        {"id": "q4", "kind": "debug", "question": "What did the seeded defect change, which witness exposes it, and why is your repair the smallest one?", "expected_answer": quest["debug_challenge"]["witness"], "points": 20},
        {"id": "q5", "kind": "transfer", "question": "Propose one new valid input or state transition, predict its outcome, and explain how you would verify it.", "expected_answer": "A new learner-authored fixture with a correct prediction and a verification method appropriate to this course.", "points": 20},
    ]
    return {
        "unit_type": "complete_optional_milestone",
        "unit_version": 1,
        "purpose": f"Practice {', '.join(skills)} through an independent project that transfers the milestone ideas into a new domain.",
        "prerequisites": [f"Complete or be comfortable with milestone {milestone['order']} of {course['title']}.", "Use only the course toolchain already available locally; setup and adapters are not supplied by this quest pack."],
        "original_concept_note": note,
        "course_alignment": {
            "course_id": course["id"],
            "milestone_id": milestone["id"],
            "milestone_skills": skills,
            "teaching_note": milestone.get("teaching_note", ""),
            "existing_project_context": milestone["project"]["brief"],
            "existing_project_critical_constraints": milestone["project"].get("critical_constraints", []),
            "transfer_boundary": "The side quest uses a new domain but retains the course concepts and safety rules shown above.",
        },
        "reading_route": source_readings,
        "learning_outcomes": [f"Apply {skill.lower()} in a fresh project context." for skill in skills] + ["Predict, inspect, and explain one boundary result before treating the quest as complete."],
        "guided_sessions": [
            {
                "id": "plan-and-predict",
                "title": "Read the contract and predict",
                "mode": "read-design-predict",
                "estimated_minutes": 20,
                "concept_focus": lesson_concepts[0],
                "explanation": note,
                "learner_actions": ["Read the quest brief, deliverable, constraints, and fixture packet.", "Mark the normal input, boundary input, rejection case, and state that must remain unchanged.", "Predict the result of the normal and boundary fixtures before running anything.", "Write the public inputs, outputs, and one invariant in a short design card."],
                "completion_evidence": "A prediction sheet and a one-paragraph contract written before implementation.",
            },
            {
                "id": "build-the-smallest-version",
                "title": "Build the smallest complete version",
                "mode": "implement",
                "estimated_minutes": 35,
                "concept_focus": lesson_concepts[1],
                "explanation": f"Use the course concepts '{lesson_concepts[1]}' to implement the quest contract in small verified steps. {milestone.get('teaching_note', note)}",
                "learner_actions": implementation_steps,
                "completion_evidence": "The required artifact exists and every acceptance case has an expected/observed record.",
            },
            {
                "id": "break-repair-transfer",
                "title": "Break it, repair it, and transfer it",
                "mode": "debug-review-transfer",
                "estimated_minutes": 30,
                "concept_focus": lesson_concepts[2],
                "explanation": "A check must witness the defect before repair and remain useful after the repair. Finish by testing a new input that was not copied from the fixture packet.",
                "learner_actions": quest["debug_challenge"]["procedure"],
                "completion_evidence": "A failing-before/passing-after witness, a retained regression case, and one independently designed transfer case.",
            },
        ],
        "project_plan": implementation_steps,
        "starter_packet": tests.get("starter_packet", {"files_to_create": ["a source file in the course language"], "seed_data": tests.get("seed_data", "Use the fixture data listed below.")}),
        "fixture_packet": tests,
        "debug_challenge": quest["debug_challenge"],
        "hints": [
            f"Hint 1: Start with the observable behavior in the first acceptance check and write its input/output on paper.",
            f"Hint 2: Separate the normal path from the boundary or failure path named by '{lesson_concepts[-1]}'.",
            "Hint 3: Run only the smallest witness case after changing one rule; then rerun the complete fixture set.",
        ],
        "checkpoint": {"passing_percent": 80, "question_count": 5, "total_points": 100, "questions": checkpoint},
        "project_rubric": [
            {"criterion": "Required observable behavior", "points": 40},
            {"criterion": "Boundary and failure behavior", "points": 20},
            {"criterion": "Appropriate course constructs and decomposition", "points": 15},
            {"criterion": "Reproducible checks and regression evidence", "points": 15},
            {"criterion": "Explanation, setup, and usable delivery", "points": 10},
        ],
        "mastery_gate": {
            "all_guided_sessions_complete": True,
            "checkpoint_min_percent": 80,
            "all_acceptance_cases_pass": True,
            "project_min_score": 80,
            "critical_constraints_all_pass": True,
            "retry_policy": "Unlimited repair attempts; after remediation, add a fresh learner-authored variant.",
            "progression_effect": "Optional quest completion only; never grants or replaces course milestone completion.",
        },
        "evaluation_limits": "Activity specification only. Runtime verification is local/manual unless the named course toolchain and a tested adapter are available; missing tooling is not a learner failure and cannot be recorded as a pass.",
    }


def score_quest(quest: dict) -> dict:
    focus = quest.get("course_focus", {})
    unit = quest.get("full_unit", {})
    sessions = unit.get("guided_sessions", [])
    fixture_cases = unit.get("fixture_packet", {}).get("cases", [])
    checkpoint = unit.get("checkpoint", {})
    rubric = unit.get("project_rubric", [])
    gate = unit.get("mastery_gate", {})
    alignment = unit.get("course_alignment", {})
    questions = checkpoint.get("questions", [])
    has_focus = bool(focus.get("skills")) and bool(quest.get("curriculum_reference", {}).get("milestone_id")) and alignment.get("milestone_skills") == focus.get("skills") and alignment.get("teaching_note") == focus.get("teaching_note") and len(unit.get("learning_outcomes", [])) >= len(focus.get("skills", []))
    has_lessons = len(sessions) == 3 and [session.get("id") for session in sessions] == ["plan-and-predict", "build-the-smallest-version", "break-repair-transfer"] and all(len(session.get("learner_actions", [])) >= 4 and session.get("completion_evidence") and session.get("explanation") for session in sessions)
    has_project = len(fixture_cases) >= 3 and len(unit.get("project_plan", [])) >= 4 and bool(unit.get("starter_packet")) and len(quest.get("acceptance_checks", [])) >= 3 and all(case.get("expected") is not None or case.get("expected_observation") for case in fixture_cases)
    has_assessment = len(questions) == 5 and sum(item.get("points", 0) for item in questions) == 100 and questions[0].get("expected_answer") == alignment.get("teaching_note") and questions[3].get("expected_answer") == quest.get("debug_challenge", {}).get("witness") and sum(item.get("points", 0) for item in rubric) == 100 and len(quest.get("debug_challenge", {}).get("procedure", [])) == 4
    has_gate = gate.get("checkpoint_min_percent") == 80 and gate.get("project_min_score") == 80 and gate.get("all_acceptance_cases_pass") is True and "never grants or replaces" in gate.get("progression_effect", "")
    limits = " ".join(quest.get("constraints", [])).lower()
    is_local = "disposable fixtures" in limits and "does not replace" in limits
    is_scoped = 60 <= sum(session.get("estimated_minutes", 0) for session in sessions) <= 120 and quest.get("timebox_minutes") == sum(session.get("estimated_minutes", 0) for session in sessions) and bool(quest.get("deliverable"))
    dimensions = {
        "milestone_alignment": 2.0 if has_focus else 0,
        "instructional_sequence": 2.0 if has_lessons else 0,
        "project_and_fixtures": 2.0 if has_project else 0,
        "assessment_and_debugging": 2.0 if has_assessment else 0,
        "mastery_and_safety": 2.0 if has_gate and is_local and is_scoped else 0,
    }
    return {"dimensions": dimensions, "score": round(sum(dimensions.values()), 1), "result": "pass" if sum(dimensions.values()) >= 8.5 else "revise", "score_type": "automated completeness and consistency score; editorial reviewer score is recorded separately"}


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
                    "timebox_minutes": UNIT_TIMEBOX_MINUTES,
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
                quest["debug_challenge"] = debug_challenge(course, milestone, quest)
                quest["full_unit"] = build_full_unit(course, milestone, quest)
                quest["completeness_audit"] = score_quest(quest)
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
                unit = quest.get("full_unit", {})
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
                if quest["timebox_minutes"] != sum(session.get("estimated_minutes", 0) for session in unit.get("guided_sessions", [])):
                    errors.append(f"{quest['id']}: timebox does not match guided sessions")
                if quest["completeness_audit"]["score"] < 8.5:
                    errors.append(f"{quest['id']}: below 8.5 completeness threshold")
                if quest["completeness_audit"] != score_quest(quest):
                    errors.append(f"{quest['id']}: stale or unsupported completeness score")
                if unit.get("unit_type") != "complete_optional_milestone" or len(unit.get("guided_sessions", [])) != 3:
                    errors.append(f"{quest['id']}: full milestone sequence missing")
                if len(unit.get("fixture_packet", {}).get("cases", [])) < 3:
                    errors.append(f"{quest['id']}: fewer than three fixture cases")
                if any(not (case.get("expected") is not None or case.get("expected_observation")) for case in unit.get("fixture_packet", {}).get("cases", [])):
                    errors.append(f"{quest['id']}: fixture case lacks an oracle")
                if len(unit.get("checkpoint", {}).get("questions", [])) != 5 or sum(q.get("points", 0) for q in unit.get("checkpoint", {}).get("questions", [])) != 100:
                    errors.append(f"{quest['id']}: checkpoint does not total 100 points")
                if sum(item.get("points", 0) for item in unit.get("project_rubric", [])) != 100:
                    errors.append(f"{quest['id']}: project rubric does not total 100 points")
                checkpoint_questions = unit.get("checkpoint", {}).get("questions", [])
                if len(checkpoint_questions) >= 4 and checkpoint_questions[3].get("expected_answer") != quest.get("debug_challenge", {}).get("witness"):
                    errors.append(f"{quest['id']}: debug checkpoint and seeded witness disagree")
                if quest.get("debug_challenge", {}).get("witness") not in quest["acceptance_checks"]:
                    errors.append(f"{quest['id']}: debug witness is not an acceptance check")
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
                if category(course) == "html" and milestone["order"] in {4, 5}:
                    markup = unit.get("starter_packet", {}).get("starter_markup", "")
                    if "<label" not in markup or "<fieldset" not in markup or "<form" not in markup:
                        errors.append(f"{quest['id']}: form quest starter lacks form controls and labels")
                if category(course) == "css" and milestone["order"] in {4, 6, 8}:
                    markup = unit.get("starter_packet", {}).get("starter_markup", "")
                    if "<button" not in markup or "disabled" not in markup or "reduce-motion" not in markup:
                        errors.append(f"{quest['id']}: interaction-state quest starter lacks corresponding controls")
                if category(course) == "sql" and milestone["order"] == 1 and quest["lane"] == "build":
                    seed = unit.get("fixture_packet", {}).get("seed_data", {}).get("exhibits", [])
                    moon_ids = [row[0] for row in seed if len(row) > 2 and row[2] == "moon"]
                    if moon_ids != [1, 4] or "rows 1 and 4" not in " ".join(quest["acceptance_checks"]):
                        errors.append(f"{quest['id']}: SQL seed rows contradict the expected IDs")
                if category(course) == "sql" and milestone["order"] == 1 and quest["lane"] == "stress":
                    seed = unit.get("fixture_packet", {}).get("seed_data", {}).get("exhibits", [])
                    odd_ids = [row[0] for row in seed if len(row) > 2 and row[2] == "odd"]
                    if odd_ids != [1, 3] or "IDs 1 and 3" not in " ".join(quest["acceptance_checks"]):
                        errors.append(f"{quest['id']}: SQL stress seed rows contradict the expected IDs")
                if category(course) == "sql" and milestone["order"] == 1 and quest["lane"] == "remix":
                    seed = unit.get("fixture_packet", {}).get("seed_data", {}).get("exhibits", [])
                    if not seed or len(seed[0]) < 4 or seed[0][3] != 12 or "equals 12" not in " ".join(quest["acceptance_checks"]):
                        errors.append(f"{quest['id']}: SQL remix seed lacks the computed-value oracle")
                if course["id"] == "go" and milestone["order"] == 6:
                    actions = " ".join(unit.get("project_plan", [])).lower()
                    if "cancellation" not in actions or "wait" not in actions:
                        errors.append(f"{quest['id']}: worker quest plan omits cancellation or join behavior")
        if not course["quest_library"]["name"]:
            errors.append(f"{course['id']}: missing library strand")
    if seen_courses != set(THEMES):
        errors.append("course coverage does not match the current theme map")
    if catalog["course_count"] != len(seen_courses) or catalog["quest_count"] != len(quests):
        errors.append("catalog summary counts do not match generated entries")
    scores = [q["completeness_audit"]["score"] for q in quests]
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
        "runtime_validation": "not performed; completeness scores assess authored unit structure and consistency, not runtime correctness or learning outcomes",
        "review_history": [
            {
                "round": 1,
                "outcome": "revise",
                "reviewer": "initial authoring pass",
                "findings": [
                    "The first delivery contained project briefs and acceptance checks, not complete milestone units.",
                    "The requested learning sessions, fixture packets, debugging evidence, checkpoints, and mastery rubrics were missing.",
                ],
                "revision": "Expanded every quest into a three-session optional milestone with original concept notes, starter/fixture packet, test oracles, debug exercise, checkpoint, rubric, mastery gate, and transfer constraints.",
            },
            {
                "round": 2,
                "outcome": "revise",
                "reviewer": "independent sub-agent editorial review of representative tracks and milestones",
                "score": 4.5,
                "threshold": 8.5,
                "findings": [
                    "Some fixture oracles contradicted the seed data, including the SQL room-result IDs.",
                    "Several debug mutations and witness cases did not match the assigned task or course type.",
                    "HTML form and CSS interaction-state starter packets omitted required controls.",
                    "Concurrency lesson steps and checkpoint answers were too generic for the project.",
                    "The prior 10/10 value measured structure and overstated editorial quality.",
                ],
                "revision": "Fixed contradictory fixtures; made debug mutations and witnesses course-aware; supplied matching HTML/CSS controls; authored science and concurrency tracks; aligned questions to their answer keys; renamed the automated score to completeness_audit and separated reviewer scores.",
            },
            {
                "round": 3,
                "outcome": "pass" if not errors and len(quests) == 744 else "revise",
                "reviewer": "automated cross-catalog completeness and consistency audit",
                "score": min(scores, default=0),
                "threshold": 8.5,
                "reviewed_quest_count": len(quests),
                "below_threshold_count": sum(score < 8.5 for score in scores),
                "checks": ["course/milestone links and teaching notes", "three-session sequence and aligned timebox", "fixture oracles", "checkpoint and rubric totals", "debug witness and answer-key agreement", "track-specific starter artifacts", "optional progression and local-only constraints"],
            },
            {"round": 4, "outcome": "pending_independent_editorial_review", "reviewed_quest_count": 0, "threshold": 8.5},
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
