# Implementation mapping v1

Scope: both implementations of [spec.md](spec.md), clauses S1–S7. The contract
is an agent-chosen experiment. This mapping is supporting documentation, not
additional runtime code. Both variants use Python's standard library only.

## Catalog baseline and retrieval

- Checkout revision: `e03ef753d7f5709034efd9752ea9cc3767296a5f`.
- `concepts/Monoid.md` SHA-256:
  `8ef142f46248f42be6418c4ad068144eae9aec7d2e62fa795c32516e18401269`.
- Retrieval: standard-library `catalog.py check` followed by bounded
  ONTFS/SPARQL `query.py interface Monoid --sections operations --limit 6
  --max-chars 6000` and `query.py claims Monoid --kind axiom --limit 5
  --max-chars 6500`. All responses were complete, with `truncated: false` and
  `needsLargerBudget: false`.
- Projection input SHA-256:
  `a14ad4c82c1c589682e9344a9737e19ea6c7eee8cc939cf5a5a7ea56dc2be49a`.
- Existing unrelated `deps/ONTFS` worktree changes were preserved. No catalog,
  projection, dependency pin or Lean source was changed.

## Concrete interpretation

The carrier is `M = {(0,0)} ∪ {(n,t) | n ∈ positive integers, t ∈ integers}`.
Every member represents some finite sequence of integer readings. Concrete
equality observes `(count, total)` rather than object identity. Baseline stores
a tuple; guided stores a frozen `Summary` dataclass. Their abstraction functions
are tuple identity and field projection respectively.

`merge((n,t),(m,u)) = (n+m,t+u)` and `empty() = (0,0)`. Closure, identity and
associativity follow editorially from exact integer addition; this is not a
compiled refinement proof. No inheritance from prerequisites is assumed.
Commutativity is not required by the selected monoid contract. Idempotence is
explicitly false in general. `summarize` folds readings into this carrier;
`mean` is an observer outside the monoid operation.

Only valid inputs are promised. Neither type annotation nor frozen dataclass
validates the invariant at construction. There is no runtime validation in
either variant. Integers have no fixed-width overflow; `Fraction` avoids
rounding. Inputs and prior summaries are not mutated. Resource exhaustion,
invalid input behavior and concurrency are excluded equally by S1/S2/S7.

## Selected records and provenance limits

All IDs below have prefix `urn:csabs:`.

| Record | Interpretation | Provenance retained |
| --- | --- | --- |
| `concept/Monoid` | Valid summary carrier and identity/composition interface | Existing `source/mathlib-group` link; not independently reconsulted for this experiment |
| `operation/monoid-product` | `merge(left, right)` | Retrieved operation has no direct citation; no new provenance claim |
| `axiom/Monoid-closed-carrier` | Valid inputs yield valid summary state | `legacy-source-missing`; editorial, not machine-proved |
| `axiom/Monoid-associative` | Regrouping merges preserves observed fields | `legacy-source-missing`; editorial, not machine-proved |
| `axiom/Monoid-identity` | Empty summary is a two-sided identity | `legacy-source-missing`; editorial, not machine-proved |

The alternative existing `axiom/monoid-identity` record was returned by the
query but is not a separate obligation here. Tests do not repair citation gaps.
The independent software oracle is S1–S7, not the graph alone. No Lean witness
or formal proof is relied on.

## Obligations and API mapping

| ID | Clauses / catalog records | Both variants' API / observations | Evidence |
| --- | --- | --- | --- |
| O1 | S1/S2/S7 | `Summary`; valid caller-constructed states; tuple or fields | Inspection plus exact large-integer tests; invalid inputs excluded |
| O2 | S3; `Monoid-identity` | `empty()` observes `(0,0)` | Empty and two-sided identity assertions |
| O3 | S4; `monoid-product` | `summarize(iterable)`; independent `len`/`sum` oracle | Exhaustive short inputs, single-use iterators, partition checks |
| O4 | S5; three selected axioms | `merge`; field equality, invariant, prior input observations | Bounded associativity/closure/identity, partition, duplicate and no-mutation checks |
| O5 | S6 | `mean`; exact `Fraction` or `None` | Independent oracle, unequal batch sizes and cancellation |

Tests in [test_summaries.py](test_summaries.py) annotate obligation IDs and
catalog claims. The `observe` and `make_summary` adapters expose the declared
abstraction functions and valid constructors; they contain no merge logic.
Successful returns, not Python allocation/termination guarantees, are tested.

## Decisions and evidence

The named immutable record is a representation choice consistent with the
contract, not a requirement implied by Monoid. Module-level functions and
domain names are retained in both variants. There is no generic algebra
framework, inheritance hierarchy, runtime graph lookup or added dependency.
No unresolved semantic decisions remain within the declared scope.

[evidence.txt](evidence.txt) records execution, versions and source hashes.
Finite tests support the listed obligations within their input bounds; they
do not prove universal conformance or establish human readability.
