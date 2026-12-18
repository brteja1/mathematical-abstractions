# Interval proof outcome

Stage: sdd-acquire-abstractions. Status: verified; retention choice pending.
Supplied requirements: IP-1, IP-2, IP-3, approved by the user.
Assumed requirements: exact initialized integers and the stated finite language.

The local interval library and certificate checker compile. All 23 theorem
audits pass. See ../formal-reasoning/interval-proofs/README.md and its evidence.
No Python source refinement, widening, solver proof, or termination proof is
supplied. No catalog witnesses are registered. See promotion.md for the
prepared retention options. The next handoff is the user's retention choice.

## Promotion

The user approved catalog promotion. The reusable library now has six witness
bindings in Catalog.IntervalDomain. The compiler checks the expected types
and allowed axioms. The checker stays with the task. Python refinement,
widening, solver convergence, and termination remain outside the evidence.
See formal-reasoning/interval-proofs/promotion.md for the scope and checks.
