"""Actual Lean rejection tests, enabled by make test-lean after a fresh build."""
import os
from pathlib import Path
import subprocess
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
LEAN = ROOT / 'lean'


@unittest.skipUnless(os.environ.get('CATALOG_TEST_LEAN') == '1', 'run make test-lean for compiler rejection tests')
class LeanProofRejectionTests(unittest.TestCase):
    def compile(self, body):
        with tempfile.NamedTemporaryFile(mode='w', suffix='.lean', dir=LEAN / '.lake') as stream:
            stream.write('module\nimport Catalog\nimport Catalog.Audit\n' + body)
            stream.flush()
            return subprocess.run(['lake', 'env', 'lean', stream.name], cwd=LEAN,
                                  text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)

    def test_axiom_cannot_impersonate_a_theorem(self):
        result = self.compile('axiom forged : True\n#catalog_witness forged\n')
        self.assertNotEqual(result.returncode, 0)
        self.assertIn('must be theorem declarations', result.stdout)

    def test_admitted_proof_is_rejected(self):
        result = self.compile('theorem admitted : True := by sorry\n#catalog_witness admitted\n')
        self.assertNotEqual(result.returncode, 0)
        self.assertIn('sorryAx', result.stdout)

    def test_transitive_custom_axiom_is_rejected(self):
        result = self.compile('axiom fabricated : False\ntheorem derived : True := False.elim fabricated\n#catalog_witness derived\n')
        self.assertNotEqual(result.returncode, 0)
        self.assertIn('Unapproved axiom', result.stdout)

    def test_wrong_statement_is_rejected(self):
        result = self.compile('example : 1 + 1 = 3 := Catalog.Proofs.natural_zero_addition 2\n')
        self.assertNotEqual(result.returncode, 0)
        self.assertIn('Type mismatch', result.stdout)

    def test_cslib_bridge_expected_types_and_axioms(self):
        result = self.compile('''
import all Catalog.CSLib
example {S Act : Type} (t : Catalog.LabelledTransitionSystem S Act) :
    Catalog.CSLib.fromLTS (Catalog.CSLib.toLTS t) t.initial = t :=
  Catalog.CSLib.roundTrip t
example {S Act : Type} (t : Catalog.LabelledTransitionSystem S Act)
    (s e : S) (word : List Act) :
    Catalog.LabelledPath t s word e ↔ (Catalog.CSLib.toLTS t).MTr s word e :=
  Catalog.CSLib.labelledPath_iff t s word e
example {S Act : Type} (t : Catalog.LabelledTransitionSystem S Act) (s : S) :
    Catalog.finiteTraces t s = (Catalog.CSLib.toLTS t).traces s :=
  Catalog.CSLib.finiteTraces_eq t s
#catalog_witness Catalog.CSLib.roundTrip
#catalog_witness Catalog.CSLib.labelledPath_iff
#catalog_witness Catalog.CSLib.finiteTraces_eq
''')
        self.assertEqual(result.returncode, 0, result.stdout)
        for name in ('roundTrip', 'labelledPath_iff', 'finiteTraces_eq'):
            self.assertIn('CATALOG_WITNESS Catalog.CSLib.' + name + ' |', result.stdout)

    def test_cslib_relations_expected_types_and_axioms(self):
        # urn:csabs:concept/{Simulation,Bisimulation,TraceEquivalence}:
        # matches/matchesBoth/equivalent map to the three propositions below.
        # Identity equality; common labels; no initial-state or silent-step constraint.
        result = self.compile('''
import all Catalog.CSLib
example {S T Act : Type} (s : Catalog.LabelledTransitionSystem S Act)
    (t : Catalog.LabelledTransitionSystem T Act) (r : S → T → Prop) :
    Catalog.Simulation s t r ↔
      Cslib.LTS.IsSimulation (Catalog.CSLib.toLTS s) (Catalog.CSLib.toLTS t) r :=
  Catalog.CSLib.simulation_iff s t r
example {S T Act : Type} (s : Catalog.LabelledTransitionSystem S Act)
    (t : Catalog.LabelledTransitionSystem T Act) (r : S → T → Prop) :
    Catalog.Bisimulation s t r ↔
      Cslib.LTS.IsBisimulation (Catalog.CSLib.toLTS s) (Catalog.CSLib.toLTS t) r :=
  Catalog.CSLib.bisimulation_iff s t r
example {S Act : Type} (s : Catalog.LabelledTransitionSystem S Act) (x y : S) :
    Catalog.TraceEquivalence s s x y ↔
      Cslib.LTS.TraceEq (Catalog.CSLib.toLTS s) (Catalog.CSLib.toLTS s) x y :=
  Catalog.CSLib.traceEquivalence_iff s s x y
#catalog_witness Catalog.CSLib.simulation_iff
#catalog_witness Catalog.CSLib.bisimulation_iff
#catalog_witness Catalog.CSLib.traceEquivalence_iff
''')
        self.assertEqual(result.returncode, 0, result.stdout)
        for name in ('simulation_iff', 'bisimulation_iff', 'traceEquivalence_iff'):
            self.assertIn('CATALOG_WITNESS Catalog.CSLib.' + name + ' |', result.stdout)

    def test_cslib_termination_expected_types_and_axioms(self):
        # urn:csabs:law/TerminationVariant-core: no infinite completed C chain.
        # Premises: well-founded-measure and strict-decrease; operational body
        # termination remains separate. Nat example checks nonvacuity.
        result = self.compile('''
import all Catalog.CSLibTermination
universe u v
example {S : Type u} {W : Type v} (next : S → S → Prop) (less : W → W → Prop)
    (ranking : Catalog.TerminationVariant next less) :
    Relation.Terminating next := Catalog.CSLib.variant_terminating ranking
example {S : Type u} {W : Type v} (next : S → S → Prop) (less : W → W → Prop)
    (ranking : Catalog.TerminationVariant next less) (states : ℕ → S) :
    ¬ (∀ n, next (states n) (states (n + 1))) := by
  intro h
  exact Catalog.CSLib.variant_no_infinite_chain ranking ⟨states, h⟩
example : Catalog.TerminationVariant (fun s t : ℕ => t < s) (fun a b : ℕ => a < b) :=
  ⟨id, Nat.lt_wfRel.wf, fun _ _ h => h⟩
example (states : ℕ → Empty) : False := Empty.elim (states 0)
#catalog_witness Catalog.CSLib.variant_terminating
#catalog_witness Catalog.CSLib.variant_no_infinite_chain
''')
        self.assertEqual(result.returncode, 0, result.stdout)
        for name in ('variant_terminating', 'variant_no_infinite_chain'):
            self.assertIn('CATALOG_WITNESS Catalog.CSLib.' + name + ' |', result.stdout)

    def acquisition_source(self):
        return (ROOT / 'ai/skills/sdd-acquire-abstractions/references/watermark.lean').read_text()

    def compile_acquisition(self, source):
        # Keep the example outside the catalog library and authoritative graph.
        with tempfile.NamedTemporaryFile(mode='w', suffix='.lean', dir=LEAN / '.lake') as stream:
            stream.write(source)
            stream.flush()
            return subprocess.run(['lake', 'env', 'lean', '-DwarningAsError=true', stream.name],
                                  cwd=LEAN, text=True, stdout=subprocess.PIPE,
                                  stderr=subprocess.STDOUT)

    def test_acquisition_constructs_and_audits_model_and_downstream_claim(self):
        result = self.compile_acquisition(self.acquisition_source())
        self.assertEqual(result.returncode, 0, result.stdout)
        for name in ('natural_model_satisfies', 'merge_three_covers'):
            self.assertIn('CATALOG_WITNESS AcquisitionExample.' + name + ' |', result.stdout)

    def test_acquisition_rejects_inapplicable_merge(self):
        # A minimum operation cannot satisfy the same upper-bound obligations.
        source = self.acquisition_source().replace(':= max a b', ':= min a b')
        result = self.compile_acquisition(source)
        self.assertNotEqual(result.returncode, 0, result.stdout)
        self.assertIn('Type mismatch', result.stdout)

    def test_acquisition_rejects_admitted_model_satisfaction(self):
        source = self.acquisition_source()
        start = source.index('  exact ⟨Nat.le_refl')
        end = source.index('\n\n-- Additional task obligation', start)
        result = self.compile_acquisition(source[:start] + '  sorry' + source[end:])
        self.assertNotEqual(result.returncode, 0, result.stdout)
        self.assertIn('sorryAx', result.stdout)

    def test_acquisition_rejects_fabricated_model_satisfaction(self):
        source = self.acquisition_source()
        declaration = 'theorem natural_model_satisfies : JoinBasis Nat (· ≤ ·) merge := by'
        source = source.replace(declaration,
                                'axiom fabricated_basis : JoinBasis Nat (· ≤ ·) merge\n\n' + declaration)
        start = source.index('  exact ⟨Nat.le_refl')
        end = source.index('\n\n-- Additional task obligation', start)
        result = self.compile_acquisition(source[:start] + '  exact fabricated_basis' + source[end:])
        self.assertNotEqual(result.returncode, 0, result.stdout)
        self.assertIn('Unapproved axiom', result.stdout)


if __name__ == '__main__':
    unittest.main()
