"""Finite collapse checks: the result is an isomorphism, not just a recursion."""

import itertools
import unittest

from foundations.type_semantics import DunaevTaggedPair, mostowski_collapse


class TestMostowskiInputs(unittest.TestCase):
    def test_empty_duplicates_and_generator_inputs(self):
        self.assertEqual(mostowski_collapse([], []), {})
        result = mostowski_collapse(iter([0, 1, 1]), iter([(0, 1), DunaevTaggedPair(0, 1)]))
        self.assertEqual(result, {0: frozenset(), 1: frozenset([frozenset()])})

    def test_rejects_malformed_and_external_edges(self):
        for edges in [[0], [(0,)], [(0, 1, 2)], [(0, 2)], [(2, 0)]]:
            with self.subTest(edges=edges), self.assertRaises(ValueError):
                mostowski_collapse([0, 1], edges)

    def test_rejects_nonextensional_relations(self):
        with self.assertRaisesRegex(ValueError, "extensional"):
            mostowski_collapse([0, 1], [])
        with self.assertRaisesRegex(ValueError, "extensional"):
            mostowski_collapse([0, 1, 2], [(0, 1), (0, 2)])

    def test_rejects_cycles(self):
        for domain, edges in [([0], [(0, 0)]), ([0, 1], [(0, 1), (1, 0)])]:
            with self.assertRaisesRegex(ValueError, "cycle"):
                mostowski_collapse(domain, edges)

    def test_deep_chain_does_not_depend_on_python_recursion_limit(self):
        size = 1500
        result = mostowski_collapse(range(size), ((i, i + 1) for i in range(size - 1)))
        self.assertEqual(len(result), size)
        self.assertEqual(result[0], frozenset())
        for i in range(1, size):
            self.assertEqual(result[i], frozenset([result[i - 1]]))

    def test_all_three_point_relations(self):
        domain = range(3)
        all_edges = list(itertools.product(domain, repeat=2))
        accepted = 0
        for bits in range(1 << len(all_edges)):
            edges = {edge for i, edge in enumerate(all_edges) if bits & (1 << i)}
            # Independently identify finite well-foundedness by paths and
            # extensionality by distinct predecessor sets.
            reach = set(edges)
            for k in domain:
                reach |= {(i, j) for i in domain for j in domain
                          if (i, k) in reach and (k, j) in reach}
            valid = (not any((i, i) in reach for i in domain)
                     and len({frozenset(i for i in domain if (i, j) in edges)
                              for j in domain}) == 3)
            if not valid:
                with self.assertRaises(ValueError):
                    mostowski_collapse(domain, edges)
                continue
            accepted += 1
            result = mostowski_collapse(reversed(domain), iter(edges))
            self.assertEqual(len(set(result.values())), 3)
            for i, j in all_edges:
                self.assertEqual(result[i] in result[j], (i, j) in edges)
            image = frozenset(result.values())
            self.assertTrue(all(x <= image for x in image))
        self.assertGreater(accepted, 0)


if __name__ == "__main__":
    unittest.main()
