---
name: compositional-verification
description: Verify that component contracts and their connections imply a system contract, with explicit interference, compatibility and progress obligations.
---

# Compositional Verification

When LHL could help with this task, explicitly ask whether the user wants an LHL-based approach before using it, unless they have already explicitly opted in for this task and scope. Pending or declined means do not use LHL; continue applicable non-LHL work. Carry the choice across skill handoffs without asking again within the accepted scope. Follow the [LHL opt-in and verification guide](../spec-driven-development/references/lhl-verification.md) before any LHL setup, modeling, execution or proof work. General permission to verify software is not LHL consent.

Identify the system boundary, components, shared state, call/event interfaces and scheduler/environment. Retrieve relevant catalog interfaces before choosing a composition rule. Component proofs alone do not establish system behavior.

Write each component's assumptions and guarantees and the system obligations. Map actual carriers, equality, observations, initial states, ownership and operation ordering across boundaries. Establish initial feasibility, wiring/type compatibility, invariant preservation, discharge of each component assumption, and absence of circular assume-guarantee reasoning. An obligation cycle is rejected by the ledger; a legitimate cyclic system needs a separately proved induction/fixed-point rule rather than a circular evidence graph.

Treat interference, shared mutable state, resource exhaustion and error propagation explicitly. Sequential postcondition/precondition matching requires frame and alias conditions; asynchronous composition requires history/message semantics. Component safety does not establish global deadlock freedom, liveness, fairness or timing. Keep each as a separate obligation and use formal-model-checking where appropriate.

Encode dependency edges from a system obligation to every relied-on component obligation. Run interface checks and bounded adverse interleavings when useful; obtain a composition theorem for universal claims. No general composition or frame-rule backend is supplied by this skill. Report missing rules before acquisition or dependent work. Deliver connection mappings, discharged assumptions, evidence and remaining system obligations.

## Catalog and evidence discipline

Read and maintain the [catalog lookup log](../mathematical-tests/references/catalog-lookup-log.md) whenever querying the catalog. Record actual commands, retrieved IDs, target mappings and misses; cover every semantic domain touched, including preserved or copied flags/attributes. Keep indexed rationales for substantive decisions, consistency arguments and tests, linked to requirements, lookups and validation evidence. Deliver the task-local log and carry it through skill handoffs. Read every fetched claim in full using `--view full`; resolve all fetch truncation before relying on results. Never pipe a claim or concept fetch through `head`, `tail` or `cut`. Deliver derivations, consistency arguments and linked evidence under `mathematical-abstractions-formal-reasoning/`; maintain its project memory note and persistent agent-context routing for subsequent modifications.

Read the [shared lifecycle and ledger guide](../spec-driven-development/references/assurance.md) for the executable contract, commands, pilot and limits. Reuse existing target mappings; do not create competing specifications.

Retrieve mathematical facts only through `python3 <catalog>/scripts/catalog.py list --search TERM`, focused `get` sections, `scripts/agent_query.py node ID` or the bounded mathematical-tests helper. Here `<catalog>` is three directories above this skill directory. Follow necessary premises explicitly and resolve all fetch truncation. Do not browse catalog storage or generated exports for facts. Prerequisites and hierarchy confer no axioms or proof evidence.

A catalog miss is an acquisition trigger, not a reason to drop an in-scope obligation or its intended conclusion. Preserve it as pending and unsupported, report the gap, then read and invoke [abstraction-acquisition](../abstraction-acquisition/SKILL.md) without waiting for a separate request to use that skill. Carry its obligation ID and required evidence through acquisition and resume the original workflow after resolution. If acquisition is blocked, retain the obligation and report partial or blocked delivery; do not call the task complete by omitting it. This does not establish the intended conclusion or bypass verification, retention choices or task authorization.

Report required mathematical gaps before acquisition or dependent steps, including searched queries, candidates, mismatch and blocked work. Follow [catalog-use](../mathematical-tests/references/catalog-use.md) and [abstraction-acquisition](../abstraction-acquisition/SKILL.md). A retrieval/backend failure is a tooling blocker: resolve setup first and use a fallback only when the active skill permits it; do not treat it as absent mathematics. Do not silently continue on unsupported assumptions. Preserve provenance and pinned dependencies. Read the [formulation guide](../mathematical-tests/references/formulations.md) only when typed correspondence or witness evidence is needed.
