# Contracts for trusted calls

Use this guide when a design or refinement claim relies on an external call.
Add the details to the existing implementation mapping; keep requirement and
obligation IDs. Record only calls relevant to the claim, not every dependency.

For each such call, record:

- Callee/API identity and version or source hash; mark unavailable identity data.
- Preconditions, allowed outputs, error outcomes and relevant side effects.
- Call-site evidence that required preconditions hold, and how the wrapper handles
  outputs, errors and effects under its own contract.
- The reason for trusting the callee contract, such as consulted documentation,
  inspected source or scoped verification evidence. Label assumptions explicitly.
- Dependent guarantee IDs, available test/proof links, scope limits and gaps.

A model or downstream proof does not establish the callee contract or the wrapper's
handling of failures. Tests and review retain their evidence kinds; they do not
become universal proofs. Keep required missing evidence blocked under the existing
workflow. Reopen dependent mappings and evidence when the relied-on contract,
version, configuration or assumption changes. Reuse current evidence formats;
this guide adds no proof profile or obligation to verify all dependency internals.

For example, if a wrapper promises to reject malformed input by calling a parser,
record which parser/version is used, its assumed rejection/error behavior and
relevant effects, why that contract is trusted, and which wrapper guarantee relies
on it. Link available rejection tests or proofs and mark what they do not cover.
A proof about processing a successfully parsed value does not prove rejection of
malformed input. This is a conditional example, not a claim about a real parser.
