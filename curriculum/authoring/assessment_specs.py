"""Original executable exercise specifications; never derive an oracle from submitted code."""


def fixture(input_value, expected, *tags):
    return {"input": input_value, "expected": expected, "tags": list(tags), "oracle_kind": "json_value"}


TASKS = [
    {"id":"receipt", "milestone":1, "title":"Receipt calculator", "concepts":["values","arithmetic","named results"],
     "contract":"Input is an object with price_cents and quantity: integers in 0..1000000, excluding booleans. Return {subtotal_cents:price_cents*quantity,total_cents:subtotal_cents+100}. The fee applies even to an empty purchase. The platform supplies a solve(input) scaffold; functions/JSON parsing are not assessed in this first arithmetic exercise.",
     "domain":"valid nonnegative bounded integer fixtures only; rejection is not required before branches are taught",
     "cases":[fixture({"price_cents":750,"quantity":3},{"subtotal_cents":2250,"total_cents":2350},"normal"),fixture({"price_cents":750,"quantity":0},{"subtotal_cents":0,"total_cents":100},"zero"),fixture({"price_cents":0,"quantity":9},{"subtotal_cents":0,"total_cents":100},"free-items"),fixture({"price_cents":17,"quantity":4},{"subtotal_cents":68,"total_cents":168},"transfer")]},
    {"id":"duration", "milestone":1, "title":"Duration formatter", "concepts":["integer division","remainder"],
     "contract":"Input {seconds:n}, where n is an integer in 0..86400. Return {hours:whole hours,minutes:remaining whole minutes,seconds:remaining seconds}. Use h=n div3600,m=(n mod3600) div60,s=n mod60. Do not format text or parse user input yet.", "domain":"valid integer fixtures only",
     "cases":[fixture({"seconds":3661},{"hours":1,"minutes":1,"seconds":1},"normal"),fixture({"seconds":0},{"hours":0,"minutes":0,"seconds":0},"zero"),fixture({"seconds":59},{"hours":0,"minutes":0,"seconds":59},"boundary"),fixture({"seconds":3600},{"hours":1,"minutes":0,"seconds":0},"boundary")]},
    {"id":"fare", "milestone":2, "title":"Fare desk", "concepts":["comparisons","exclusive branches","loops","atomic rejection"],
     "contract":"Input is an array of ages. An age must be an integer in 0..120; booleans and non-integers are invalid. If any age is invalid return {error:'invalid_age'} with no partial total. Otherwise return {fares:[...],total_cents:n}: below12 costs200; 12..64 costs500; 65..120 costs300. Preserve array order. Empty input has no fares and total0.", "domain":"arrays of JSON values; validate each age",
     "cases":[fixture([0,11,12,64,65,120],{"fares":[200,200,500,500,300,300],"total_cents":2000},"all-boundaries"),fixture([],{"fares":[],"total_cents":0},"empty"),fixture([11,121],{"error":"invalid_age"},"atomic-rejection"),fixture([True],{"error":"invalid_age"},"type"),fixture([12.5],{"error":"invalid_age"},"type"),fixture([-1],{"error":"invalid_age"},"negative")]},
    {"id":"running-total", "milestone":2, "title":"Running totals", "concepts":["accumulator","loop trace","empty input"],
     "contract":"Input is an array of integers in -1000..1000, length0..100. Return {prefix:[cumulative totals after each element],total:sum}. Do not mutate input. Empty input returns empty prefix and total0.", "domain":"valid integer arrays only",
     "cases":[fixture([2,-1,4],{"prefix":[2,1,5],"total":5},"normal"),fixture([],{"prefix":[],"total":0},"empty"),fixture([0,0],{"prefix":[0,0],"total":0},"zero"),fixture([-2,-3],{"prefix":[-2,-5],"total":-5},"negative")]},
    {"id":"temperature", "milestone":3, "title":"Bidirectional temperature toolkit", "concepts":["functions","return values","numeric tolerance"],
     "contract":"Input {direction:'c_to_f'|'f_to_c',values:[finite numbers]}. Convert each value using c*9/5+32 or (f-32)*5/9. Return the numeric array. Use real/rational division. Absolute tolerance0.000001 applies to every numeric result; order matters. No printing is required.", "domain":"valid direction and finite numbers within -1000..1000",
     "absolute_tolerance":0.000001,
     "cases":[fixture({"direction":"c_to_f","values":[0,100,-40,17.5]},[32,212,-40,63.5],"normal","fraction"),fixture({"direction":"f_to_c","values":[32,212,-40]},[0,100,-40],"inverse"),fixture({"direction":"c_to_f","values":[]},[],"empty")]},
    {"id":"clamp", "milestone":3, "title":"Reusable range clamp", "concepts":["parameters","return","composition"],
     "contract":"Input {minimum:lo,maximum:hi,values:[integers]}; lo<=hi and all numbers are integers in -1000..1000. Return an array where each x is lo if x<lo, hi if x>hi, otherwise x. Write a separate clamp-value function and call it for each value; the structure is reviewed after behavior passes.", "domain":"valid bounded integers; minimum<=maximum",
     "cases":[fixture({"minimum":0,"maximum":10,"values":[-1,0,5,10,11]},[0,0,5,10,10],"boundaries"),fixture({"minimum":3,"maximum":3,"values":[-2,3,9]},[3,3,3],"degenerate-range"),fixture({"minimum":-4,"maximum":-1,"values":[]},[],"empty")]},
    {"id":"tokens", "milestone":4, "title":"Deterministic token frequency", "concepts":["collections","counting","ordering"],
     "contract":"Input is an array of already-tokenized lowercase ASCII words. Return {counts:[[word,count],...],total_tokens:n,unique_tokens:u}; sort words ascending by ASCII order. Empty input returns empty counts and zero totals. Do not mutate input. No unrestricted prose tokenizer is required.", "domain":"arrays length0..100 containing nonempty a..z words",
     "cases":[fixture(["code","learn","code"],{"counts":[["code",2],["learn",1]],"total_tokens":3,"unique_tokens":2},"normal"),fixture([],{"counts":[],"total_tokens":0,"unique_tokens":0},"empty"),fixture(["z","a","z","a","b"],{"counts":[["a",2],["b",1],["z",2]],"total_tokens":5,"unique_tokens":3},"sort","duplicates")]},
    {"id":"stable-unique", "milestone":4, "title":"First-occurrence deduplicator", "concepts":["membership","stable order","no mutation"],
     "contract":"Input is an array of lowercase ASCII words. Return each distinct word once in the order it first appeared. Preserve input; do not sort the result.", "domain":"arrays length0..100 of nonempty a..z words",
     "cases":[fixture(["b","a","b","c","a"],["b","a","c"],"order","duplicates"),fixture([],[],"empty"),fixture(["x","x"],["x"],"one-unique")]},
    {"id":"inventory", "milestone":5, "title":"Invariant-preserving stock model", "concepts":["domain state","invariants","rejection before mutation"],
     "contract":"Input {initial:n,changes:[integers]}. Initial is a valid nonnegative integer. Apply each signed change only if resulting stock is nonnegative. Return {stock:final,rejected_indices:[zero-based change indices]}; zero is accepted. Rejections leave stock unchanged. All integers are in -1000..1000; initial in0..1000.", "domain":"valid bounded integers; business rejection is assessed",
     "cases":[fixture({"initial":3,"changes":[-2,-2,4,-1]},{"stock":4,"rejected_indices":[1]},"state-preservation"),fixture({"initial":0,"changes":[0,-1,1,-1]},{"stock":0,"rejected_indices":[1]},"zero-boundary"),fixture({"initial":5,"changes":[]},{"stock":5,"rejected_indices":[]},"empty")]},
    {"id":"parse-integers", "milestone":6, "title":"Strict integer line parser", "concepts":["grammar","validation","partial errors"],
     "contract":"Input is an array of strings. Each string is valid iff it is an optional '-' followed by one or more ASCII digits with no whitespace, decimal point, or suffix. Leading zeros and -0 are allowed; values lie within -1000000..1000000. Return {values:[accepted numbers],rejected_indices:[zero-based indices]} preserving input order. Reject out-of-range strings too. '+' is not part of this grammar.", "domain":"array of strings, each at most32 characters; process each independently",
     "cases":[fixture(["12","12x","-3",""," 2","+2","001","-0"],{"values":[12,-3,1,0],"rejected_indices":[1,3,4,5]},"grammar","partial-acceptance"),fixture([],{"values":[],"rejected_indices":[]},"empty"),fixture(["1000001","-1000000","١"],{"values":[-1000000],"rejected_indices":[0,2]},"range","ascii-only")]},
    {"id":"intervals", "milestone":7, "title":"Interval regression laboratory", "concepts":["counterexamples","properties","boundary regression"],
     "contract":"Input is an array of pairs of intervals. Each interval is [start,end] with integer0<=start<end<=1440. Return one boolean per pair: half-open [start,end) intervals overlap iff a.start<b.end AND b.start<a.end. Symmetry must hold; touching intervals are not overlapping.", "domain":"valid integer interval pairs only",
     "cases":[fixture([[[540,600],[600,660]],[[540,600],[570,630]],[[570,630],[540,600]]],[False,True,True],"adjacency","symmetry"),fixture([[[0,1440],[10,20]],[[10,20],[10,20]]],[True,True],"containment","identical"),fixture([],[],"empty")]},
    {"id":"search", "milestone":8, "title":"Independent ranked index", "concepts":["decomposition","counting","stable tie-breaking"],
     "contract":"Input {documents:[{id,tokens}],query:word}. IDs are nonempty unique lowercase ASCII words; tokens/query are lowercase ASCII words. Return {matches:[{id,count}],total_occurrences:n,documents_matched:u}. Include only documents with positive query frequency; order descending frequency, then ascending ASCII ID. Do not mutate documents. Parsing unrestricted text is not required.", "domain":"valid unique document IDs, arrays length0..100",
     "cases":[fixture({"documents":[{"id":"b","tokens":["code"]},{"id":"a","tokens":["code","code"]}],"query":"code"},{"matches":[{"id":"a","count":2},{"id":"b","count":1}],"total_occurrences":3,"documents_matched":2},"ranking"),fixture({"documents":[{"id":"b","tokens":["x"]},{"id":"a","tokens":["x"]}],"query":"x"},{"matches":[{"id":"a","count":1},{"id":"b","count":1}],"total_occurrences":2,"documents_matched":2},"tie-break"),fixture({"documents":[],"query":"code"},{"matches":[],"total_occurrences":0,"documents_matched":0},"empty")]},
]


def build_task_bank():
    return {"schema_version":"1.0.0", "authorship":"original_fluffycode", "supported_execution_languages":["python","javascript"], "transport":"json_function_v1", "tasks":[{**task,"preserves_input":task['id'] in ('running-total','tokens','stable-unique','search')} for task in TASKS]}
