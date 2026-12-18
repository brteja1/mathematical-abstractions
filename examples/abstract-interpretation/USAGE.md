# Integer pilot usage

Use this method for safety checks on small integer control-flow graphs.
Read the program contract before analysis. State the concrete carrier, initial
states, transition rules, assertions, and numeric semantics.
Use catalog queries for `AbstractInterpretation` and `IntervalDomain` operations.
Retrieve further claims only when an obligation needs them.

The prototype is [analyzer.py](analyzer.py).
It accepts JSON with `initial`, `entry`, and `nodes`. Each variable has an interval
`[lower, upper]`. A null bound means infinity. All variables must have an initial
value. The language has exact mathematical integers. It has no overflow, memory,
exceptions, calls, or concurrency. Reject unsupported source semantics.

Nodes support these forms:

```json
{"op":"assign", "var":"x", "expr":["const",0], "next":"end"}
{"op":"assign", "var":"x", "expr":["add","x",1], "next":"end"}
{"op":"branch", "var":"x", "bound":10, "yes":"left", "no":"right"}
{"op":"assert", "var":"x", "bound":10, "next":"end"}
{"op":"halt"}
```

A branch tests `var <= bound`. The other edge tests `var > bound`.
An assertion failure stops execution with a fault. Only the successful assertion
path has a successor. A certificate must also exclude failure at that node.
A null node state means unreachable. It does not mean unknown or top.

Let the LLM select the domain and propose intervals. Use the checker to check:

1. The entry interval contains every admitted initial state.
2. Each abstract successor is contained in the destination interval.
3. Every assertion holds throughout its node interval.

Run the prototype from the catalog root:

```sh
python3 examples/abstract-interpretation/analyzer.py program.json
python3 examples/abstract-interpretation/analyzer.py program.json --certificate invariants.json
make -s -C examples/abstract-interpretation check
```

The solver uses joins and a finite round limit. It has no widening. The checker
checks closure again and does not trust solver convergence. An LLM can supply
unbounded intervals when finite iteration does not converge. Reject a certificate
if any obligation fails. Keep all diagnostics and rejected candidates.

Report `safe` only after certificate acceptance. Report `concrete-defect` only
with an admitted input and a replayable assertion-failure trace. Report
`possible-defect` for failed checks without a concrete failure. Report
`unsupported` for semantics outside the language. A round limit or interpreter
step limit is inconclusive. A bounded pass is not a safety proof. Safety does
not establish termination or required outputs.

Write the model-to-source mapping in the stage outcome. Check this mapping in
sdd-review. Export concrete failures to sdd-test as regression inputs. Fingerprint
the model, source, certificate, checker, and interpreter for sdd-maintain.
The Python checker and its transfer rules are trusted software. The solver and
checker share those rules. Tests provide bounded evidence; no compiled soundness
proof or host-source refinement is supplied.

Keep evaluation cases and expected results out of test-writing sessions. Compare
matched baseline and treatment sessions before claiming better LLM reasoning.
Use the same tasks, contracts, tools, and budgets; vary only method guidance.
Measure false safety results, concrete defect detection, inconclusive results,
unsupported cases, and cost. The included same-author functional evaluation does
not measure this effect. Expand domains only after a recorded failure needs them.
