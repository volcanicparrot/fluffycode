"""Optional, executable-contract portfolio projects shared across language tracks."""

PORTFOLIO_PROJECTS = [
    {
        "key": "study-planner",
        "title": "Study planner",
        "brief": "Build a planner that accepts appointments in input order. Each appointment has a unique non-empty id and integer start/end minutes in 0..1440. Intervals are half-open [start,end): adjacent appointments are allowed. Reject duplicate IDs, invalid intervals, and appointments that overlap already accepted appointments. Rejections must not alter accepted appointments. Return accepted IDs and rejection records in input order; overlap conflict IDs use accepted input order.",
        "language_focus": "Use the course's language-specific data abstraction and error/result conventions.",
        "cases": [
            {
                "input": {"appointments": [{"id": "A", "start": 540, "end": 600}, {"id": "B", "start": 600, "end": 660}]},
                "expected": {"accepted_ids": ["A", "B"], "rejected": []},
                "tags": ["normal", "adjacent-boundary"],
            },
            {
                "input": {"appointments": [{"id": "A", "start": 540, "end": 600}, {"id": "B", "start": 600, "end": 660}, {"id": "C", "start": 570, "end": 630}]},
                "expected": {"accepted_ids": ["A", "B"], "rejected": [{"id": "C", "reason": "overlap", "conflicts_with": ["A", "B"]}]},
                "tags": ["overlap", "state-preservation"],
            },
            {
                "input": {"appointments": [{"id": "A", "start": 700, "end": 650}, {"id": "B", "start": 1380, "end": 1440}]},
                "expected": {"accepted_ids": ["B"], "rejected": [{"id": "A", "reason": "invalid_interval", "conflicts_with": []}]},
                "tags": ["invalid", "day-boundary"],
            },
        ],
    },
    {
        "key": "expense-ledger",
        "title": "Offline expense ledger",
        "brief": "Validate a supplied list of expense records. Each record needs a non-empty unique id, non-empty category, and nonnegative integer amount_cents. Reject each invalid record without losing other valid records. Return accepted/rejected IDs in input order and category totals sorted by category; use integer cents throughout.",
        "language_focus": "Use the course's language-specific file/data boundary and validation features; keep parsing separate from totals.",
        "cases": [
            {
                "input": {"entries": [{"id": "A", "category": "food", "amount_cents": 200}, {"id": "B", "category": "food", "amount_cents": 300}, {"id": "C", "category": "books", "amount_cents": 125}]},
                "expected": {"accepted_ids": ["A", "B", "C"], "rejected": [], "category_totals": [["books", 125], ["food", 500]], "total_cents": 625},
                "tags": ["normal", "aggregation", "stable-order"],
            },
            {
                "input": {"entries": []},
                "expected": {"accepted_ids": [], "rejected": [], "category_totals": [], "total_cents": 0},
                "tags": ["empty"],
            },
            {
                "input": {"entries": [{"id": "A", "category": "food", "amount_cents": 200}, {"id": "A", "category": "travel", "amount_cents": 50}, {"id": "B", "category": "food", "amount_cents": -1}]},
                "expected": {"accepted_ids": ["A"], "rejected": [{"id": "A", "reason": "duplicate_id"}, {"id": "B", "reason": "invalid_amount"}], "category_totals": [["food", 200]], "total_cents": 200},
                "tags": ["duplicate", "invalid", "partial-acceptance"],
            },
        ],
    },
    {
        "key": "text-search-index",
        "title": "Text search index",
        "brief": "Index already-tokenized lowercase ASCII terms in documents with unique non-empty IDs. For a query term, return matching documents ordered by descending frequency, then ascending document ID. Include total occurrences and matching-document count. Do not mutate the supplied documents; do not tokenize unrestricted prose.",
        "language_focus": "Use the course's language-specific collection, ordering, and pure-transformation features.",
        "cases": [
            {
                "input": {"documents": [{"id": "A", "tokens": ["code", "learn", "code"]}, {"id": "B", "tokens": ["learn", "code"]}, {"id": "C", "tokens": []}], "query": "code"},
                "expected": {"matches": [{"id": "A", "count": 2}, {"id": "B", "count": 1}], "total_occurrences": 3, "documents_matched": 2},
                "tags": ["normal", "frequency-order"],
            },
            {
                "input": {"documents": [{"id": "A", "tokens": ["code"]}, {"id": "B", "tokens": ["code"]}], "query": "missing"},
                "expected": {"matches": [], "total_occurrences": 0, "documents_matched": 0},
                "tags": ["no-match"],
            },
            {
                "input": {"documents": [{"id": "B", "tokens": ["learn"]}, {"id": "A", "tokens": ["learn"]}], "query": "learn"},
                "expected": {"matches": [{"id": "A", "count": 1}, {"id": "B", "count": 1}], "total_occurrences": 2, "documents_matched": 2},
                "tags": ["tie-break", "input-order-independence"],
            },
        ],
    },
]

# Track-specific portfolios preserve the language's actual capabilities.
TRACK_PORTFOLIOS = {
    "markup": [
        ("resource-site", "Linked resource handbook", "Build three local HTML pages with a shared navigation list, one main/h1 per page, meaningful headings, working relative links, and informative/empty decorative alt text as appropriate.", [("Follow each navigation link using only the keyboard", "Each destination exists; the page title and h1 identify the selected topic."), ("Inspect the document tree", "Every page has a declared language, one main, one h1, and sequential section headings.")]),
        ("accessible-form", "Accessible study preference form", "Build a form with name/email and minutes fields, associated labels, a fieldset/legend for topic choices, required fields, and numeric minutes between 5 and 120. No JavaScript or backend is required.", [("Activate every label and navigate controls with Tab", "Each label focuses its own control; all controls are reachable."), ("Enter invalid email or minutes 4/121", "Native browser constraint validation rejects the values; 5 and 120 are valid.")]),
        ("semantic-report", "Semantic progress report", "Create a local table of day/topic/minutes with caption, column headers, and a separate ordered list of next actions. Explain which markup conveys each relationship.", [("Inspect table relationships", "Caption names the table; th/scope associates every column with a header."), ("Read the page without CSS", "Content order and relationships remain understandable.")]),
    ],
    "style": [
        ("responsive-directory", "Responsive resource directory", "Style supplied semantic HTML containing three cards and a 200-character label. Use intrinsic sizing, border-box, and Grid/Flexbox; preserve DOM reading order.", [("Render at widths 320,768,1280 CSS pixels", "No page overflow or clipped text; cards fit their container."), ("Zoom to 200% and enlarge text", "Content remains available and controls stay usable.")]),
        ("focus-theme", "Keyboard and contrast theme", "Create reusable color/space tokens and normal, hover, focus-visible, and disabled states for supplied links/buttons. Hover must not be the only state signal.", [("Use Tab without a mouse", "Focus is visible on every interactive element."), ("Measure contrast", "Normal text is at least 4.5:1, large text 3:1, and required control boundaries 3:1.")]),
        ("motion-preferences", "Reduced-motion component kit", "Style an accordion fixture using open/closed HTML details states. Keep summaries usable and ensure motion responds to prefers-reduced-motion.", [("Enable prefers-reduced-motion", "Nonessential motion is removed without hiding content."), ("Open/close by keyboard with long content", "Focus stays visible and no fixed height truncates expanded content.")]),
    ],
    "query": [
        ("join-report", "Complete learner report", "PostgreSQL: learners(id PRIMARY KEY,name), sessions(id PRIMARY KEY,learner_id REFERENCES learners,minutes integer CHECK(minutes>0)). Seed learners (1,Ada),(2,Bo), sessions (1,1,20),(2,1,10). Return learner id, name, total_minutes ordered by id, retaining learners with no sessions.", [("Run report on the seed data", [[1,"Ada",30],[2,"Bo",0]]), ("Delete all sessions in a disposable transaction, rerun", [[1,"Ada",0],[2,"Bo",0]])]),
        ("atomic-transfer", "Atomic transfer ledger", "PostgreSQL: accounts(id text PRIMARY KEY,balance_cents integer NOT NULL CHECK(balance_cents>=0)); seed A=500,B=100. Write a transaction transferring 100 A to B. Show rollback if the credit step fails or the transfer would overdraw.", [("Commit valid transfer100", [["A",400],["B",200]]), ("From fresh seed try transfer1000; roll back", [["A",500],["B",100]])]),
        ("null-summary", "Missing-data audit", "PostgreSQL: readings(id PRIMARY KEY,topic text,minutes integer NULL); seed (1,python,20),(2,python,10),(3,sql,NULL). Query topic,row_count,known_minutes,missing_count ordered by topic. Known minutes use COALESCE; missing_count remains distinct.", [("Run summary on seed", [["python",2,30,0],["sql",1,0,1]]), ("Use empty relation", [])]),
    ],
    "hardware-description": [
        ("counter", "Reset-priority counter", "Verilog-2001 module counter(input clk,reset,enable, output reg [3:0] count). On rising edge reset sets0; else enable increments modulo16; else hold. Use synchronous reset and nonblocking assignment.", [("reset; three enabled edges; one disabled edge", [0,1,2,3,3]), ("count15 then reset=1,enable=1", [0])]),
        ("alu", "Four-bit combinational ALU", "Verilog-2001: a,b are unsigned4-bit inputs; op2-bit:00 passes a,01 passes b,10 AND,11 XOR. Output4-bit. Assign output on all paths; no latch.", [("a=10,b=12; op00,01,10,11", [10,12,8,6]), ("a=0,b=15; op00,01,10,11", [0,15,0,15])]),
        ("saturating-counter", "Saturating event counter", "Verilog-2001 rising-edge module with synchronous reset and enable; unsigned3-bit count. Reset wins. Increment to7 then hold at7 rather than wrapping. Disabled edges preserve count.", [("reset then9 enabled edges", [0,1,2,3,4,5,6,7,7,7]), ("count3 then disabled edge", [3])]),
    ],
    "assembly": [
        ("array-min", "Bounded word minimum", "Use the course's named ISA and procedure convention. Read exactly length 32-bit signed words from a word-aligned base; return a has_value flag and minimum. Empty length must not load memory. Preserve callee-owned state; document byte addresses.", [("words[7,-2,4], length3 followed by sentinel", {"has_value":True,"minimum":-2}), ("length0", {"has_value":False})]),
        ("array-count", "Bounded positive count", "Use aligned 32-bit signed words and explicit length. Count strictly positive values using a terminating bounded loop. Preserve sentinel, callee-saved registers, and stack state.", [("words[-1,0,2,3],length4", 2), ("length0", 0)]),
        ("two-calls", "Procedure isolation lab", "Call the course's array-sum procedure twice on independent aligned word arrays. Record argument/result locations, return address, preserved registers, stack balance and exact load addresses.", [("first[2,4,6], then[]", [12,0]), ("first[], then[5]", [0,5])]),
    ],
}

# Make exact rejection output an authored contract rather than an evaluator guess.
PORTFOLIO_PROJECTS[0]["brief"] += " Inputs are arrays of objects with string IDs and JSON numeric times. Validation priority is invalid_id (missing/non-string/empty id), duplicate_id (an already accepted id), invalid_interval (non-integer/boolean/out-of-range time or end<=start), then overlap. Rejected IDs are echoed as supplied, or null when missing; all non-overlap rejections use conflicts_with:[]. Only accepted records reserve their IDs."
PORTFOLIO_PROJECTS[0]["cases"] += [
    {"input":{"appointments":[]},"expected":{"accepted_ids":[],"rejected":[]},"tags":["empty"]},
    {"input":{"appointments":[{"id":"A","start":0,"end":1},{"id":"A","start":2,"end":3},{"id":"","start":2,"end":3},{"id":"B","start":True,"end":3}]},"expected":{"accepted_ids":["A"],"rejected":[{"id":"A","reason":"duplicate_id","conflicts_with":[]},{"id":"","reason":"invalid_id","conflicts_with":[]},{"id":"B","reason":"invalid_interval","conflicts_with":[]}]},"tags":["duplicate","invalid-id","boolean-time"]},
    {"input":{"appointments":[{"id":"A","start":-1,"end":2},{"id":"A","start":0,"end":1440}]},"expected":{"accepted_ids":["A"],"rejected":[{"id":"A","reason":"invalid_interval","conflicts_with":[]}]},"tags":["range","rejected-id-reuse"]},
]
PORTFOLIO_PROJECTS[1]["brief"] += " Validate in this order: invalid_id (missing/non-string/empty), duplicate_id (already accepted ID), invalid_category (missing/non-string/empty), invalid_amount (missing/non-integer/boolean/negative). Echo a rejected record's id as supplied, or null if missing. Only accepted records reserve IDs. Amounts are bounded0..1000000 and there are at most100 records; no string-to-number coercion."
PORTFOLIO_PROJECTS[1]["cases"] += [
    {"input":{"entries":[{"id":"A","category":"","amount_cents":0},{"id":"A","category":"food","amount_cents":0},{"id":"B","category":"food","amount_cents":True}]},"expected":{"accepted_ids":["A"],"rejected":[{"id":"A","reason":"invalid_category"},{"id":"B","reason":"invalid_amount"}],"category_totals":[["food",0]],"total_cents":0},"tags":["category","boolean-amount","rejected-id-reuse"]},
    {"input":{"entries":[{"category":"food","amount_cents":1},{"id":"","category":"food","amount_cents":1}]},"expected":{"accepted_ids":[],"rejected":[{"id":None,"reason":"invalid_id"},{"id":"","reason":"invalid_id"}],"category_totals":[],"total_cents":0},"tags":["missing-id","empty-id"]},
]


def runner_contract(language_kind: str, language_id: str, toolchain_target: str) -> dict:
    if language_kind == "markup" or language_kind == "style":
        protocol = "browser_fixture_v1"
        invocation = "Serve only the supplied local fixture in an isolated headless browser; assert DOM/accessibility properties, not pixel identity."
    elif language_kind == "query":
        protocol = "sql_fixture_v1"
        invocation = "Load a fresh disposable database per case, execute the learner query/transaction, and compare declared row/state results."
    elif language_kind == "hardware-description":
        protocol = "hdl_trace_v1"
        invocation = "Compile a declared testbench and compare simulator signal traces at specified clock edges."
    elif language_id == "beta-assembly":
        protocol = "beta_simulator_v1"
        invocation = "Assemble and run in the named educational Beta simulator; compare register/memory trace without host OS access."
    elif language_kind == "assembly":
        protocol = "assembly_emulator_v1"
        invocation = "Assemble/run under an architecture-pinned emulator with bounded memory and the declared ABI."
    elif language_kind == "shell":
        protocol = "jsonl_cli_v1"
        invocation = "Run in a disposable no-network shell fixture and compare JSON-lines output; restrict paths to the fixture directory."
    else:
        protocol = "json_function_v1"
        invocation = "Call the learner's solve(input) entry point once per case in a fresh isolated process and compare its JSON value."
    return {
        "protocol": protocol,
        "invocation": invocation,
        "runtime": toolchain_target,
        "network": "disabled",
        "filesystem": "read-only source plus fresh per-case temporary fixture",
        "limits": {"wall_ms": 3000, "memory_mb": 128, "process_count": 32, "output_bytes": 65536},
    }


def build_portfolio_projects(language_id: str, language_kind: str, toolchain_target: str, profile: tuple) -> list[dict]:
    if language_kind in TRACK_PORTFOLIOS:
        return [
            {"id": f"{language_id}-portfolio-{key}", "title": title, "brief": brief, "language_focus": profile[8], "toolchain_target": toolchain_target,
             "acceptance_cases": [{"scenario": scenario, "expected": expected, "oracle_kind": "manual_track_fixture"} for scenario, expected in cases],
             "runner_contract": runner_contract(language_kind,language_id,toolchain_target),
             "evaluation_status": "track_contract_written; fixture_adapter_required", "deliverables": ["Source and local fixtures", "Normal and boundary observations", "One unseen change explained"],
             "critical_constraints": ["Use only supplied local disposable fixtures."],
             "rubric": [{"criterion":"Observable requirements","points":60},{"criterion":"Boundary/rejection checks","points":20},{"criterion":"Independent explanation","points":20}]}
            for key,title,brief,cases in TRACK_PORTFOLIOS[language_kind]
        ]
    projects = []
    for template in PORTFOLIO_PROJECTS:
        projects.append({
            "id": f"{language_id}-portfolio-{template['key']}",
            "title": template["title"],
            "brief": template["brief"],
            "language_focus": template["language_focus"],
            "toolchain_target": toolchain_target,
            "acceptance_cases": [{**case, "oracle_kind": "json_value"} for case in template["cases"]],
            "runner_contract": runner_contract(language_kind, language_id, toolchain_target),
            "preserves_input": template["key"] == "text-search-index",
            "deliverables": ["Source written from a blank file", "A short explanation of one design decision", "A prediction for every published case", "One new learner-authored case and its expected result"],
            "critical_constraints": ["Use no network, credentials, paid services, or production data.", "Preserve accepted state when an operation rejects input.", f"Apply the language-specific focus: {profile[8]}"],
            "rubric": [
                {"criterion": "Required observable behavior", "points": 40},
                {"criterion": "Boundary and invalid input behavior", "points": 20},
                {"criterion": "Language-specific constructs and decomposition", "points": 15},
                {"criterion": "Independent prediction and regression case", "points": 15},
                {"criterion": "Explainability and reproducibility", "points": 10},
            ],
            "evaluation_status": "machine_oracle_defined; sandbox_provider_required; explanation_review_required",
        })
    return projects
