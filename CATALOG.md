# Catalog navigation

This is a maintained subject guide to the current mathematical-abstractions catalog. The table gives representative existing records, not an exhaustive inventory or a list of planned additions. Each record defines its own semantic profile, assumptions and limitations.

Authoritative concept records live in the marked JSON blocks in [`concepts/`](concepts/). Shared vocabulary and sources live in [`data/shared.json`](data/shared.json). The CLI reads these sources directly; generated indexes and projections may need rebuilding.

## Find current records

- Use [`CONCEPTS.md`](CONCEPTS.md) for the complete generated concept index. Run `make markdown` after cloning or changing records to regenerate it and the offline viewer.
- Use the [interactive atlas](https://brteja1.github.io/mathematical-abstractions/) for subject, specialization and dependency navigation. Its hosted contents reflect the last deployment.
- Use [`docs/README.md`](docs/README.md) for topic and tooling guides, [`README.md`](README.md) for repository usage, and [`docs/IMPORTED_SCHEMA.md`](docs/IMPORTED_SCHEMA.md) for record fields and RDF queries.

Query the current records without building or installing ONTFS:

```sh
python3 scripts/catalog.py list --search polynomial
python3 scripts/catalog.py list --category user-interface
python3 scripts/catalog.py get DatabaseRelation --sections operations
python3 scripts/agent_query.py node urn:csabs:concept/QuorumSystem
```

Search matches record names; category queries include descendant subjects. Retrieve only the definitions, operations and claims needed for a task. Subject membership, prerequisites and specialization links do not automatically confer axioms.

## Subject map

| Area | Representative records | Guides |
| --- | --- | --- |
| Foundations and types | [Set](concepts/Set.md), [Relation](concepts/Relation.md), [Function](concepts/Function.md), [ProductType](concepts/ProductType.md), [QuotientType](concepts/QuotientType.md) | [Foundational data models](docs/FOUNDATIONAL_DATA_MODELS.md) |
| Logic and proof | [FirstOrderFormula](concepts/FirstOrderFormula.md), [FirstOrderNaturalDeduction](concepts/FirstOrderNaturalDeduction.md), [ModalLogic](concepts/ModalLogic.md), [HoareTriple](concepts/HoareTriple.md) | [Logic](docs/LOGIC.md) |
| Algebra and category theory | [Group](concepts/Group.md), [Polynomial](concepts/Polynomial.md), [MultivariatePolynomial](concepts/MultivariatePolynomial.md), [Category](concepts/Category.md), [NaturalTransformation](concepts/NaturalTransformation.md) | [Concept index](CONCEPTS.md) |
| Order and fixed points | [PartialOrder](concepts/PartialOrder.md), [CompleteLattice](concepts/CompleteLattice.md), [GaloisConnection](concepts/GaloisConnection.md), [FixedPoint](concepts/FixedPoint.md) | [Concept index](CONCEPTS.md) |
| Combinatorics | [WeakComposition](concepts/WeakComposition.md), [MultinomialCoefficient](concepts/MultinomialCoefficient.md), [PigeonholePrinciple](concepts/PigeonholePrinciple.md) | [Concept index](CONCEPTS.md) |
| Measure, probability and statistics | [MeasureSpace](concepts/MeasureSpace.md), [ConditionalProbability](concepts/ConditionalProbability.md), [MultinomialDistribution](concepts/MultinomialDistribution.md), [Median](concepts/Median.md) | [Statistics](docs/DESCRIPTIVE_STATISTICS.md) |
| Stochastic processes | [MarkovChain](concepts/MarkovChain.md), [Martingale](concepts/Martingale.md), [StoppingTime](concepts/StoppingTime.md) | [Stochastic processes](docs/STOCHASTIC_PROCESSES.md) |
| Linear algebra and geometry | [TensorProduct](concepts/TensorProduct.md), [SVD](concepts/SVD.md), [EuclideanLattice](concepts/EuclideanLattice.md), [SmoothManifold](concepts/SmoothManifold.md) | [Matrix decompositions](docs/MATRIX_DECOMPOSITIONS.md); [geometric lattices](docs/GEOMETRIC_LATTICES.md) |
| Numeric and machine arithmetic | [FixedWidthSignedInteger](concepts/FixedWidthSignedInteger.md), [FloatingPointType](concepts/FloatingPointType.md), [SaturatingInteger](concepts/SaturatingInteger.md) | [Concept index](CONCEPTS.md) |
| Collections, graphs and trees | [Multiset](concepts/Multiset.md), [Multimap](concepts/Multimap.md), [DisjointSet](concepts/DisjointSet.md), [DirectedMultigraph](concepts/DirectedMultigraph.md), [BTree](concepts/BTree.md) | [Foundational data models](docs/FOUNDATIONAL_DATA_MODELS.md) |
| Data modelling and retrieval | [DatabaseRelation](concepts/DatabaseRelation.md), [BagRelation](concepts/BagRelation.md), [RDFDataset](concepts/RDFDataset.md), [BM25FTS5](concepts/BM25FTS5.md) | [Relational algebra](docs/RELATIONAL_ALGEBRA.md); [SKOS](docs/SKOS.md) |
| Languages and computation | [DFA](concepts/DFA.md), [NFA](concepts/NFA.md), [ContextFreeGrammar](concepts/ContextFreeGrammar.md), [TuringMachine](concepts/TuringMachine.md) | [Concept index](CONCEPTS.md) |
| Behavior and refinement | [LabelledTransitionSystem](concepts/LabelledTransitionSystem.md), [Bisimulation](concepts/Bisimulation.md), [TranslationRefinement](concepts/TranslationRefinement.md), [LinearTemporalLogic](concepts/LinearTemporalLogic.md) | [Program structures](docs/PROGRAM_STRUCTURES.md) |
| Concurrency and distributed systems | [Mutex](concepts/Mutex.md), [Linearizability](concepts/Linearizability.md), [ConsistentCut](concepts/ConsistentCut.md), [QuorumSystem](concepts/QuorumSystem.md) | [Concept index](CONCEPTS.md) |
| Object-oriented and cooperative execution models | [ObjectHeap](concepts/ObjectHeap.md), [BehavioralSubtyping](concepts/BehavioralSubtyping.md), [AsymmetricCoroutine](concepts/AsymmetricCoroutine.md), [CooperativeScheduler](concepts/CooperativeScheduler.md) | [Object-oriented models](docs/OBJECT_ORIENTED_MODELS.md); [coroutines](docs/COROUTINES.md) |
| Generic programming | [GenericSignature](concepts/GenericSignature.md), [TemplateSubstitution](concepts/TemplateSubstitution.md), [JavaWildcardCapture](concepts/JavaWildcardCapture.md), [VHDLGenericElaboration](concepts/VHDLGenericElaboration.md) | [Generic programming](docs/GENERIC_PROGRAMMING.md); [template metaprogramming](docs/TEMPLATE_METAPROGRAMMING.md) |
| Compiler transformations | [SSAForm](concepts/SSAForm.md), [MemorySSA](concepts/MemorySSA.md), [LLVMPoisonSemantics](concepts/LLVMPoisonSemantics.md), [TranslationValidation](concepts/TranslationValidation.md) | [Compiler obligations and limits](docs/COMPILER_TRANSFORMS.md) |
| Information theory and coding | [ShannonEntropy](concepts/ShannonEntropy.md), [ChannelCapacity](concepts/ChannelCapacity.md), [RateDistortion](concepts/RateDistortion.md), [LinearBlockCode](concepts/LinearBlockCode.md) | [Information theory](docs/INFORMATION_THEORY.md) |
| Cryptography | [AESGCM](concepts/AESGCM.md), [RSA](concepts/RSA.md), [ECDH](concepts/ECDH.md), [LWE](concepts/LWE.md) | [Cryptography](docs/CRYPTOGRAPHY.md) |
| Fuzzy logic | [FuzzySet](concepts/FuzzySet.md), [TNorm](concepts/TNorm.md), [ResiduatedFuzzyLogic](concepts/ResiduatedFuzzyLogic.md) | [Fuzzy logic](docs/FUZZY_LOGIC.md) |
| User-interface models | [ModelViewController](concepts/ModelViewController.md), [ModelViewUpdate](concepts/ModelViewUpdate.md), [WidgetTree](concepts/WidgetTree.md), [UILayoutBox](concepts/UILayoutBox.md) | [Concept index](CONCEPTS.md) |

## Coverage and proof boundaries

[`COVERAGE.md`](COVERAGE.md), regenerated by `make` or `make coverage-report`, reports recorded interfaces and claims. Counts and documented axiom bases do not establish mathematical completeness. Topic guides and individual records state narrower profiles and remaining gaps; a topic name in this table does not promise every conventional variant.

Readable formulations and editorial proof sketches are distinct from executable proofs. [`lean/README.md`](lean/README.md) explains model bindings, partial interfaces and registered witnesses; only fresh compiler and axiom-audit evidence supports a verified witness. Neither an abstract witness nor catalog validation proves correctness of a concrete implementation or compiler pass.

For additions, search existing records first and follow the source-provenance and validation requirements in [`AGENTS.md`](AGENTS.md). Discovery indexes and identity links are not evidence for a specific axiom or theorem. There is no separate exhaustive backlog in this file; inspect the relevant records and guides before proposing an extension.
