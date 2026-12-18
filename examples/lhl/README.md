# External LHL array-fill pilot

This pilot is opt-in. Skills must ask before using LHL unless the user has
already explicitly selected it for the task. Running the following command
explicitly selects this pilot:

```sh
make -s -C examples/lhl check
```

Requires Git, Lake and Lean 4.35.0 already installed, plus network access on
first use. This directory is an independent Lake project: `lakefile.toml`
pins the public LHL Git dependency to
`1cd8c69c00f9295cbe2bd82861cafbd2684ea480`; `lake-manifest.json` retains
the resolved dependency. Lake fetches it into ignored `.lake/packages/LHL`.
No separately maintained LHL checkout is needed. The runner checks the manifest,
resolved commit and clean dependency sources, builds `Pilot.lean`, then compiles
it explicitly to print its transitive axioms. Later runs reuse Lake's cache.
The catalog's own Lake project and dependency pins are separate.

To use LHL in another Lean project, copy the `[[require]]` entry into that
project's Lake TOML configuration, use a compatible pinned toolchain, and run
`lake --keep-toolchain update LHL` to generate its manifest. Import the required
LHL modules in your sources. Dependency updates require deliberate revision
review and fresh checks; do not replace the commit with a moving branch.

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
in Lake’s managed checkout; no upstream proof text is vendored here.
