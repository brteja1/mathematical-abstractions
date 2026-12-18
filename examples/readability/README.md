# Readability experiment: integer-reading summaries

Created 2026-11-14. Compare [baseline.py](baseline.py) and [guided.py](guided.py)
against the same [contract](spec.md). The guided variant has an explicit
[catalog-to-API mapping](mapping.md). Run the shared checks from the repository
root, with Python 3.10 or newer and no third-party packages:

```sh
python3 -m unittest discover -s examples/readability -p 'test_*.py' -v
```

## What this demonstrates

Both versions are intentionally reasonable code. Both expose `empty`,
`summarize`, `merge` and `mean`, use the same arithmetic and have the same
specified behavior. The baseline has a typed tuple and an explanatory comment.
The guided version uses an immutable named record: callers and merge logic
can say `summary.count` and `summary.total` rather than using positions.

The catalog helped identify composition, empty identity and regrouping
obligations. Choosing named fields is an additional readability decision;
the mathematics does not force that representation. A short readability
contract for this trial is: use domain names, make state fields explicit,
keep composition simple, preserve existing API conventions and avoid an
abstraction whose callers are harder to read. Both variants share most of
these choices. The dataclass costs extra declarations and another type to
learn, which may be unnecessary for such a small component.

This is an illustrative paired example authored by the same assistant after
catalog inspection, not independent model generations with/without catalog
access. It cannot isolate an infrastructure effect from ordinary naming,
typing, documentation or author choices. There are no human timings or
readability scores. [evidence.txt](evidence.txt) records behavioral checks only.

## Reader tasks

For an informal trial, read one implementation and the common contract first,
without opening the mapping, tests or answer key. Record answers, elapsed time
and confidence before looking at the other version. The same reader will learn
from the first variant, so this is a usability exercise, not a controlled study.

1. Explain the state representation and the result of an empty input.
2. Summarize `[0]` and `[20, 20]` separately, merge the results, and explain
   whether processing both batches together changes the mean.
3. Review a proposed optimization: replace the combined mean with the simple
   average of the two batch means. Identify a failing input and the reason.
4. Plan a change to also expose the maximum reading. Identify the fields,
   empty-case convention, accumulation, merge and tests that must change.

Record results in a table; leave unperformed tasks blank:

| Variant | Task | Answer correct? | Seconds | Confidence (1–5) | Notes |
| --- | --- | --- | --- | --- | --- |
| | | | | | |

For stronger evidence, generate multiple components with the same model,
base prompt and resource budgets, randomly assigning catalog access. Give
independent readers equivalent contracts and documentation, conceal variant
labels, and counterbalance assignment. Measure correct explanations, defect
detection and successful edits alongside time. Track code/documentation size
and dependencies as costs, not substitutes for readability. Separate the
effect of named types from the effect of catalog access. This protocol has
not been executed.

<details>
<summary>Answer key and suggested change checks</summary>

1. State contains count and total; valid empty state is `(0,0)`, whose mean
   is `None`. Type annotations do not enforce valid constructor inputs.
2. The summaries observe `(1,0)` and `(2,40)`. Merge gives `(3,40)`, whose
   exact mean is `40/3`, equal to processing `[0,20,20]` together.
3. The simple average of means gives `10` instead of `40/3` because batch
   sizes differ. An empty batch also needs an explicit convention. Keeping
   count and total avoids averaging already-divided values.
4. One compatible extension adds `maximum: int | None`, with `None` only
   for empty summaries. Accumulation updates it; merge ignores the empty
   operand's `None` and takes the larger nonempty maximum. Avoid a zero
   sentinel, which fails on all-negative readings. Add empty, negative,
   partition, associativity and identity checks, and update the mapping and
   representation invariant. This extension is a task, not implemented here.

</details>
