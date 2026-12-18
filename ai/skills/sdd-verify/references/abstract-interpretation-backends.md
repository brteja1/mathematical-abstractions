# Backend evidence interface

Use a native analyzer, certificate checker, theorem prover, or a combination.
No particular command, file format, or prover is required. Map native artifacts
to this interface. A backend name or zero exit status does not establish proof.

| Input | Required content |
| --- | --- |
| Contract | Requirements, admitted inputs, safety predicates, semantic profile and exclusions |
| Mapping | Source/model hashes, language/runtime identity, construct mappings and correspondence gaps |
| Domain | Carrier, order, concretization, bottom/top, joins, transfers, assumptions and catalog IDs |
| Candidate | Invariants or certificate, node/edge IDs, solver settings and limits |
| Evidence request | Expected propositions or check conditions, evidence kind, trust policy and scope |

| Output | Required content |
| --- | --- |
| Obligations | Per-ID supported, violated, inconclusive or unsupported result and diagnostics |
| Evidence | Commands, inputs, versions, raw output, exit status and bounds |
| Proofs | Reviewed expected types, compilation, assumption audits, premise and semantic mappings |
| Defects | Admitted input, observations, trace, replay command and source/model distinction |
| Dependencies | Shared solver/checker code, trusted components, semantics and fingerprints |
| Handoff | Stage outcome, gaps, database dependencies and next action |

Review universal model soundness separately from certificate acceptance.
For proofs, independently review the expected proposition. Compile it and audit
assumptions under the selected trust policy. For trusted analyzers, state which
soundness conditions are trusted. Finite tests cannot replace universal evidence.
Keep external proofs at their actual evidence kind. If the assurance runner has
no supported admission profile, record the admission gap. This interface does
not add a proof profile or bypass the existing admission gates.

Check adapter boundaries: numeric encodings, variable/node identities, empty
states, infinite bounds, malformed data, unsupported features and failed commands.
An adapter can reject a valid task. Retain the obligation and select another
backend or report it blocked. Differential tests give bounded correspondence.
