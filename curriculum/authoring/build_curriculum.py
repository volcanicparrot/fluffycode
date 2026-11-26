"""Build linked-reading curriculum documents/data. Standard library only; no app runtime."""
import hashlib
import json
from pathlib import Path
from course_specs import PROFILES, SPECIAL
from enrich_content import enrich, ORIGINAL_FOUNDATIONS
from portfolio_specs import build_portfolio_projects
from interactive_specs import refine_course, search_tradeoff_lab
from assessment_specs import build_task_bank, TASKS
from syntax_specs import syntax_reference

ROOT = Path(__file__).resolve().parents[1]

def save(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')

def text(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(value, encoding='utf-8')

ALIASES = {'c++':'cpp','c#':'csharp','c sharp':'csharp','shell':'bash','shell scripting':'bash','wolfram language':'mathematica','mathematica':'mathematica','x86-64 assembly':'assembly','assembly':'assembly','html/css':'html'}
def language_id(value):
    v = value.strip().lower()
    return ALIASES.get(v, v)

EXAMPLES = {
'python': 'price_cents = 750\nquantity = 3\ntotal_cents = price_cents * quantity\nprint(total_cents)',
'javascript': 'const priceCents = 750;\nconst quantity = 3;\nconsole.log(priceCents * quantity);',
'typescript': 'const priceCents: number = 750;\nconst quantity: number = 3;\nconsole.log(priceCents * quantity);',
'c': '#include <stdio.h>\nint main(void) {\n    int price_cents = 750, quantity = 3;\n    printf("%d\\n", price_cents * quantity);\n    return 0;\n}',
'cpp': '#include <iostream>\nint main() {\n    const int price_cents = 750;\n    const int quantity = 3;\n    std::cout << price_cents * quantity << "\\n";\n}',
'java': 'class Receipt {\n    public static void main(String[] args) {\n        int priceCents = 750, quantity = 3;\n        System.out.println(priceCents * quantity);\n    }\n}',
'csharp': 'int priceCents = 750;\nint quantity = 3;\nSystem.Console.WriteLine(priceCents * quantity);',
'go': 'package main\nimport "fmt"\nfunc main() {\n    priceCents, quantity := 750, 3\n    fmt.Println(priceCents * quantity)\n}',
'rust': 'fn main() {\n    let price_cents: i32 = 750;\n    let quantity: i32 = 3;\n    println!("{}", price_cents * quantity);\n}',
'php': '<?php\ndeclare(strict_types=1);\n$priceCents = 750;\n$quantity = 3;\necho $priceCents * $quantity, PHP_EOL;',
'ruby': 'price_cents = 750\nquantity = 3\nputs price_cents * quantity',
'kotlin': 'fun main() {\n    val priceCents = 750\n    val quantity = 3\n    println(priceCents * quantity)\n}',
'swift': 'let priceCents = 750\nlet quantity = 3\nprint(priceCents * quantity)',
'dart': 'void main() {\n  final priceCents = 750;\n  final quantity = 3;\n  print(priceCents * quantity);\n}',
'lua': 'local price_cents = 750\nlocal quantity = 3\nprint(price_cents * quantity)',
'perl': 'use strict;\nuse warnings;\nmy $price_cents = 750;\nmy $quantity = 3;\nprint $price_cents * $quantity, "\\n";',
'scala': '@main def receipt(): Unit =\n  val priceCents = 750\n  val quantity = 3\n  println(priceCents * quantity)',
'elixir': 'price_cents = 750\nquantity = 3\nIO.puts(price_cents * quantity)',
'erlang': '-module(receipt).\n-export([main/0]).\nmain() ->\n    PriceCents = 750,\n    Quantity = 3,\n    io:format("~p~n", [PriceCents * Quantity]).',
'bash': '#!/usr/bin/env bash\nprice_cents=750\nquantity=3\nprintf "%s\\n" "$((price_cents * quantity))"',
'r': 'price_cents <- 750\nquantity <- 3\nprint(price_cents * quantity)',
'matlab': 'price_cents = 750;\nquantity = 3;\ndisp(price_cents * quantity);',
'julia': 'price_cents = 750\nquantity = 3\nprintln(price_cents * quantity)',
'fortran': 'program receipt\n  implicit none\n  integer :: price_cents = 750, quantity = 3\n  print *, price_cents * quantity\nend program receipt',
'scheme': '(define price-cents 750)\n(define quantity 3)\n(display (* price-cents quantity))\n(newline)',
'haskell': 'main :: IO ()\nmain = do\n  let priceCents = 750 :: Integer\n      quantity = 3 :: Integer\n  print (priceCents * quantity)',
'ocaml': 'let price_cents = 750\nlet quantity = 3\nlet () = Printf.printf "%d\\n" (price_cents * quantity)',
'html': '<!doctype html>\n<html lang="en">\n<head><meta charset="utf-8"><title>Study log</title></head>\n<body><main><h1>Study log</h1><p>First session: 20 minutes.</p></main></body>\n</html>',
'css': '/* Apply to the supplied semantic HTML fixture. */\n* { box-sizing: border-box; }\nmain { max-width: 60rem; margin-inline: auto; padding: 1rem; }\na:focus-visible { outline: 3px solid currentColor; outline-offset: 3px; }',
'sql': 'SELECT 750 * 3 AS total_cents;',
'solidity': '// SPDX-License-Identifier: UNLICENSED\npragma solidity ^0.8.20;\ncontract Receipt {\n    function totalCents() external pure returns (uint256) {\n        return 750 * 3;\n    }\n}',
}

# Concrete, hand-checkable behavioral contracts, not unimplemented “hidden tests.”
BASE = [
 dict(title='First program and values', skills=['Running source and reading errors','Values, types and arithmetic','Named values and formatted output'], reading='installation/run instructions, variables, types and operators', project='Receipt calculator', brief='Build a receipt from named price_cents and quantity values. Print a labeled subtotal and a total with a fixed 100-cent fee. Accept only nonnegative integer quantities; use literal fixtures before input parsing is taught.', drill='Calculate subtotal_cents = price_cents * quantity for the three supplied cases. Change only the values, not the arithmetic expression.', cases=[{'input':{'price_cents':750,'quantity':3},'expected':2250},{'input':{'price_cents':750,'quantity':0},'expected':0},{'input':{'price_cents':1000,'quantity':3},'expected':3000}], project_cases=[{'input':{'price_cents':750,'quantity':3},'expected':{'subtotal_cents':2250,'total_cents':2350}},{'input':{'price_cents':750,'quantity':0},'expected':{'subtotal_cents':0,'total_cents':100}},{'input':{'price_cents':750,'quantity':-1},'expected':'reject invalid quantity before calculation'}], q='Why keep this exercise in integer cents rather than round floating-point money after every operation?', answer='The contract uses whole cents. Integer arithmetic preserves the exact subtotal; decimal display can be handled separately.'),
 dict(title='Decisions and repeated work', skills=['Comparisons and truth values','Exclusive branches and boundary values','Bounded loops or recursive repetition'], reading='conditionals, comparisons, loops/iteration or recursive procedures', project='Fare desk', brief='For integer age 0–120, charge 200 cents below 12, 500 cents from 12 through 64, and 300 cents from 65 onward. Reject other ages. Produce one fare per traveler and the total for a list, including the empty list. Use explicit branches and bounded repetition.', drill='Implement the single-traveler fare rule before processing a list.', cases=[{'input':11,'expected':200},{'input':12,'expected':500},{'input':65,'expected':300},{'input':-1,'expected':'invalid age'}], project_cases=[{'input':[11,12,65],'expected':{'fares':[200,500,300],'total_cents':1000}},{'input':[],'expected':{'fares':[],'total_cents':0}},{'input':[121],'expected':'invalid age'}], q='Why test ages 11, 12, 64 and 65 rather than only age 30?', answer='They lie on either side of the category boundaries and reveal misplaced comparisons or overlapping branches.'),
 dict(title='Functions and contracts', skills=['Parameters versus arguments','Return values and local scope','Decomposition and repeatable checks'], reading='functions/procedures, scope, parameters and return values', project='Temperature toolkit', brief='Create c_to_f and f_to_c operations that return numbers without printing. Add a separate presentation layer for a list of Celsius readings. Numeric input is supplied as literals; parsing comes later. Compare floating-point results with absolute tolerance 0.000001.', drill='Implement c_to_f(c) = c * 9 / 5 + 32. Choose numeric types that do not accidentally perform integer-only division.', cases=[{'input':0,'expected':32},{'input':100,'expected':212},{'input':-40,'expected':-40}], project_cases=[{'input':{'celsius':[0,100,-40]},'expected':{'fahrenheit':[32,212,-40]}},{'input':{'fahrenheit':32},'expected':{'celsius':0}},{'input':{'roundtrip_celsius':17.5},'expected':17.5,'absolute_tolerance':0.000001}], q='What is the difference between printing a result and returning it?', answer='Printing is an output side effect; returning supplies a value that the caller can compose, check or display independently.'),
 dict(title='Collections and data transformation', skills=['Sequences and keyed data','Search, counting and duplicate policy','Stable output and empty inputs'], reading='arrays/lists/vectors, maps/dictionaries/hashes and iteration', project='Token frequency report', brief='Count already-tokenized lowercase ASCII words. Do not introduce a full Unicode tokenizer yet. Return keys in lexicographic order and their counts; include total_tokens and unique_tokens. Processing must not modify the supplied token sequence.', drill='Produce the frequency map for the supplied token arrays; the result may be represented as a map or sorted key/count records.', cases=[{'input':['code','learn','code'],'expected':{'code':2,'learn':1}},{'input':[],'expected':{}},{'input':['a','a','b'],'expected':{'a':2,'b':1}}], project_cases=[{'input':['code','learn','code'],'expected':{'counts':[['code',2],['learn',1]],'total_tokens':3,'unique_tokens':2}},{'input':[],'expected':{'counts':[],'total_tokens':0,'unique_tokens':0}}], q='Why explicitly sort keys before producing a report?', answer='A map or hash may not promise the report order. Explicit ordering makes output predictable across runs and implementations.'),
]

# Literal arithmetic comes before input validation or branches.
BASE[0]['brief'] = 'Build a receipt from named price_cents and quantity values using nonnegative integer literal fixtures. Print a labeled subtotal and a total with a fixed 100-cent fee. Input parsing and invalid-input rejection are introduced in later milestones.'
BASE[0]['project_cases'] = BASE[0]['project_cases'][:2]
BASE[0]['project_cases'].append({'input':{'price_cents':1000,'quantity':3},'expected':{'subtotal_cents':3000,'total_cents':3100}})
BASE[1]['project_cases'] = [
    {'input':[0,11,12,64,65,120],'expected':{'fares':[200,200,500,500,300,300],'total_cents':2000}},
    {'input':[],'expected':{'fares':[],'total_cents':0}},
    {'input':[-1],'expected':'invalid age'},
    {'input':[121],'expected':'invalid age'},
]
BASE[3]['project_cases'].append({'input':['z','a','z','a','b'],'expected':{'counts':[['a',2],['b',1],['z',2]],'total_tokens':5,'unique_tokens':3}})

# These courses use different fundamental concepts; no inappropriate loops/functions template.
OVERRIDES = {
'html': [
('Document structure',['Document skeleton and language','Head metadata and title','Semantic main content'],'Create a document with a title, declared language, one main region and one h1. Meaning is encoded in elements, not invented visual tags.','Semantic study page','Use the supplied example as a syntax reference, then rebuild from a blank document. Add two h2 sections with text paragraphs.','DOM has exactly one main and one h1; browser title is Study log; document language is en.'),
('Text and navigation',['Heading hierarchy','Lists and meaningful links','Relative paths'],'Headings describe section hierarchy, while lists group related items. A meaningful link label explains its destination without surrounding context.','Resource directory','Create three topic sections, each with a list of two local resource links. Preserve heading levels and working relative destinations.','Six links have distinct meaningful labels; each destination opens locally; no heading level is skipped.'),
('Images and tabular data',['Purpose-driven alternative text','Decorative images','Tables with captions and headers'],'Alternative text conveys an informative image’s purpose. A decorative image has empty alt text. Table headers identify relationships, not visual bolding.','Accessible study report','Add one informative local image, one decorative image and a table of day/topic/minutes with caption and associated headers.','Informative alt describes the image; decorative alt is empty; every table column has a header; caption names the data.'),
('Forms and validation',['Labels and input types','Fieldsets and legends','Instructions and constraints'],'A label’s for attribute must match a control ID. Related choices need a group name and legend. Client validation helps users but cannot validate data on a future server.','Study preference form','Build name/email/topic/minutes inputs with explicit labels, required fields, and a 5–120 minutes numeric constraint. No submission backend is required.','Keyboard reaches all controls; labels activate correct inputs; invalid email and minutes outside 5–120 are rejected by browser constraints.'),
],
'css': [
('Cascade and selectors',['Selectors','Cascade and inheritance','Specificity and source order'],'Several declarations can target one element. Determine the winning rule from cascade origin/layer/importance, specificity and order rather than scattering !important.','Readable study page','Style supplied semantic markup with type/class selectors; set readable body text and section spacing without changing HTML meaning.','Text remains readable at 200% zoom; no !important needed; explain the winning declaration for two conflicting selectors.'),
('Boxes and sizing',['Box model','border-box','Intrinsic sizing and overflow'],'A box includes content, padding, border and margins. border-box changes width accounting. Let content grow rather than assigning fixed heights to text containers.','Flexible resource cards','Style three cards with padding, borders and long content. Use a max-width container and preserve complete text.','No clipped text or horizontal page scroll at 320px; a 200-character label wraps; padding does not unexpectedly exceed declared width.'),
('Responsive layout',['Flexbox','Grid','Media queries and reflow'],'Flexbox aligns a sequence on one main axis; grid organizes two-dimensional tracks. Select breakpoints based on content failure, not assumed device models.','Responsive lesson directory','Make a 1-column narrow, 2-column medium and 3-column wide directory using intrinsic sizes. Keep DOM reading order logical.','At 320px/768px/1280px cards fit; source order remains reading order; no fixed height clips descriptions.'),
('Tokens and interaction',['Custom properties','Pseudo-classes','Visible focus and contrast'],'Custom properties centralize design values. Focus is not identical to hover; keyboard users need a visible indicator that is not removed by reset styles.','Accessible component theme','Create text/space/color tokens and link/button states for normal, hover, focus-visible and disabled states.','Keyboard focus always visible; hover is not the only signal; normal text contrast meets 4.5:1 and large text 3:1.'),
],
'sql': [
('Relations and selections',['Tables and rows','SELECT and expressions','Filtering and explicit ordering'],'A table is a relation-like collection, not a preordered spreadsheet. Select only needed columns; use ORDER BY for presentation order and IS NULL for missing data.','Study-session report','Seed sessions(id,topic,minutes) with (1,python,20),(2,sql,30),(3,python,10). Query python sessions in id order and compute total minutes.','Selected ids are [1,3]; python total is 30; an absent topic returns no rows and COALESCE(SUM(minutes),0) gives 0.'),
('Aggregation and missing data',['GROUP BY','Aggregates and HAVING','NULL and duplicate handling'],'WHERE filters rows before grouping; HAVING filters groups. COUNT(*) counts rows while COUNT(column) skips NULL values. Specify what missing data means.','Topic summary','Seed python20,python10,sql30 and sqlNULL. Report topic count, known_minutes and missing_count sorted by topic.','python=(2,30,0); sql=(2,30,1); unknown minutes are not falsely reported as a known zero-length session.'),
('Joins and composition',['Primary/foreign key relationships','Inner versus left joins','Subqueries and CTEs'],'An inner join drops unmatched rows; a left join retains left-side rows. Multiple matches multiply output rows, so totals must be checked against the intended cardinality.','Learner-progress query','Seed learners(1,Ada),(2,Bo), sessions(1,1,20),(2,1,10). Include both learners and sum minutes per learner.','Ada=30; Bo=0 through an explicit missing-total rule; exactly two output rows; adding a second session does not duplicate learner totals.'),
('Schema and safe updates',['CREATE TABLE and constraints','INSERT/UPDATE/DELETE','Transactions and rollback'],'Keys identify rows; foreign keys constrain relationships. A transaction groups related changes so failed operations can roll back rather than persist half an update.','Constrained session store','Use primary keys, valid learner foreign keys and CHECK(minutes>0). Update one session in a transaction and demonstrate rollback on an invalid second step.','Duplicate key and invalid foreign key rejected; negative minutes rejected; after rollback all original rows and totals remain.'),
],
}

OVERRIDES.update({
'verilog':[
('Signals and combinational gates',['Modules and ports','One-bit operators','Truth-table simulation'],'Signals represent hardware values. Continuous assignments describe combinational relationships; all input combinations should produce specified outputs.','Two-input gate library','Implement AND and XOR modules and a testbench covering input pairs 00,01,10,11.','AND outputs 0,0,0,1; XOR outputs 0,1,1,0 in that input order.'),
('Bit widths and selection',['Vector signals','Width and signedness','Multiplexers'],'Arithmetic has finite signal widths. Truncation drops high bits unless explicitly retained. A mux chooses an input from a control signal.','Four-bit arithmetic selector','For 4-bit inputs a=15,b=1, build a 5-bit full sum and a mux selecting a when sel=0 and b when sel=1.','Full sum is binary 10000; selected outputs are 1111 and 0001; all select/input truth cases simulated.'),
('Combinational design',['always sensitivity','Blocking assignments','Complete case/default behavior'],'Combinational logic must assign outputs along every path. Incomplete assignment may infer a latch; blocking assignment is appropriate for ordered combinational calculations.','Operation decoder','Decode two-bit op: 00 returns a, 01 returns b, 10 returns a AND b, 11 returns a XOR b.','For a=1010,b=1100 outputs 1010,1100,1000,0110; no inferred latch; default behavior documented for unknown simulation inputs.'),
('Clocked state',['Registers and rising edges','Nonblocking assignments','Reset and enable'],'Clocked state changes at the named clock edge. Nonblocking assignments schedule register updates together; reset behavior must have explicit priority.','Enabled four-bit counter','On a rising edge: reset sets count=0; else enable increments modulo 16; else count holds. Use synchronous reset.','Reset edge yields 0; 3 enabled edges yield 3; disabled edge holds 3; after count15 next enabled edge yields0.'),
],
'mathematica':[
('Expressions and exact values',['Expression heads','Symbols and definitions','Exact versus machine arithmetic'],'Wolfram Language manipulates expressions. Exact fractions can remain symbolic rather than becoming floating-point approximations; clear definitions before a reproducible run.','Exact receipt worksheet','Use named exact integer values 750 and 3 to compute 2250; compare exact 1/3 with its numerical approximation.','Receipt total=2250; exact 1/3 retained before approximation; rerun after clearing symbols has same result.'),
('Rules and conditional calculation',['Comparisons','Piecewise or conditional rules','Table-based repetition'],'A conditional calculation must cover every allowed case. Table can generate a finite sequence; it is not unbounded notebook reexecution.','Fare rule table','Compute fares for ages 11,12,65 as 200,500,300; reject ages outside integer 0–120; total fares for an empty list is0.','Boundary fares and empty total correct; invalid age rejected explicitly.'),
('Functions and evaluation',['Patterns and delayed definitions','Module-local scope','Returned expressions'],'A delayed definition evaluates its right side when used. Module localizes helper symbols so function calls do not corrupt unrelated notebook state.','Local temperature functions','Define c_to_f and f_to_c with local helper symbols; 0C->32F,100C->212F,-40C->-40F.','All conversions correct and a17.5C roundtrip differs by less than0.000001; outside helper symbol unchanged.'),
('Lists and symbolic transformation',['Lists and Part indexing','Map and reductions','Symbolic rules and assumptions'],'Nested lists can represent matrices; Part indexing starts at1. Transformation rules need explicit domains/assumptions so symbolic simplification is not mistaken for numerical evidence.','Measurement expression report','For {2,4,6} calculate length3,total12,mean4; solve x^2==4 exactly and substitute both roots to verify.','Roots are{-2,2}; substitutions satisfy equation; empty measurements produce no-data rather than mean0.'),
],
'beta-assembly':[
('Machine words and registers',['Instruction fields','Registers and zero','Tracing arithmetic'],'The Beta ISA names registers and encodes instructions in words. UASM assembles symbolic notation; BSim runs the resulting educational machine.','Register arithmetic trace','Trace loading integers2 and3, adding to5 and doubling to10 using named registers. Record each machine state.','Final result10; zero register remains0; every register value and instruction step explained.'),
('Labels and bounded branches',['Symbols and labels','Branch offsets','Loop termination'],'Labels are assembly-time locations. A branch changes control flow, and a bounded loop must update its counter until its stopping condition is met.','Counted sum loop','Trace a loop summing integers1 through4, using a counter that reaches a stopping value. Include the zero-iteration case.','Sum10 for four terms; sum0 for zero terms; loop terminates without executing an unintended extra body.'),
('Memory and data layout',['Word values versus addresses','Loads and stores','Array bounds'],'A word contains data while an address selects its location. Byte address increments must match the Beta word width; lengths are separate from memory contents.','Bounded word-array sum','Place words2,4,6 at consecutive word-aligned addresses. Sum exactly3 words; do not load the sentinel word after them.','Sum12; three loads only; empty length performs no element load; sentinel unchanged.'),
('Procedures and stack state',['Call and return','Return-address preservation','Explicit register/stack convention'],'A procedure convention describes where arguments/results go and what state is preserved. A correct arithmetic result does not excuse corrupting the caller state.','Two-call procedure trace','Call a sum procedure twice with separate arrays, preserving its documented caller state and balancing stack movement.','Results12 and0 for three-element/empty inputs; return reaches caller correctly; preserved registers and stack state unchanged.'),
],
})

GATE = {'required_lessons':'all','retrieval_min_percent':80,'practice_cases':'all required cases pass','project_min_score':80,'critical_constraints':'all pass','grader_status':'checker_core_requires_sandbox_adapter','retry_policy':'unlimited; fresh variant after remediation'}
RUBRIC = [{'criterion':'Required behavior','points':40},{'criterion':'Boundary and failure behavior','points':20},{'criterion':'Language constructs and decomposition','points':15},{'criterion':'Reproducible checks','points':15},{'criterion':'Explanation and setup','points':10}]

def case(scenario, expected):
    return {'scenario':scenario,'expected':expected,'method':'manual reproducible check'}

def _different_case_pair(cases):
    for first_index, first in enumerate(cases):
        for second_index in range(first_index + 1, len(cases)):
            second = cases[second_index]
            if first.get('expected') != second.get('expected'):
                return first_index, second_index
    return None

def debug_fault(project_cases):
    pair = _different_case_pair(project_cases)
    if pair is None:
        return {'kind':'manual','mutation':'Remove one named boundary or rejection check from the implementation.','witness_case_index':None,'expected':'The relevant contract requirement is restored after repair.','evaluation':'manual_review_required'}
    first_index, witness_index = pair
    first, witness = project_cases[first_index], project_cases[witness_index]
    return {
        'kind':'hard-coded-first-result',
        'mutation':'Temporarily return the first case result for every input instead of applying the rule.',
        'seed_case_index':first_index,
        'witness_case_index':witness_index,
        'witness_input':witness.get('input', witness.get('scenario')),
        'expected':witness['expected'],
        'mutant_result':first['expected'],
        'evaluation':'automated_if_project_runner_is_available' if 'input' in witness and not isinstance(witness['expected'], str) else 'manual_review_required',
    }

def _practice_cases(cases, phase):
    if phase == 1:
        return cases[:1]
    if phase == 2:
        return cases
    return cases

def special_cases(lid, phase):
    if phase == 7:
        return special_cases(lid,5) + special_cases(lid,6) + [case('Introduce and repair a deliberate defect','At least one regression check fails before repair and passes afterward; expected contract is unchanged')]
    if lid == 'verilog':
        if phase == 6:
            return [case('Reset then apply three enabled rising edges','Counter values 0,1,2,3'),case('Apply a disabled edge and wrap from 15','Disabled holds value; next enabled edge after15 yields0'),case('Assert reset and enable together on rising edge','Reset wins and count is0')]
        return [case('Reset traffic FSM on rising edge','RED state and red output only'),case('Apply six rising edges after reset','Exact post-reset state sequence RED,GREEN,GREEN,YELLOW,RED,RED; reset state counts toward the initial two-red phase; one-hot color outputs'),case('Reset while GREEN','Next rising edge returns RED; no inferred latch or stale green output')]
    if lid == 'mathematica':
        if phase == 5:
            return [case('Call scoped model with exact1/3 then inspect its expression','Exact rational retained unless N explicitly requested'),case('Define outside helper=99 then call Module-local computation','Outside helper remains99'),case('Repeat after clearing source symbols','Same exact result from same input')]
        return [case('Solve x^2==4 and substitute roots','Exactly roots -2 and2 satisfy equation'),case('Import numeric list{2,4,6}','count3,sum12,mean4'),case('Approximate exact result and rerun','Absolute error <=0.000001; recorded assumptions and cleared state reproduce result')]
    if lid == 'beta-assembly':
        if phase == 8:
            return [case('Trace five words[2,4,6,8,10],length5 with following sentinel','sum30,count5; sentinel not loaded or written'),case('Trace length0','sum0,count0; no element load'),case('Call through declared Beta procedure convention','Preserved registers/return address/stack restored; loop terminates')]
        return [case('Trace bounded word array[2,4,6], length3','sum12,count3; no sentinel load or write'),case('Trace length0','sum0,count0; no element load'),case('Call through declared Beta procedure convention','Documented preserved registers/return address/stack restored; execution trace proves loop terminates')]
    if phase == 5:
        specifics = {
            'javascript':[case('Resolve requested fixture names A,B in reverse completion order','Return values in requested order A,B'),case('Fixture C rejects','Explicit failure outcome; not silently missing'),case('Empty fixture request list','Empty result, no pending work')],
            'typescript':[case('Handle each pending/complete/error variant','Exhaustive branch handles every variant under strict types'),case('Attempt transition from complete back to pending when not allowed','Rejected, original state unchanged'),case('Add a new union variant without handling it','Compile-time exhaustive check fails until new case handled')],
            'go':[case('Read valid lines through a supplied reader interface','Validated records in deterministic order'),case('Reader returns an error','Error propagated; no success result hiding a failed read'),case('Empty reader','Empty result and nil error')],
            'scheme':[case('Construct rational1/2 plus1/3','Rational result5/6 through public abstraction'),case('Construct denominator0','Rejected without an invalid rational'),case('Change internal representation','Public arithmetic still yields5/6; clients use selectors only')],
            'sql':[case('Insert duplicate primary key or invalid foreign key','Rejected; existing rows unchanged'),case('Insert required invalid quantity','CHECK rejects it'),case('Query fresh schema with no records','Empty relation; missing policy documented')],
            'html':[case('Activate every label','Correct unique input receives focus'),case('Use keyboard to complete form','Every control reachable with meaningful instruction'),case('Submit invalid email/minutes','Browser constraints reject invalid values; no backend falsely implied')],
            'css':[case('Use 320px,768px,1280px with long labels','Cards fit and text does not clip'),case('Zoom200% and tab through components','Content reflows and focus remains visible'),case('Change one custom property','All dependent intended components update consistently')],
        }
        if lid in specifics: return specifics[lid]
        if lid in ('elixir','erlang'):
            return [case('Create task A then query it','Owner returns exactly one accepted task A'),case('Duplicate A or unsupported message','Documented rejected result; owner still responds'),case('Stop owner','Explicit shutdown; no orphan process or blocked unbounded receive')]
        if lid == 'solidity':
            return [case('Authorized test admin updates local registry','Allowed update'),case('Non-admin attempts same update','Revert; previous storage unchanged'),case('Malformed or repeated prohibited request','Rejected; no real chain or assets involved')]
        if lid == 'bash':
            return [case('Names two words.txt and -leading.txt pass through pipeline','Each retained as one exact path, never misread as options'),case('Command fails with nonzero status','Useful explicit error, no false success report'),case('Empty valid input stream','Valid empty report')]
        if lid in ('r','matlab','julia','fortran'):
            return [case('Valid sample vector[2,4,6]','count3,sum12,mean4 within0.000001'),case('Empty/incompatible shape input','Explicit no-data/shape result'),case('Reject invalid input after valid data','Previously accepted input unchanged')]
        project=SPECIAL[lid][0]; requirements=SPECIAL[lid][1]
        return [case(f'Demonstrate {project} requirement: {req.strip()}',req.strip()+' is observable in a normal case and explained') for req in requirements.split(';')] + [case('Malformed input or prohibited transition','Rejected without corrupting previously accepted state')]
    if lid in ('html','css'):
        return [case('Navigate the deliverable using keyboard','Meaningful controls reachable; focus visible'),case('Inspect every requirement in the project brief','Every required structure/style behavior demonstrated'),case('Use relative/local assets or long text fixture','No broken local links or clipped content')]
    if lid=='sql':
        if phase == 6:
            return [case('Accounts A=500,B=100 cents; atomically transfer100 A->B','A=400,B=200; total600 conserved'),case('Try transferring1000 A->B and explicitly ROLLBACK on failure','CHECK rejects overdraft; A=500,B=100 in fresh fixture; neither partial debit nor credit persists'),case('Force credit step to fail after debit and ROLLBACK','Both balances restored to their pre-transaction values')]
        return [case('Insert invalid or duplicate row','Applicable constraints reject write'),case('Begin multi-step write, force failure, ROLLBACK','Pre-transaction rows restored'),case('Seed books A available,B borrowed and borrower P; produce status report','Exactly A available and B borrowed in explicit order; invalid borrower reference rejected')]
    if lid in ('r','matlab','julia','fortran'):
        return [case('Summarize valid samples[2,4,6]','count3,sum12,mean4 within0.000001'),case('Use empty data or wrong shape','Explicit no-data/shape error'),case('Benchmark dT/dt=-T,T(0)=1 at t=1 with step refinement for simulation capstone','Reference exp(-1); document method/error and show convergence as step decreases; data-only R report instead benchmarks mean4')]
    if lid in ('scheme','ocaml'):
        return [case('Evaluate(+ 2 (* 3 4)) in declared grammar','14'),case('Undefined name or divide by zero','Explicit error, never host eval'),case('Malformed expression','Parser rejects before evaluation')]
    if lid in ('elixir','erlang','go'):
        return [case('Run jobs A,B,C with B failing once then succeeding on retry','Three terminal success outcomes, each exactly once, retry limit1'),case('Cancel/shut down pending work','Explicit cancellation and no orphan worker'),case('Duplicate job id','Rejected or documented idempotent result without duplicate completion')]
    if lid=='solidity':
        return [case('Test admin accepts local reservation A','Valid state/event observed'),case('Unauthorized account calls restricted operation','Revert with unchanged storage'),case('Repeat completed settlement or invalid amount','Rejected; no double payout or real assets')]
    if lid=='bash':
        return [case('Fixture names contain spaces or leading dash','Exact paths preserved'),case('Run twice in supplied fixture tree','No destruction; documented idempotent result'),case('Path escapes fixture root or read fails','Refused/reported, no writes outside fixture root')]
    title=SPECIAL[lid][4].lower()
    if phase==6:
        title=SPECIAL[lid][2].lower()
        requirements=SPECIAL[lid][3]
        if not any(x in title for x in ('import','parser','reader','pipeline')):
            return [case('Exercise required capability: '+r.strip(),r.strip()+' is observed with the declared fixture') for r in requirements.split(';')] + [case('Malformed or failing input','Explicit error; valid prior state preserved')]
        return [case('Read two valid fixture records matching learner-documented schema','Both imported with same IDs/values and deterministic order'),case('Malformed third record or missing required field','Record/line-specific diagnostic; no silent type coercion'),case('Missing/unreadable file','Useful I/O failure; resources cleaned up and no success mislabeled')]
    if any(x in title for x in ('appointment','reservation','study planner')):
        return [case('Add A=[540,600),B=[600,660) minutes','Both accepted; adjacent half-open intervals do not overlap'),case('Add C=[570,630) or end<=start','Rejected; A/B unchanged'),case('Save,reload,then duplicate A','Accepted IDs/times preserved; duplicate rejected')]
    if any(x in title for x in ('lending','library')):
        return [case('Add book A,borrow,return','available->borrowed->available'),case('Borrow borrowed/return available book','Rejected with unchanged state'),case('Duplicate ID or malformed saved data','Rejected with useful diagnostic')]
    if 'expense' in title:
        return [case('Import A food200 cents and B food300 cents','Two accepted records; food total500 cents'),case('Malformed amount or missing key','Record-specific rejection; no coercion'),case('Save/reload valid records','IDs/values/category report preserved')]
    if any(x in title for x in ('text','log','audit','index')):
        return [case('Use tokens code,learn,code','code2,learn1 in declared order'),case('Empty/malformed/oversized where bounded','Empty result or explicit error; no crash or false success'),case('Repeat same fixture','Identical report and original input unchanged')]
    return [case('Create/find/update record A using documented schema','Exactly one A with accepted new state'),case('Duplicate A or invalid fields','Rejected with unchanged valid state'),case('Save/reload then read malformed state','Valid data survives; malformed data rejected explicitly')]

def build_unit(lid, name, n, data, explanation, source_ids, reading_status):
    uid=f'{lid}-m{n:02d}'
    lessons=[]
    source_reading=[{'source_id':s,'selector':data['reading'],'selector_type':'editorial_topic_locator','media':'text_and_code_only','coverage':'topic_selection_requires_editorial_review'} for s in source_ids]
    project_cases = data['project_cases']
    fault = debug_fault(project_cases)
    phase_modes = ('read-and-retrieve','implement','debug-and-explain')
    for j, (mode, title) in enumerate(zip(phase_modes,data['skills']),1):
        if j == 1:
            prompt = f"Read the assigned text/code. Write a minimal {name} syntax example for {title.lower()} from memory. Predict the first case before running anything, then record the parser/compiler result. Explain: {data['q']}"
            practice_prompt = f"Syntax and prediction drill: write the smallest valid {name} construct for {title.lower()}, predict the result for the first case, then use the local diagnostic adapter when available. A missing adapter is not a learner failure."
            retrieval = {'question':data['q'],'expected_answer':data['answer']}
            cases = _practice_cases(data['cases'],1)
        elif j == 2:
            prompt = f"Implement the stated behavior from a blank file in {name}. Use the language constructs from this unit, run every implementation case, and compare observed results with the published oracle."
            practice_prompt = data['drill']
            retrieval = {'question':'Which syntax construct did you use for the unit rule, and what result did you predict before running the first case?','expected_answer':f"Use a construct appropriate to {title.lower()} in {name}; the result must agree with the first implementation case."}
            cases = _practice_cases(data['cases'],2)
        else:
            fault_detail = f"Seed this named defect: {fault['mutation']}"
            prompt = f"Debug from evidence, not guesswork. {fault_detail} Run the witness case, record its expected and observed results, repair the smallest cause, then rerun the complete project suite."
            practice_prompt = fault_detail + ' The witness case must fail before repair and pass afterward; keep the contract unchanged.'
            retrieval = {'question':'Which named defect did the witness case expose, and why did the smallest repair restore the contract?','expected_answer':f"The mutated rule conflicts with its witness case; repair changes that rule only and leaves other accepted cases passing. {fault['evaluation']}"}
            cases = project_cases
        case_records = []
        for index, item in enumerate(cases,1):
            case_records.append({'id':f'{uid}-l{j:02d}-case-{index:02d}',**item})
        lesson = {'id':f'{uid}-l{j:02d}','order':j,'title':title,'mode':mode,'estimated_minutes':20 if j==1 else 30,'objective':f"{'Predict and write syntax for' if j==1 else 'Implement' if j==2 else 'Diagnose and repair'} {title.lower()} in {name} using a distinct practice task.",'instruction':prompt,'reading_assignments':source_reading if j==1 else [],'retrieval':retrieval,'practice':{'kind':('syntax_prediction','implementation','seeded_debug')[j-1],'prompt':practice_prompt,'cases':case_records,'evaluation':'source_diagnostics_then_sandbox_oracle; manual_cases_remain_explicit'},'completion':('Record the prediction and syntax diagnostic before viewing a run result.','Implement from a blank file and account for every listed case.','Prove the named mutant fails, repair it, and preserve the passing regression cases.')[j-1]}
        if j == 3:
            lesson['debug_fault'] = fault
        lessons.append(lesson)
    constraints=['Use only fixtures and local disposable workspaces; no credentials or paid services.','Do not copy upstream solutions; implement from the stated contract.']
    if lid in ('c','cpp','rust','assembly'): constraints += ['No unbounded input or out-of-bounds access; justify resource lifetime and cleanup.']
    if lid=='solidity': constraints += ['Local VM only; no production contracts, real funds, wallet secrets or network deployment.']
    checkpoint=[
        {'id':f'{uid}-q1','kind':'explain','question':data['q'],'answer':data['answer'],'points':20},
        {'id':f'{uid}-q2','kind':'predict','question':'Before running the implementation cases, predict the result of the first case and name the syntax that expresses the rule.','answer':data['cases'][0].get('expected'),'points':20},
        {'id':f'{uid}-q3','kind':'boundary','question':'State the first project case that differs from the normal case and explain the boundary it tests.','answer':data['project_cases'][1].get('expected') if len(data['project_cases'])>1 else 'Use the documented project case and state the boundary or invariant it exercises.','points':20},
        {'id':f'{uid}-q4','kind':'diagnose','question':f"Apply the seeded fault: {fault['mutation']} Which witness case exposes it, and what is the smallest repair?",'answer':f"Witness expected: {fault.get('expected')}; mutant result: {fault.get('mutant_result')}. Restore the stated rule and rerun regression cases.",'points':20},
        {'id':f'{uid}-q5','kind':'transfer','question':'Create a fresh input within the declared contract, predict its result, and explain which language construct implements the rule.','answer':'Fresh input/result agrees with the published contract; explanation correctly uses this unit teaching note and language-specific semantics. Assessed manually.','points':20},
    ]
    return {'id':uid,'order':n,'title':data['title'],'prerequisite_milestone_ids':[] if n==1 else [f'{lid}-m{n-1:02d}'],'skills':data['skills'],'teaching_note':explanation,'source_mapping_status':reading_status,'lessons':lessons,'checkpoint':checkpoint,'project':{'id':f'{uid}-project','title':data['project'],'brief':data['brief'],'fixture_contract_path':'PROJECT-FIXTURES.md','acceptance_cases':project_cases,'runner_contract':None,'deliverables':['Source/query/document written by learner','Fixture inputs and observed outputs','Setup/run instructions','Short design and debugging explanation'],'critical_constraints':constraints,'rubric':RUBRIC,'evaluation_status':'behavior_contract_written; early-project invocation contract and sandbox adapter required'},'mastery_gate':GATE}

def load_sources():
    raw=[]
    for fn in ('mit-discovery.json','fcc-discovery.json','fcc-additional-discovery.json'):
        p=ROOT/'research'/fn
        if p.exists():
            doc=json.loads(p.read_text(encoding='utf-8'))
            if isinstance(doc,list):
                raw.extend(doc)
            else:
                raw.extend(doc.get('sources',doc.get('resources',[])))
                raw.extend(doc.get('additional_language_evidence',[]))
    # Use author-supplied verification metadata; never infer substantive coverage from HTTP alone.
    sources=[]
    for item in raw:
        item=dict(item)
        if 'eligible' not in item:
            item['eligible'] = item.get('status','verified') == 'verified' and item.get('id') not in ('mit-assembly-beta-6004-s2017','mit-schemeplus-6821-f2002')
        item.setdefault('title',item['id'])
        item.setdefault('cautions',[])
        item['provider']='MIT OpenCourseWare' if item['id'].startswith('mit-') else 'freeCodeCamp'
        item['reuse_mode']='link_only'
        item['content_copied']=False
        item['media_policy']='Select written notes, articles, code and exercises only; exclude all video/audio/transcripts.'
        sources.append(item)
    return sources

def render_course(c, byid):
    lines=[f"# {c['title']}\n",f"**Category:** {c['language_kind']} · **Sequence:** 8 milestones · **Level:** foundations to applied capstone\n",f"**Toolchain target:** {c['toolchain_target']}\n",f"**Preparation:** {c['preparation']}\n",f"**Source coverage:** {c['source_coverage_note']}\n",f"> {c['caution']}\n",'> Content status: 8 required milestone projects plus 3 optional portfolio projects. The checker provides source diagnostics, structured test plans and a CI-tested isolated Python/JavaScript runner. Other runtime adapters remain incomplete.\n','## Getting started\n','Choose this language independently. Work in milestone order. Complete three distinct lesson sessions and the required project before attempting the next milestone. Finish optional portfolio projects after the capstone for additional transfer practice. See [progression rules](<../DESIGN.md>) and [bridges](<../BRIDGES.md>).\n','## Written sources\n']
    lines += [f"**Checker coverage for this track:** source diagnostics: {c['checker_support']['syntax']}; behavior: {c['checker_support']['behavior']}. No track is fully automated yet.\n"]
    for sid in c['source_ids']:
        s=byid[sid]
        lines.append(f"- [{s['title']}]({s['url']}) — {s['provider']}. {s.get('non_video_evidence','Verified written instructional resource.')}\n")
        for url in s.get('material_urls',[]): lines.append(f'  - [Text/code material index]({url})\n')
    if c.get('original_foundation'):
        foundation=c['original_foundation']
        lines += ['## Original written foundations\n',f"Read the [complete original {c['title']} foundations](<../{foundation['path']}>). It supplies eight chapters of explanations, examples, exercises and debugging guidance. Its authorship is separate from the supplemental provider source; it has not been compiler/runtime-verified.\n"]
    if c.get('first_example'):
        lines.extend(['## Original first example\n',f"```{c['code_fence']}\n{c['first_example']}\n```\n",'Predict the result before running. For arithmetic examples the computed numeric value is **2250**; whitespace/presentation may differ by runtime. Change the quantity to 0 and then 4; explain the new result. HTML/CSS examples are inspected in the browser rather than treated as numeric programs.\n'])
    lines += ['## Syntax reference\n',c['syntax_reference']['explanation']+'\n','These fragments need the language context stated above; they are a reference across milestones, not all prerequisites for the first lesson. Reconstruct each relevant construct from memory during its unit.\n']
    for construct in c['syntax_reference']['constructs']:
        lines += [f"**{construct['title']}:**\n",f"```{c['code_fence']}\n{construct['code']}\n```\n"]
    for u in c['milestones']:
        lines += [f"## {u['order']}. {u['title']}\n",f"**Unit ID:** `{u['id']}` · **Before this unit:** {', '.join(u['prerequisite_milestone_ids']) or 'preparation bridge only'}\n",u['teaching_note']+'\n',f"**Reading coverage:** {u['source_mapping_status']}. Use the original chapter where assigned and the specific external text/code headings below. This does not claim every linked source teaches every modern feature.\n"]
        if u.get('original_reading'):
            original=u['original_reading']
            lines.append(f"**Required original explanation:** [Milestone {u['order']} chapter](<../{original['path']}#{original['section']}>). Read it before the coding/debug sessions.\n")
        for l in u['lessons']:
            lines += [f"### {l['order']}. {l['title']} — {l['mode']}\n",l['instruction']+'\n',f"**Exercise:** {l['practice']['prompt']}\n"]
            if l['order']==2:
                lines += ['**Implementation cases:**\n','```json\n'+json.dumps(l['practice']['cases'],indent=2,ensure_ascii=False)+'\n```\n']
            if l['order']==3:
                lines += ['**Named debugging witness:**\n','```json\n'+json.dumps(l['debug_fault'],indent=2,ensure_ascii=False)+'\n```\n']
            for reading in l['reading_assignments']:
                source=byid[reading['source_id']]
                lines.append(f"**Written/code reading:** [{source['title']}]({reading.get('source_url',source['url'])}) — {reading['selector']}. Coverage: {reading['coverage']}. Skip any video embed; source-specific limits remain in the source register.\n")
            lines += [f"**Retrieval:** {l['retrieval']['question']}\n",f"**Answer check:** {l['retrieval']['expected_answer']}\n"]
        p=u['project']
        if u.get('interactive_exercise_ids'):
            lines += ['**Additional interactive mini-projects:** '+', '.join(f"`{task_id}`" for task_id in u['interactive_exercise_ids'])+'. Full contracts and cases are in [the executable exercise bank](<../data/interactive-tasks.json>). '+('Use the checker CLI/API for this track.' if c['id'] in ('python','javascript') else 'For this track these are manual/conceptual transfer tasks until its isolated runtime adapter is verified; the CLI currently executes Python/JavaScript only.')+'\n']
        if u.get('reasoning_practice'):
            lines += ['### Predict before running\n']
            for prediction in u['reasoning_practice']:
                lines += [f"- **{prediction['title']}** ({prediction['notation']}): {prediction['prompt']}\n"]
            lines += ['Record the JSON value and explanation before checking the answer; the course data contains the exact expected value for deterministic comparison.\n']
        if u.get('algorithm_lab'):
            lines += ['### Required algorithm lab\n',f"Complete the [linear/binary search tradeoff lab](<../{u['algorithm_lab']['guide_path']}>) in this language. Record its boundary cases, mutant repair and strategy explanation under `{u['algorithm_lab']['id']}` before completing this milestone. Its canonical contract is shared across courses; execution remains manual until a dedicated adapter is enabled.\n"]
        lines += ['### Mastery checkpoint (five questions, 20 points each)\n']
        for q in u['checkpoint']:
            lines += [f"- **{q['kind']}:** {q['question']} Answer criterion: {q['answer']}\n"]
        lines += ['Answer from memory before consulting these criteria; at least80/100 plus all project cases are needed to advance.\n','Project data and domain rules are in the [fixture contract](<../PROJECT-FIXTURES.md>).\n']
        lines += [f"### Milestone project: {p['title']}\n",p['brief']+'\n','**Acceptance cases:** structured inputs/outputs are eligible for deterministic comparison; prose-only cases remain human-reviewed until normalized.\n','```json\n'+json.dumps(p['acceptance_cases'],indent=2,ensure_ascii=False)+'\n```\n','**Submit:** learner source, fixtures/observations, reproducible run instructions and a short explanation.\n','**Critical constraints:** '+ ' '.join(p['critical_constraints'])+'\n','**Unlock:** all required lessons, retrieval ≥80%, all required behavior cases, project ≥80/100 and every critical constraint. Rubric: behavior 40; boundary/errors 20; constructs/decomposition 15; reproducible checks 15; explanation/setup 10. Unlimited retries.\n']
        if p.get('runner_contract'):
            lines += ['**Deterministic behavior contract:** the local checker calls the course scaffold `solve(input)` with these fixtures in an isolated Python/JavaScript runtime. This covers the structured behavior shown above, not every standalone output/presentation or explanation requirement. Complete those separately before project mastery.\n']
    lines += ['## Optional portfolio projects\n','These three projects are cross-language transfer challenges. Each course gets its own implementation task and stable case IDs; they are not required to unlock course completion. Structured case plans use the checker protocol, but behavioral execution still requires the isolated runner.\n']
    for project in c.get('portfolio_projects',[]):
        lines += [f"### {project['title']}\n",project['brief']+'\n',f"**Language focus:** {project['language_focus']}\n",f"**Runner contract:** `{project['runner_contract']['protocol']}` — {project['runner_contract']['invocation']}\n",'**Cases:**\n','```json\n'+json.dumps(project['acceptance_cases'],indent=2,ensure_ascii=False)+'\n```\n']
    lines += ['## Final course completion\n','Pass all eight projects, explain an independent change and complete final retrieval review. This is an internal course-completion record, not MIT credit or a freeCodeCamp certification. Optional framework/domain expansions do not silently become required.\n']
    return '\n'.join(lines)

def main():
    sources=load_sources()
    byid={s['id']:s for s in sources}
    mapping={p[0]:[] for p in PROFILES}
    for s in sources:
        if s.get('eligible',True) is False: continue
        for lang in s.get('languages', [s['language']] if 'language' in s else []):
            lid=language_id(lang)
            if lid in mapping: mapping[lid].append(s['id'])
    catalog=[]; backlog=[]
    for p in PROFILES:
        lid,name,kind,runtime,prep,syntax,collection,fn,distinct,boundary,caution=p
        sids=mapping[lid]
        if not sids:
            backlog.append({'language_id':lid,'display_name':name,'reason':'No eligible substantive non-video source in completed discovery; original profile not promoted to selectable course.','next_action':'Verify an official written resource and topic coverage, then review this original profile before publishing.'})
            continue
        supplemental_only=all(byid[s].get('topical_scope')=='supplemental' for s in sids)
        course={'schema_version':'1.0.0','id':lid,'title':name,'language_kind':kind,'toolchain_target':runtime,'preparation':prep,'caution':caution,'source_ids':sids,'coverage_tier':'supplemental_only' if supplemental_only else 'substantial_written_anchor','release_readiness':'foundation_expansion_required' if supplemental_only else 'editorial_and_runtime_review_required','source_limitations':[x for s in sids for x in byid[s].get('cautions',[])],'source_coverage_note':('Supplemental sources only: this is a complete ordered activity blueprint, but source-backed foundation readings must be expanded before presenting it as a complete learner course.' if supplemental_only else 'Substantive written course/handbook anchors verified. Modern extensions and exact lesson-to-reading mapping still need editorial review; this is not a provider-authored certification.'),'first_example':EXAMPLES.get(lid),'code_fence':{'cpp':'cpp','csharp':'csharp','bash':'bash','r':'r','scheme':'scheme'}.get(lid,lid),'content_status':'organized_material; linked_readings; original_activity_specs','runtime_verified':False,'milestones':[],'portfolio_projects':build_portfolio_projects(lid,kind,runtime,p),'completion_policy':GATE}
        notes=[syntax,syntax+' Repetition must have a documented termination condition; in functional courses express it with recursive cases.',fn,collection]
        for i in range(4):
            d=dict(BASE[i])
            if lid in OVERRIDES:
                title,skills,note,project,brief,check=OVERRIDES[lid][i]
                d.update(title=title,skills=skills,reading=', '.join(skills),project=project,brief=brief,drill=brief,cases=[case('Inspect or execute the required exercise',check)],project_cases=[case('Check the full milestone deliverable',check)],q='Which observable requirement distinguishes a correct solution from one that only looks right?',answer=check)
                notes[i]=note
            elif lid in ('r','matlab','julia','fortran') and i==3:
                d.update(title='Vectors, shapes and numerical summaries',skills=['Vector/array indexing','Shape-aware transformation','Empty and missing data'],reading='vectors, matrices, arrays, indexing and functions',project='Measurement summary',brief='For numeric vectors [2,4,6] and [5], return count, sum and mean. Empty data returns an explicit no-data result, not a fake mean of zero. Preserve input and compare numbers within absolute tolerance 0.000001.',drill='Compute count, sum and mean for [2,4,6]. Then handle an empty vector without division by zero.',cases=[{'input':[2,4,6],'expected':{'count':3,'sum':12,'mean':4}},{'input':[],'expected':'no data'}],project_cases=[{'input':[2,4,6],'expected':{'count':3,'sum':12,'mean':4}},{'input':[5],'expected':{'count':1,'sum':5,'mean':5}},{'input':[],'expected':'no data'}],q='Why keep an empty dataset distinct from a mean of zero?',answer='No measurements cannot establish a numerical mean; zero is a meaningful observed value.')
            elif lid=='solidity':
                if i == 2:
                    d.update(
                        project='Signed fixed-point temperature toolkit',
                        brief='Implement external pure cToF(int256 c100) and fToC(int256 f100), returning int256 values in hundredths of a degree. Inputs are signed integers from -1000000 through 1000000. Use cToF(c100) = (c100 * 9) / 5 + 3200 and fToC(f100) = ((f100 - 3200) * 5) / 9. Solidity integer division truncates toward zero; multiply before dividing. Do not use floating-point variables or a tolerance. Test each function independently on a local VM; rounding can lose one hundredth on a roundtrip.',
                        drill='Implement the two signed, scaled-integer pure functions. Predict cToF(-1)=3199 and fToC(3199)=0 before running, then explain why truncation toward zero is not floor division.',
                        cases=[{'input':{'operation':'c_to_f','value_hundredths':-1},'expected':3199},{'input':{'operation':'f_to_c','value_hundredths':3199},'expected':0}],
                        project_cases=[
                            {'input':{'operation':'c_to_f','values_hundredths':[-4000,0,10000,1750,-1,1]},'expected':[-4000,3200,21200,6350,3199,3201]},
                            {'input':{'operation':'f_to_c','values_hundredths':[-4000,3200,21200,6350,3199,3201]},'expected':[-4000,0,10000,1750,0,0]},
                            {'input':{'operation':'roundtrip','value_hundredths':1751},'expected':1750},
                            {'input':{'operation':'c_to_f','values_hundredths':[-1000000,1000000]},'expected':[-1796800,1803200]},
                        ],
                        q='Why does a signed fixed-point conversion need explicit units and a rounding rule?',
                        answer='The integer 1750 represents 17.50 degrees, not 1750 degrees. Signed integer division truncates toward zero, so inverse conversion may lose a hundredth; tests assert the stated integer result exactly.',
                    )
                    notes[i]='Use int256 parameters and return values with an explicit hundredths-of-a-degree scale. Pure functions cannot read or update storage. Multiply before signed division, which truncates toward zero; there is no floating-point runtime arithmetic in this exercise.'
                d['brief'] += ' Express operations as pure/view functions in a local test contract; no ordinary console stdin or file access is assumed.'
                d['drill'] += ' Call the function on a local test VM only.'
            elif lid=='assembly':
                d['brief'] += ' Use bounded lengths and the named ABI; document register use. Arithmetic output rendering can be manually inspected until output routines are taught.'
            course['milestones'].append(build_unit(lid,name,i+1,d,notes[i],sids,'linked-topic reading; modern syntax and exact topic pairing need editorial review'))
        ap,ar,bp,br,cp,cr=SPECIAL[lid]
        # The distinctive modern projects are explicitly original extensions, not falsely sourced to old notes.
        for n,title,skills,project,brief,note,reading in [
            (5,'Language-specific abstraction',['Domain model','Valid state and invariants','Representation and API boundaries'],ap,ar,distinct,'classes/interfaces/types or data abstraction appropriate to the language'),
            (6,'Inputs, outputs and boundaries',['Fixture parsing or domain inputs','Validation and failure outcomes','Safe local I/O or domain integration'],bp,br,boundary,'I/O, errors, files, forms or transactions where the inspected source provides them'),
            (7,'Testing, debugging and reliability',['Example-based checks','Boundary/failure regression','Reproducibility and explanatory review'],'Regression and repair lab',f'Revisit {ap} and {bp}. Write reproducible checks for a normal case, boundary case and rejected case. Introduce one defect, prove a check detects it, repair it and add a regression check. Document the expected result rather than only reporting that a command exited.', 'Tests are examples of the contract, not proofs of all behavior. Separate expected results from observed results. A failure should identify the smallest reproducible input; never weaken a contract to make a faulty program pass.', 'testing/debugging/exceptions or verification; modern test-framework syntax is an original extension'),
            (8,'Independent capstone',['Plan and decompose','Build and verify','Explain and deliver'],cp,cr, 'Start from a blank project, write the accepted input grammar and domain rules first, then implement one verified behavior at a time. Reuse your own earlier components only when their contracts fit. Record the toolchain and every assumption; no production deployment is required.', 'review selected written fundamentals; independent capstone is original, not an upstream assignment'),
        ]:
            checks=special_cases(lid,n)
            d={'title':title,'skills':skills,'reading':reading,'project':project,'brief':brief+'. Implement each semicolon-separated requirement, not only the project name.','drill':f'Implement the smallest valid operation for {project}; then implement the rejected-input behavior before adding the remaining features. Required project contract: {brief}.','cases':checks[:2],'project_cases':checks,'q':'What must remain true when this operation rejects invalid input?','answer':'Previously accepted state stays valid and unchanged, unless a documented transaction/recovery contract explicitly specifies otherwise; the caller receives a useful failure outcome.'}
            if lid in ('r','matlab','julia','fortran'):
                d['q']='Why record units, shapes, tolerances and the input fixture alongside a numerical result?'; d['answer']='They make the computation interpretable and reproducible; a plausible number without those assumptions cannot be independently checked.'
            course['milestones'].append(build_unit(lid,name,n,d,note,sids if n in (5,6,7) else [],'original extension / capstone; consult linked source only where it actually covers the topic'))
        course=refine_course(enrich(course,byid))
        if lid in ('python','javascript'):
            for unit in course['milestones'][:4]:
                unit['project']['runner_contract']={'protocol':'json_function_v1','language':lid,'entrypoint':'solve(input)','version':'1.0','coverage':'structured_behavior_only'}
                unit['project']['preserves_input'] = unit['order'] == 4
                unit['project']['manual_review_requirements']=[
                    'Run the standalone deliverable and demonstrate the project’s required printing or presentation behavior.',
                    'Explain the specified language construct and demonstrate one fresh input without a generated solution.',
                ]
                unit['project']['evaluation_status']='partial_behavior_adapter; standalone_presentation_and_transfer_require_review'
            if lid == 'python':
                # M05/M06 keep their native dataclass and file-I/O deliverables,
                # while exposing a deterministic pure-function slice for fast
                # feedback. The manual gate remains authoritative for the
                # language-specific implementation and real local files.
                inventory = course['milestones'][4]['project']
                inventory['runner_contract']={'protocol':'json_function_v1','language':'python','entrypoint':'solve(input)','version':'1.0','coverage':'structured_behavior_only'}
                inventory['acceptance_cases'] = [
                    {'input': {'records':[{'sku':'bell','quantity':1},{'sku':'moon','quantity':3}], 'operations':[{'op':'add','sku':'comet','quantity':2},{'op':'remove','sku':'moon','quantity':1},{'op':'remove','sku':'bell','quantity':2},{'op':'add','sku':'moon','quantity':0}]}, 'expected': {'records':[{'sku':'bell','quantity':1},{'sku':'comet','quantity':2},{'sku':'moon','quantity':2}], 'errors':[{'index':2,'code':'insufficient_quantity'},{'index':3,'code':'quantity_must_be_positive'}]}, 'oracle_kind':'json_value'},
                    {'input': {'records':[], 'operations':[{'op':'add','sku':'moon','quantity':4},{'op':'remove','sku':'moon','quantity':4}]}, 'expected': {'records':[], 'errors':[]}, 'oracle_kind':'json_value'},
                ]
                inventory['manual_review_requirements'] = [
                    'Run the standalone dataclass implementation and show its declared positive-quantity invariant.',
                    'Demonstrate that a rejected add/remove leaves previously accepted inventory state unchanged.',
                    'Explain the model and demonstrate one unseen operation without a generated solution.',
                ]
                inventory['evaluation_status']='partial_behavior_adapter; dataclass_and_transfer_require_review'
                importer = course['milestones'][5]['project']
                importer['runner_contract']={'protocol':'json_function_v1','language':'python','entrypoint':'solve(input)','version':'1.0','coverage':'structured_behavior_only'}
                importer['acceptance_cases'] = [
                    {'input': {'header':['id','category','amount_cents'], 'rows':[['a1','food','1250'],['a2','travel','300'],['a3','food','oops'],['','misc','4'],['a4','food','']]}, 'expected': {'records':[{'id':'a1','category':'food','amount_cents':1250},{'id':'a2','category':'travel','amount_cents':300}], 'errors':[{'row':3,'code':'amount_not_integer'},{'row':4,'code':'id_required'},{'row':5,'code':'amount_required'}], 'totals':[['food',1250],['travel',300]]}, 'oracle_kind':'json_value'},
                    {'input': {'header':['id','category','amount_cents'], 'rows':[['z1','food','0'],['z2','food','-5']]}, 'expected': {'records':[{'id':'z1','category':'food','amount_cents':0}], 'errors':[{'row':2,'code':'amount_must_be_nonnegative'}], 'totals':[['food',0]]}, 'oracle_kind':'json_value'},
                ]
                importer['manual_review_requirements'] = [
                    'Run the importer against a real local CSV file in a fresh disposable directory and show the exact header/field grammar.',
                    'Preserve malformed rows with line-specific diagnostics and distinguish a missing file from an empty valid file.',
                    'Explain the validation policy and demonstrate one unseen malformed row without a generated solution.',
                ]
                importer['evaluation_status']='partial_behavior_adapter; local_file_io_and_transfer_require_review'
            for portfolio in course['portfolio_projects']:
                if portfolio['runner_contract']['protocol']=='json_function_v1':
                    portfolio['evaluation_status']='docker_behavior_adapter_enabled; explanation_and_transfer_require_review'
        course['syntax_reference'] = syntax_reference(lid)
        course['checker_support'] = {'syntax':'available_native_adapter' if lid in ('python','javascript','typescript') else 'adapter_required','behavior':'docker_adapter_implemented_and_ci_tested' if lid in ('python','javascript') else 'adapter_required','full_course_automated':False}
        for unit in course['milestones']:
            unit['interactive_exercise_ids'] = [task['id'] for task in TASKS if task['milestone'] == unit['order'] and not (lid=='solidity' and task['id']=='temperature')] if kind in ('programming','shell') else []
        save(ROOT/'data'/'courses'/f'{lid}.json',course)
        text(ROOT/'courses'/f'{lid}.md',render_course(course,byid))
        catalog.append({k:course[k] for k in ('id','title','language_kind','toolchain_target','preparation','source_ids','content_status','runtime_verified','coverage_tier','release_readiness','original_foundation') } | {'milestone_count':8,'lesson_count':24,'project_count':8,'portfolio_project_count':len(course['portfolio_projects']),'guide_path':f'courses/{lid}.md','data_path':f'data/courses/{lid}.json'})
    save(ROOT/'data'/'interactive-tasks.json',build_task_bank())
    lab=search_tradeoff_lab()
    save(ROOT/'data'/'algorithm-labs.json',{'schema_version':'1.0.0','labs':[lab]})
    text(ROOT/'ALGORITHM-LABS.md','\n'.join(['# Required algorithm labs\n',f"## {lab['title']}\n",lab['contract']+'\n',lab['explanation']+'\n','**Language-neutral pseudocode:**\n','```text\n'+lab['pseudocode']+'\n```\n','**Worked trace:** '+lab['worked_example']+'\n','**Predict and test:**\n','```json\n'+json.dumps(lab['cases'],indent=2)+'\n```\n','**Debug:** '+lab['debug_task']+'\n','**Completion:** '+lab['completion']+'\n']))
    save(ROOT/'data'/'sources.json',{'schema_version':'1.0.0','checked_on':'2026-11-24','coverage':'bounded verified discovery, not all historical publication','sources':sources})
    save(ROOT/'data'/'catalog.json',{'schema_version':'1.0.0','selection_model':'independent_language_courses','media_policy':'no_video_audio_transcripts','source_reuse_mode':'link_only','content_status':'organized_learning_material_not_app','coverage':'All eligible verified languages in the included discovery records that have an authored profile; not every language ever mentioned by either publisher.','courses':catalog,'expansion_backlog':backlog})
    unmapped=[]
    for s in sources:
        if s.get('eligible',True):
            for lang in s.get('languages',[]):
                if language_id(lang) not in mapping: unmapped.append({'language':lang,'source_id':s['id'],'next_action':'Author and review a course profile; do not silently omit verified instructional coverage.'})
    foundation_gaps=[c['id'] for c in catalog if c['coverage_tier']=='supplemental_only' and not c.get('original_foundation')]
    save(ROOT/'data'/'inventory-gaps.json',{'unmapped_verified_languages':unmapped,'unverified_candidate_languages':backlog,'foundation_material_missing':foundation_gaps,'original_foundations_written':[c['id'] for c in catalog if c.get('original_foundation')],'global_inventory_exhaustive':False,'global_inventory_reason':'Search service unavailable (HTTP 402); bounded direct-resource discovery cannot exhaust both publishers historical catalogs.','remaining_release_work':['Complete historical language inventory if every available language is required','Review exact source selectors and linked binary/notebook assets'] + ([f"Write original foundations or verify full foundation readings for: {', '.join(foundation_gaps)}"] if foundation_gaps else []) + ['Implement remaining original-project invocation adapters and runtime providers beyond Python/JavaScript','Validate the remaining declared toolchains and examples','Deploy learner UI, progress storage and AI provider integration','Review licensing for future hosting/monetization']})
    lines=['# Choose a language\n','Independent foundations-to-capstone courses. Every entry has 8 required milestone projects, 3 optional portfolio projects and 24 distinct lesson sessions. Select one; there is no compulsory career track. HTML/CSS/SQL are accurately labeled non-general-purpose languages.\n','**Important:** This is a bounded, verified-source catalog, not an exhaustive index of every historical freeCodeCamp/MIT language. Read [coverage and gaps](<data/inventory-gaps.json>) before presenting an “all languages” claim.\n','| Choose | Kind | Preparation | Source depth / readiness |\n|---|---|---|---|']
    for c in catalog:
        depth='Substantive written anchor — editorial/runtime review required'
        if c['coverage_tier']=='supplemental_only':
            depth='Supplemental provider — original eight-chapter foundations written; review required' if c.get('original_foundation') else 'Supplemental only — foundation expansion required'
        lines.append(f"| [{c['title']}](<courses/{c['id']}.md>) | {c['language_kind']} | {c['preparation']} | {depth} |")
    lines += ['\n## Source discovery and expansion\n','Candidates without substantive verified written coverage are not displayed as ready courses. This includes languages with only video announcements in the inspected pages. Their authored profiles remain in the authoring input, not the learner catalog. See [inventory gaps](<data/inventory-gaps.json>).\n']
    text(ROOT/'LANGUAGE-CATALOG.md','\n'.join(lines)+'\n')
    print(f'Built {len(catalog)} courses, {len(catalog)*8} required milestones/projects, {len(catalog)*3} optional portfolio projects, {len(catalog)*24} lesson sessions, {len(sources)} sources; {len(unmapped)} verified languages require profiles.')

if __name__=='__main__':
    main()
