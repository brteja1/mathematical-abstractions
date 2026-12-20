# Replay implementation traces against the model

Use this guide when recorded implementation behavior is used to check model
correspondence. Reuse the task mapping and evidence formats. Record the source
revision, model/configuration, initial-state conditions, logging scope and event
order. Preserve thread/process identity and relevant inputs, outputs and state.
Do not infer a total concurrent order from timestamps without justification.

Map recorded events and observed states to model actions and states. Check that
the initial observation has a permitted initial-state explanation and that the
observed sequence has a consistent model path. For nondeterministic models,
retain possible states or justify the chosen path; failure of one arbitrary path
is not rejection of all paths. Include observed outcomes, not only action names.

State how unobserved internal steps are handled. Identity mapping, explicit
stuttering or internal paths need a justified observation relation. Base LTS
actions are observable, including tau; do not silently hide them or accept any
missing event as stuttering. Missing observations, unknown mappings and incomplete
search are gaps, not automatic passes or demonstrated implementation defects.

Retain the raw trace, mapping, replay command/method, configuration, result and
first unmatched event/state when found. Explain whether rejection identifies a
source violation, a model/mapping defect or an instrumentation gap. Preserve the
consistent prefix and diagnostic details; distinguish an exhausted search from
a timeout or partial search. Never repair a trace to obtain a passing result.

For example, stipulate an empty-queue model that forbids successful removal.
A justified trace showing empty initial state followed by successful removal
must fail replay. If logging may omit an intervening enqueue, the same record
is insufficient to demonstrate a source violation. This is a documentary example,
not an executed replay or a claim about every queue API.

Successful finite replay supports compatibility of the recorded observations
with the selected model only. It does not prove universal implementation
refinement, completeness of logging, fairness or liveness. Report coverage gaps
when needed traces are unavailable. This guide mandates no new backend,
instrumentation system or fixed trace count.
