# Required algorithm labs

## Linear search, sorted search and honest cost accounting

Implement linear membership on an arbitrary integer sequence, and binary membership on an ascending, strictly increasing sequence. Return a boolean and preserve the input. Sequences have 0–64 integers in 0–1000000; targets are integers in -1–1000001. Sortedness is a stated precondition of binary search, not a hidden rejection requirement.

Linear search checks successive elements and needs no ordering. Binary search compares the midpoint and discards the half that cannot contain the target; the interval shrinks each time. Its sorted-input precondition is essential. A single unsorted lookup may favor linear search because sorting has a cost. For many lookups, compare sorting once plus all binary searches with repeated linear scans. Worst-case comparison counts grow as O(n) versus O(log n); comparison sorting usually adds O(n log n). Fast midpoint access requires a random-access representation; linked-list indexing can erase the time advantage. With unsigned indices, handle empty input before subtracting one or use half-open bounds. These growth rates do not promise wall-clock speed on tiny arrays.

**Language-neutral pseudocode:**

```text
low = 0; high = length(values) - 1
while low <= high:
    middle = floor((low + high) / 2)
    if values[middle] == target: return true
    if values[middle] < target: low = middle + 1
    else: high = middle - 1
return false
```

**Worked trace:** Find 6 in [8,3,6,1]: linear search inspects 8,3,6. Sort an independent copy to [1,3,6,8]; binary search inspects 3,6 using the lower midpoint. The two binary probes exclude sorting cost. Never binary-search the unsorted original or mutate it to conceal preprocessing.

**Predict and test:**

```json
[
  {
    "input": {
      "values": [],
      "target": 6
    },
    "expected": false,
    "expected_binary_probes": []
  },
  {
    "input": {
      "values": [
        1,
        3,
        6,
        8
      ],
      "target": 6
    },
    "expected": true,
    "expected_binary_probes": [
      3,
      6
    ]
  },
  {
    "input": {
      "values": [
        1,
        3,
        6,
        8
      ],
      "target": 2
    },
    "expected": false,
    "expected_binary_probes": [
      3,
      1
    ]
  },
  {
    "input": {
      "values": [
        1,
        3,
        6,
        8
      ],
      "target": 1
    },
    "expected": true,
    "expected_binary_probes": [
      3,
      1
    ]
  },
  {
    "input": {
      "values": [
        1,
        3,
        6,
        8
      ],
      "target": 8
    },
    "expected": true,
    "expected_binary_probes": [
      3,
      6,
      8
    ]
  },
  {
    "input": {
      "values": [
        1,
        3,
        6,
        8
      ],
      "target": 9
    },
    "expected": false,
    "expected_binary_probes": [
      3,
      6,
      8
    ]
  }
]
```

**Debug:** Replace low=middle+1 with low=middle. Trace values=[1,3], target=3: middle stays0, so the loop fails to shrink. Restore the strict progress step; rerun empty, absent and both endpoint cases. Use a bounded trace or sandbox timeout instead of an uncontrolled infinite loop.

**Completion:** Predict every boolean and midpoint trace, implement both searches, demonstrate the non-shrinking mutant, and justify a strategy for one lookup versus 100 lookups. Probe traces assess this supplied algorithm; accept other correct membership algorithms without requiring identical internal traces. Runtime automation for this lab is not yet enabled.
