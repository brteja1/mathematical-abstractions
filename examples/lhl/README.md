# External LHL array-fill pilot

Run `make -s -C examples/lhl check LHL_ROOT=/path/to/leanified-hoare-logic`
from the repository root. Requires Lake and Lean 4.35.0 already installed,
and a clean LHL checkout at `1cd8c69c00f9295cbe2bd82861cafbd2684ea480`.
The runner refuses other revisions and local edits. It copies sources into a
temporary directory, builds the two imported modules, compiles `Pilot.lean`,
and prints its transitive axioms. Build caches in the original checkout are
not reused. No dependency is added to the catalog's Lake project.

The upstream `LHL/WP/Example.lean` fills array `a` of length `n` with `v`,
then guards the last-cell assertion with `0 < n`. Its spec admits `n >= 0`
and requires every cell to equal the initial `v`. The invariant preserves
scalars, length, index bounds and the initialized prefix. `Pilot.lean` reuses
`fill_ok` and applies `programProvable_iff_holds` to expose `Holds`.

This is a compile/reproducibility experiment using an existing proof, not a
new independently reviewed proof. The axiom listing must be inspected for
`sorryAx` or unexpected project axioms before reporting verification. A zero
exit code alone is insufficient. `Holds` gives LHL safety and partial
correctness; it does not prove termination, fairness, or a C/Python translation.
The empty array case is in the contract. Operational examples and mutation
experiments remain future work and are not claimed as executed here.

See the [shared skill guide](../../ai/skills/spec-driven-development/references/lhl-verification.md)
for semantic mapping and admission limits. LHL source/license attribution stays
in the external checkout; no upstream proof text is vendored here.
