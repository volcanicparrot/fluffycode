"""Original reasoning practice and track-aware assessment contracts."""

from copy import deepcopy


REASONING = [
    [
        ("Reassignment", "price = 120; count = 3; total = price * count; count = 4; report total", 360, "total stores the earlier calculation; changing count does not recalculate total."),
        ("Operator precedence", "report 2 + 3 * 4", 14, "Multiplication is evaluated before addition."),
        ("Exact cents", "subtotal = 199 * 4; fee = 100; report subtotal + fee", 896, "Use integer cents and add the fee once."),
    ],
    [
        ("Boundary branch", "age = 12; if age < 12 return 200; else if age < 65 return 500; else return 300", 500, "The first comparison is false at exactly 12."),
        ("Empty repetition", "total = 0; for each item in [] add item to total; report total", 0, "An empty sequence executes the loop body zero times."),
        ("Loop trace", "n = 4; total = 0; while n > 0: total = total + n; n = n - 1; report total", 10, "The body adds 4, 3, 2, and 1 exactly once."),
    ],
    [
        ("Return and caller", "define double(x): return x * 2; a = 5; result = double(a); report [a, result]", [5, 10], "The returned number is separate from the caller's original number."),
        ("Composition", "define increment(x): return x + 1; report increment(increment(3))", 5, "Evaluate the inner call before passing its value to the outer call."),
        ("Local scope", "x = 8; define local(): x = 2; return x; report [local(), x] (local binding is independent)", [2, 8], "A local binding does not rebind the declared outer binding."),
    ],
    [
        ("Duplicate counting", "count each token in [a, b, a, a]; report sorted [token,count] records", [["a", 3], ["b", 1]], "Every occurrence increments its token's count."),
        ("Search termination", "Find the first index of x in [a, x, x]; indices start at 0; report the index", 1, "The first match terminates this search."),
        ("No aliasing assumption", "a = [1,2]; b = an independent copy of a; append 3 to b; report [a,b]", [[1, 2], [1, 2, 3]], "The stated copy contract makes b independent; language copying APIs differ."),
    ],
    [
        ("Rejected transition", "state = available; borrow changes available to borrowed; a second borrow rejects unchanged; report state", "borrowed", "Rejection preserves the accepted state."),
        ("Unique identity", "accepted IDs = [A]; attempt to add A rejects; then add B; report accepted IDs", ["A", "B"], "Rejecting a duplicate does not remove the original."),
        ("Validation order", "balance = 500; withdraw 600 only if balance >= 600; reject otherwise; report balance", 500, "Validate before mutation, or roll back the entire operation."),
    ],
    [
        ("Parsing is not coercion", "An integer parser accepts optional '-' followed by one or more ASCII digits; classify ['12','12x','-3',''] as valid booleans", [True, False, True, False], "Partial numbers and empty strings do not satisfy the complete grammar."),
        ("Atomic input", "accepted = [A]; import batch [B, invalid C] with all-or-nothing policy; report accepted", ["A"], "The declared atomic policy rejects the whole batch."),
        ("Partial input", "accepted = [A]; import batch [B, invalid C] with per-record policy; report accepted", ["A", "B"], "Per-record acceptance is distinct from atomic batches."),
    ],
    [
        ("Find a counterexample", "Spec: age < 12 gets 200; mutant: age <= 12 gets 200. Choose the smallest counterexample from [11,12,13]", 12, "Only 12 distinguishes < from <= at this boundary."),
        ("Regression witness", "Spec: sum([])=0; mutant initializes total=1. Predict mutant outputs for [] and [2,3]", [1, 6], "A wrong initial value shifts every sum, including the empty case."),
        ("Property reasoning", "A pure token counter sees [a,b,a]. Append b; report [new total, new unique count]", [4, 2], "Adding a previously seen token increases total but not unique count."),
    ],
    [
        ("Decompose an unseen rule", "Booking A=[540,600), B=[600,660), C=[570,630). Report which pairs overlap: [AB,AC,BC]", [False, True, True], "Half-open overlap is a.start < b.end and b.start < a.end."),
        ("Deterministic tie", "Sort records [(B,2),(A,2),(C,3)] by descending score then ascending ID; report IDs", ["C", "A", "B"], "The explicit secondary key resolves equal scores."),
        ("Conservation", "A=500, B=100; atomically move 100 from A to B; report [A,B,A+B]", [400, 200, 600], "A transfer changes distribution while preserving the total."),
    ],
]

KIND_FAULTS = {
    "markup": ("label-reference", "Change a label's for attribute to an ID that does not exist.", "Activate the label for the email input.", "The email input receives focus.", "No associated input receives focus."),
    "style": ("fixed-height-clipping", "Give a text card height:20px and overflow:hidden.", "Render the card with a 200-character label at 320px width.", "All text remains available without clipping.", "Text is clipped."),
    "query": ("null-equality", "Replace IS NULL with = NULL in a missing-value query.", "Query a table containing exactly one row with a NULL value.", "The missing-value row is selected.", "No row is selected because NULL comparison is unknown."),
    "hardware-description": ("reset-priority", "Check enable before reset in the counter's clocked block.", "Assert reset=1 and enable=1 on a rising edge when count=3.", "count becomes 0.", "count becomes 4."),
    "assembly": ("word-stride", "Advance a 32-bit word-array pointer by one byte instead of four.", "Trace loads of the words [2,4,6] from word-aligned addresses.", "Three word-aligned loads produce sum 12.", "The second address is misaligned and violates the memory contract."),
}

EARLY_FAULTS = {
    "markup": [
        ("document-language","Remove the lang attribute from html.","Inspect the root of the study page.","html declares lang=en.","The document language is unspecified."),
        ("relative-link","Change one local link destination to missing.html.","Follow that resource link.","The expected local resource opens.","The local destination does not exist."),
        ("table-headers","Replace the minutes column th with td.","Inspect the study-report header row.","Every data column has its associated header.","The minutes column has no semantic header."),
    ],
    "style": [
        ("source-order","The contract requires blue paragraphs. Append p{color:red} after p{color:blue} with equal origin/layer/specificity.","Compute the color, then repair the unintended override.","The final winning declaration makes the paragraph blue.","The seeded later red rule wins, violating the blue contract."),
        KIND_FAULTS["style"],
        ("fixed-grid","Use three fixed300px columns at a320px viewport.","Render the three-card directory at320px.","Cards fit without page overflow.","The fixed columns overflow the page."),
    ],
    "query": [
        ("topic-filter","In the study-session report, filter topic='sql' instead of topic='python'.","Seed sessions(1,python,20),(2,sql,30),(3,python,10), then run the report.","Selected IDs are1,3 and total minutes30.","Selected ID is2; the coincidentally equal total30 hides the wrong rows."),
        ("null-count","Use COUNT(minutes) as row_count instead of COUNT(*).","Group rows [30,NULL] for sql.","row_count is2; known-value count is1.","Reported row_count is1."),
        ("inner-join","Replace LEFT JOIN with INNER JOIN in the all-learners report.","Seed Ada with sessions and Bo with none.","Ada and Bo both appear; Bo has total0.","Bo disappears."),
    ],
    "hardware-description": [
        ("xor-vs-and","Implement XOR output using a AND b.","Set a=1,b=0.","XOR output is1.","The AND mutant outputs0."),
        ("sum-width","Store a four-bit15 plus1 in only four output bits.","Inspect the required five-bit full sum.","Full sum is10000 binary.","The four-bit mutant loses carry and produces0000."),
        ("decoder-path","Omit the op11 assignment without a default in a combinational decoder.","Change op from00 to11 with a=10,b=12.","Output changes to6 (XOR).","Output can retain10; a latch/incomplete assignment appears."),
    ],
    "assembly": [
        ("zero-register","Store the desired arithmetic result in Beta R31.","Read R31 after adding2 and3 into it.","R31 still reads0; put the wanted5 in a writable result register.","Expecting5 from R31 mistakes the zero register for storage."),
        ("loop-boundary","Execute one extra loop body after summing1 through4.","Trace the first counter value after the intended fourth term.","The loop terminates with sum10.","The extra term5 makes sum15."),
        KIND_FAULTS["assembly"],
    ],
}

LATER_FAULTS = {
    'markup': [
        ('minutes-constraint','Remove min=5 and max=120 from the numeric minutes field.','Submit minutes4 and121.','Both values are rejected by native constraints.','The out-of-range values are accepted.'),
        KIND_FAULTS['markup'],
        ('asset-path','Change a local image source to a non-existent path.','Load the linked collection offline.','The informative image loads from its relative local path.','The image is broken.'),
        ('duplicate-id','Give the email and name inputs the same id.','Validate IDs and activate each field label.','IDs are unique and each label identifies one control.','The label association is ambiguous.'),
        ('page-title','Copy the first page title unchanged into all three final pages.','Open the resource and contact pages.','Each browser title identifies its own page.','Both pages announce the unrelated first title.'),
    ],
    'style': [
        ('hidden-focus','Remove outline without an equivalent focus-visible indicator.','Tab to the component link.','Keyboard focus has a visible indicator.','Focus location cannot be seen.'),
        ('token-bypass','Hard-code one card border color instead of using the documented --border token.','Change --border in the root theme.','Every intended card border updates consistently.','The hard-coded card keeps its old color.'),
        ('reduced-motion','Keep a nonessential infinite animation active in prefers-reduced-motion:reduce.','Enable reduced motion.','Nonessential animation stops while content remains available.','The animation continues.'),
        KIND_FAULTS['style'],
        ('mobile-overflow','Give the final dashboard min-width:900px.','Use a320px-wide viewport.','Dashboard content reflows without horizontal page scrolling.','The dashboard overflows the viewport.'),
    ],
    'query': [
        ('missing-check','Remove CHECK(minutes>0) from the session schema.','Insert a row with minutes=-1.','The write is rejected; accepted rows are unchanged.','The invalid row is stored.'),
        ('missing-unique','Remove the unique constraint on the declared identifier.','Insert the same identifier twice.','The second write is rejected.','Two accepted rows share the supposedly unique identifier.'),
        ('missing-rollback','Inside one transaction, debit A by100, then credit missing account C with an UPDATE that succeeds but affects zero rows. Ignore the affected-row count and COMMIT. No SQL statement raises an ERROR.','Seed only A500,B100; attempt A-to-C transfer100 and inspect the credit UPDATE row count0.','Detect the zero-row credit and explicitly ROLLBACK; balances remain A500,B100. A PostgreSQL statement ERROR instead aborts the transaction, so COMMIT cannot preserve that debit.','The unchecked zero-row UPDATE leaves the transaction valid; COMMIT persists A400,B100, losing100 from the total.'),
        ('weakened-regression','Change an expected rejected-write test to accept the invalid row.','Run the known invalid-quantity fixture.','The regression still requires rejection and unchanged state.','The weakened test hides a bad write.'),
        ('report-join','Use INNER JOIN where the final report must include available books with no borrower.','Seed available bookA and borrowed bookB.','Both books appear in the report.','BookA is omitted.'),
    ],
    'hardware-description': [
        KIND_FAULTS['hardware-description'],
        ('missing-next-state','Omit the YELLOW-to-RED transition from the traffic controller.','Advance through the documented yellow duration.','The next state is RED with only red output asserted.','The controller remains in YELLOW or an old state.'),
        ('enable-ignored','Increment the counter even when enable=0.','Start count3 then apply a disabled rising edge.','Count remains3.','Count changes to4.'),
        ('counter-wrap','Saturate the four-bit modular counter at15.','Start count15 and apply one enabled rising edge.','The modular count wraps to0.','The mutant remains15.'),
        ('fsm-reset-state','Reset the traffic controller to GREEN rather than RED.','Assert reset on a rising edge.','RED is active and no green output is asserted.','The reset state is GREEN.'),
    ],
    'assembly': [
        ('callee-clobber','Overwrite a register documented as callee-preserved without restoring it.','Set that register to99 before the two-call exercise.','The caller reads99 after each return.','The caller observes the temporary computation value.'),
        ('macro-address','Expand a macro with a one-byte pointer step instead of a four-byte word step.','Trace array words2,4,6.','The expanded loads use aligned addresses base,base+4,base+8.','The expansion reads a misaligned second address.'),
        ('return-address','Overwrite the saved return address before returning.','Trace the call and first instruction after the return.','Control resumes at the documented caller continuation.','Control transfers to an incorrect address.'),
        ('sentinel-load','Use index<=length instead of index<length for the array loop.','Put sentinel99 after three words2,4,6.','Exactly3 loads produce12; sentinel is untouched.','A fourth load includes99 and produces111.'),
        ('capstone-count','Pass length4 for the required five-word capstone fixture.','Trace words2,4,6,8,10.','Sum30,count5.','The mutant reports sum20,count4.'),
    ],
}


def search_tradeoff_lab():
    return {
        'id': 'search-tradeoff',
        'title': 'Linear search, sorted search and honest cost accounting',
        'required': True,
        'contract': 'Implement linear membership on an arbitrary integer sequence, and binary membership on an ascending, strictly increasing sequence. Return a boolean and preserve the input. Sequences have 0–64 integers in 0–1000000; targets are integers in -1–1000001. Sortedness is a stated precondition of binary search, not a hidden rejection requirement.',
        'explanation': 'Linear search checks successive elements and needs no ordering. Binary search compares the midpoint and discards the half that cannot contain the target; the interval shrinks each time. Its sorted-input precondition is essential. A single unsorted lookup may favor linear search because sorting has a cost. For many lookups, compare sorting once plus all binary searches with repeated linear scans. Worst-case comparison counts grow as O(n) versus O(log n); comparison sorting usually adds O(n log n). Fast midpoint access requires a random-access representation; linked-list indexing can erase the time advantage. With unsigned indices, handle empty input before subtracting one or use half-open bounds. These growth rates do not promise wall-clock speed on tiny arrays.',
        'pseudocode': 'low = 0; high = length(values) - 1\nwhile low <= high:\n    middle = floor((low + high) / 2)\n    if values[middle] == target: return true\n    if values[middle] < target: low = middle + 1\n    else: high = middle - 1\nreturn false',
        'worked_example': 'Find 6 in [8,3,6,1]: linear search inspects 8,3,6. Sort an independent copy to [1,3,6,8]; binary search inspects 3,6 using the lower midpoint. The two binary probes exclude sorting cost. Never binary-search the unsorted original or mutate it to conceal preprocessing.',
        'cases': [
            {'input':{'values':[],'target':6},'expected':False,'expected_binary_probes':[]},
            {'input':{'values':[1,3,6,8],'target':6},'expected':True,'expected_binary_probes':[3,6]},
            {'input':{'values':[1,3,6,8],'target':2},'expected':False,'expected_binary_probes':[3,1]},
            {'input':{'values':[1,3,6,8],'target':1},'expected':True,'expected_binary_probes':[3,1]},
            {'input':{'values':[1,3,6,8],'target':8},'expected':True,'expected_binary_probes':[3,6,8]},
            {'input':{'values':[1,3,6,8],'target':9},'expected':False,'expected_binary_probes':[3,6,8]},
        ],
        'debug_task': 'Replace low=middle+1 with low=middle. Trace values=[1,3], target=3: middle stays0, so the loop fails to shrink. Restore the strict progress step; rerun empty, absent and both endpoint cases. Use a bounded trace or sandbox timeout instead of an uncontrolled infinite loop.',
        'completion': 'Predict every boolean and midpoint trace, implement both searches, demonstrate the non-shrinking mutant, and justify a strategy for one lookup versus 100 lookups. Probe traces assess this supplied algorithm; accept other correct membership algorithms without requiring identical internal traces. Runtime automation for this lab is not yet enabled.',
    }


def refine_course(course):
    kind = course["language_kind"]
    for unit in course["milestones"]:
        n = unit["order"]
        if n == 4 and kind in ('programming','shell'):
            unit['algorithm_lab'] = {'id':unit['id']+'-search-tradeoff','contract_id':'search-tradeoff','required':True,'guide_path':'ALGORITHM-LABS.md','data_path':'data/algorithm-labs.json'}
        unit["reasoning_practice"] = [
            {"id": f"{unit['id']}-predict-{i:02d}", "title": title, "notation": "language-neutral pseudocode; not executable source", "prompt": prompt, "expected": expected, "explanation": explanation, "evaluation": "json_value_exact"}
            for i, (title, prompt, expected, explanation) in enumerate(REASONING[n - 1], 1)
        ] if kind in ("programming", "shell") else []

        # Syntax practice belongs to early language constructs. Later sessions require design evidence.
        first = unit["lessons"][0]
        if n >= 5:
            first["practice"]["kind"] = "design_prediction"
            first["practice"]["prompt"] = f"Before coding {unit['project']['title']}, write its accepted input/state contract, predict one normal and one rejected case, and identify the language feature used to represent the invariant."
            first["instruction"] = first["practice"]["prompt"] + " Read the assigned explanation and connect each requirement to an observable check."
            first['objective']=f"State and predict the observable requirements of {unit['project']['title']} before implementation."
            first['retrieval']={'question':'Which project invariant must hold before and after this operation, and which case demonstrates it?','expected_answer':'Name a requirement from this project brief, its preconditions, and the corresponding normal/rejected observation; do not invent a new rule.'}
            first['completion']='Submit the stated invariant and predictions before coding; explain the observed result after running or manually inspecting its cases.'
        if kind in KIND_FAULTS:
            key, mutation, witness, expected, mutant = EARLY_FAULTS[kind][n-1] if n<=3 else LATER_FAULTS[kind][n-4]
            # These are explicit track exercises, separate from projects that may use other concepts.
            fault = {"kind": key, "mutation": mutation, "witness": witness, "expected": expected, "mutant_result": mutant, "evaluation": "manual_track_exercise; requires appropriate fixture"}
            debug = unit["lessons"][2]
            debug["debug_fault"] = fault
            debug["practice"]["prompt"] = f"Track regression exercise: {mutation} Witness: {witness} Predict the wrong result, then repair the declared defect."
            debug["practice"]["cases"] = [{"id": f"{debug['id']}-case-01", "scenario": witness, "expected": expected, "mutant_result": mutant, "method": "manual reproducible track fixture"}]
            debug["instruction"] = debug["practice"]["prompt"]
            debug['objective']='Demonstrate a known track-specific fault with its explicit witness and explain a minimal repair.'
            debug['retrieval']={'question':f"Why does the named {key} defect violate its contract?",'expected_answer':f"Expected: {expected} Seeded faulty behavior: {mutant}"}
            unit["checkpoint"][3].update(question=f"Seed this fault: {mutation} Explain what the witness demonstrates: {witness}", answer=f"Correct: {expected} Mutant: {mutant}")

        if kind in ('markup','style','query','hardware-description','assembly') and n>=5:
            concepts={
                'markup':('Semantic document invariants','Accessible relationships and navigation','Local document validation'),
                'style':('Layout and cascade requirements','Reflow, focus and state visibility','Browser fixture comparison'),
                'query':('Relational schema invariants','Row cardinality and missing-value policy','Constraint and transaction evidence'),
                'hardware-description':('Ports, widths and state encoding','Clock/reset invariants','Timed trace and simulator evidence'),
                'assembly':('Register and memory layout','Bounds and calling convention','Instruction trace and preservation evidence'),
            }[kind]
            unit['skills']=list(concepts) if n<8 else ['State the domain contract','Build an independent deliverable','Explain and verify an unseen change']
            for lesson,title in zip(unit['lessons'],unit['skills']):
                lesson['title']=title
            unit['lessons'][1]['retrieval']={'question':'Which observable native-domain requirement is implemented here, and how does this track express it?','expected_answer':unit['teaching_note']}
            unit['checkpoint'][0].update(question='Name a native-domain requirement from this project, the relevant language construct, and its witness.',answer=unit['teaching_note'])

    course["competency_map"] = [
        {"id": f"{course['id']}-competency-{unit['order']:02d}", "milestone_id": unit["id"], "skills": unit["skills"], "syntax_or_domain_note": unit["teaching_note"], "required_evidence": [unit["lessons"][0]["id"], unit["lessons"][1]["id"], unit["lessons"][2]["id"], unit["project"]["id"]], "transfer_requirement": "Explain and implement an unseen change without a generated solution.", "retention_days": [1, 3, 7, 14, 30]}
        for unit in course["milestones"]
    ]
    for unit, competency in zip(course['milestones'],course['competency_map']):
        if unit.get('algorithm_lab'):
            competency['required_evidence'].append(unit['algorithm_lab']['id'])
    return course
