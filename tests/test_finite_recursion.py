"""Finite well-founded recursion must not depend on the input enumeration."""

import itertools
import unittest

from foundations.type_semantics import is_well_founded_relation, transfinite_recursion_eval


class TestFiniteRecursion(unittest.TestCase):
    def test_every_enumeration_of_a_branching_relation(self):
        edges = [(0, 1), (0, 2), (1, 3), (2, 3)]
        def step(x, restriction):
            predecessors = [a for a, b in edges if b == x]
            self.assertIsNone(restriction(x))
            return 1 + max((restriction(p) for p in predecessors), default=-1)
        for domain in itertools.permutations(range(4)):
            self.assertEqual(transfinite_recursion_eval(step, edges, domain), {0: 0, 1: 1, 2: 1, 3: 2})

    def test_deep_reverse_enumeration_and_duplicate_edges(self):
        size = 1500
        edges = [(i, i + 1) for i in range(size - 1)] * 2
        self.assertTrue(is_well_founded_relation(edges, set(range(size))))
        result = transfinite_recursion_eval(lambda x, r: 0 if x == 0 else r(x - 1) + 1,
                                           iter(edges), reversed(range(size)))
        self.assertEqual(result[size - 1], size - 1)

    def test_rejects_cycles_and_external_edges_before_callbacks(self):
        called = []
        for edges in [[(0, 1), (1, 0)], [(0, 0)], [(0, 2)], [(2, 0)]]:
            self.assertFalse(is_well_founded_relation(edges, {0, 1}))
            with self.assertRaises(ValueError):
                transfinite_recursion_eval(lambda x, r: called.append(x), edges, [0, 1])
        self.assertEqual(called, [])

    def test_all_three_point_relations_against_minimal_element_definition(self):
        domain = {0, 1, 2}
        possible = list(itertools.product(domain, repeat=2))
        subsets = [{i for i in domain if mask & (1 << i)} for mask in range(1, 8)]
        for mask in range(1 << len(possible)):
            edges = {edge for i, edge in enumerate(possible) if mask & (1 << i)}
            expected = all(any(not any((y, x) in edges for y in subset) for x in subset)
                           for subset in subsets)
            self.assertEqual(is_well_founded_relation(edges, domain), expected)


if __name__ == "__main__":
    unittest.main()
