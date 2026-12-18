"""Shared contract tests; catalog IDs and observation mappings are in mapping.md."""

import itertools
import unittest
from fractions import Fraction

import baseline
import guided


def observe(module, summary):
    """S2 equality: observe (count, total), independent of representation."""
    if module is baseline:
        return summary
    return (summary.count, summary.total)


def make_summary(module, count, total):
    """Construct valid carrier members independently of summarize/merge."""
    if module is baseline:
        return (count, total)
    return module.Summary(count=count, total=total)


class SummaryContractTests(unittest.TestCase):
    implementations = (baseline, guided)

    def test_readings_against_independent_oracle(self):
        # O1/O3/O5: S1/S2/S4/S6; software contract, no extra catalog law.
        for module in self.implementations:
            for size in range(5):
                for readings in itertools.product((-2, 0, 3), repeat=size):
                    with self.subTest(module=module.__name__, readings=readings):
                        result = module.summarize(iter(readings))
                        self.assertEqual(observe(module, result), (len(readings), sum(readings)))
                        expected_mean = Fraction(sum(readings), len(readings)) if readings else None
                        self.assertEqual(module.mean(result), expected_mean)

    def test_partition_independence(self):
        # O3/O4: S4/S5; monoid-product maps to merge, e maps to empty().
        # The concatenation relationship is a contract obligation, not an
        # additional theorem inferred from the catalog's Monoid entry.
        for module in self.implementations:
            for size in range(5):
                for readings in itertools.product((-2, 0, 3), repeat=size):
                    for split in range(size + 1):
                        with self.subTest(module=module.__name__, readings=readings, split=split):
                            merged = module.merge(module.summarize(readings[:split]),
                                                  module.summarize(readings[split:]))
                            self.assertEqual(observe(module, merged), (size, sum(readings)))

    def test_associative_closed_merge(self):
        # O4: urn:csabs:axiom/Monoid-associative and Monoid-closed-carrier.
        # Valid M, exact integer addition, equality via observe; no inheritance.
        states = [(0, 0)] + list(itertools.product((1, 2), (-2, 0, 3)))
        for module in self.implementations:
            for a, b, c in itertools.product(states, repeat=3):
                with self.subTest(module=module.__name__, a=a, b=b, c=c):
                    left, middle, right = [make_summary(module, *s) for s in (a, b, c)]
                    result = module.merge(left, middle)
                    count, total = observe(module, result)
                    self.assertIs(type(count), int)
                    self.assertIs(type(total), int)
                    self.assertTrue((count == 0 and total == 0) or count > 0)
                    self.assertEqual(observe(module, module.merge(result, right)),
                                     observe(module, module.merge(left, module.merge(middle, right))))
                    self.assertEqual([observe(module, s) for s in (left, middle, right)], [a, b, c])

    def test_two_sided_empty_identity(self):
        # O2/O4: urn:csabs:axiom/Monoid-identity; x in valid M, e = empty().
        for module in self.implementations:
            for state in ((0, 0), (1, -7), (3, 0), (2, 10**100)):
                with self.subTest(module=module.__name__, state=state):
                    summary = make_summary(module, *state)
                    self.assertEqual(observe(module, module.empty()), (0, 0))
                    self.assertEqual(observe(module, module.merge(module.empty(), summary)), state)
                    self.assertEqual(observe(module, module.merge(summary, module.empty())), state)

    def test_large_integers_and_cancellation(self):
        # O1/O3/O5: S1/S4/S6 exactness; catches accidental float conversion.
        for module in self.implementations:
            with self.subTest(module=module.__name__):
                readings = [10**100, 1, -(10**100)]
                summary = module.summarize(iter(readings))
                self.assertEqual(observe(module, summary), (3, 1))
                self.assertEqual(module.mean(summary), Fraction(1, 3))
                self.assertIsInstance(module.mean(summary), Fraction)

    def test_unequal_batch_sizes_preserve_weighting(self):
        # O4/O5: S5/S6; explicitly rejects averaging the two batch means.
        for module in self.implementations:
            with self.subTest(module=module.__name__):
                combined = module.merge(module.summarize([0]), module.summarize([20, 20]))
                self.assertEqual(module.mean(combined), Fraction(40, 3))

    def test_duplicate_summary_counts_twice(self):
        # O4: S5 explicitly permits duplicates; merge is not idempotent.
        for module in self.implementations:
            with self.subTest(module=module.__name__):
                original = module.summarize([2, 3])
                doubled = module.merge(original, original)
                self.assertEqual(observe(module, doubled), (4, 10))
                self.assertEqual(observe(module, original), (2, 5))


if __name__ == "__main__":
    unittest.main()
