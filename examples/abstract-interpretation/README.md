# Integer analysis pilot

This example implements one exact-integer control-flow language.
The [shared method](../../ai/skills/sdd-verify/references/abstract-interpretation.md)
is language-neutral. Read [USAGE.md](USAGE.md) for this pilot's JSON syntax.

Run `make -s -C examples/abstract-interpretation check` for Python tests and the
same-author 40-case evaluation. These cases do not measure LLM efficacy.
The solver and checker share abstract transfer rules. The separate concrete
interpreter supplies bounded failure traces. The Python code remains trusted.

## Optional Lean comparison

Use the repository's existing pinned Lean environment. Run:

```sh
make -s -C examples/abstract-interpretation check-proof
```

`Checker.lean` retains the previously checked task-local endpoint model.
It proves that an accepted certificate excludes assertion faults in its concrete
transition model. The command compiles its reviewed soundness statement and
runs the catalog axiom audit. It also checks 63 Python/Lean certificate decisions.
The cases include initial coverage, closure and assertion mutations, constant
assignments, and unbounded nonterminating loops. A safe loop need not terminate.

The adapter accepts exactly one variable and no bottom node certificates.
This restriction avoids silently equating the Python bottom representation
with the Lean product representation. Unsupported adapter inputs are rejected.
The model supports more variables; that does not extend adapter coverage.
The output directory contains generated Lean checks, input hashes and raw logs.
Set `PROOF_ARGS=--output=/absolute/path` to retain them at a chosen location.

The comparison provides bounded decision agreement. It does not prove Python
source refinement, translator correctness, solver correctness, termination,
source-language portability, or improved LLM results. The general workflow can
use other languages, domains and backends without this example.
