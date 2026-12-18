# Integer-reading summaries, contract v1

This is a deliberately small, agent-chosen experimental contract, not an
existing product requirement. Both implementations must satisfy the same clauses.

- **S1 — Inputs:** accept any finite iterable of Python integers, excluding
  booleans. Negative readings and arbitrarily large integers are permitted.
  Callers supply valid inputs; runtime validation is outside this example.
- **S2 — Summary:** expose the number of readings and their exact integer total.
  Valid summary states are `(0, 0)` or `(count, total)` with positive integer
  `count` and arbitrary integer `total`. Callers constructing summaries directly
  must respect this invariant. Equality observes the two integer fields.
- **S3 — Empty:** `empty()` represents zero readings with total zero.
- **S4 — Accumulation:** `summarize(readings)` consumes the iterable once and
  returns its count and total. It retains no reference to the readings.
- **S5 — Merge:** `merge(left, right)` returns the summary of the combined
  readings without changing either input. Merging must be associative and have
  `empty()` as a two-sided identity. Inputs may contain repeated readings;
  merging a summary with itself doubles its count and total.
- **S6 — Mean:** `mean(summary)` returns an exact `fractions.Fraction` for a
  nonempty summary and `None` for the empty summary.
- **S7 — Execution:** operations are deterministic and sequential. There is no
  fixed-width overflow or rounding. Ordinary allocation failures and iterators
  that raise or never terminate are outside the contract. Concurrent mutation
  of an input iterable is outside scope.

The public function names and behavior are shared; representation types differ.
No catalog or ONTFS runtime dependency is allowed in either implementation.
