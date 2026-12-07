import itertools
import unittest

from foundations import (
    KuratowskiPair, ProperClassError, dunaev_pair,
    eval_bval_equality, eval_bval_membership,
)


def interpret(name, atom):
    return frozenset(interpret(child, atom) for child, weight in name if weight & atom)


class BooleanNameTests(unittest.TestCase):
    def test_atomic_truth_agrees_with_ordinary_sets_at_each_atom(self):
        top = 5
        empty = ()
        level_one = [((empty, w),) for w in (0, 1, 4, 5)]
        names = [empty, *level_one] + [
            ((empty, 1), (child, weight)) for child in level_one for weight in (0, 1, 4, 5)
        ]
        for left, right in itertools.product(names, repeat=2):
            values = [(bit, interpret(left, bit), interpret(right, bit)) for bit in (1, 4)]
            self.assertEqual(eval_bval_equality(left, right, top),
                             sum(bit for bit, u, v in values if u == v))
            self.assertEqual(eval_bval_membership(left, right, top),
                             sum(bit for bit, u, v in values if u in v))

    def test_empty_singleton_and_shared_iterator(self):
        empty = frozenset()
        singleton = frozenset({dunaev_pair(empty, 3)})
        self.assertEqual(eval_bval_membership(empty, singleton), 3)
        self.assertEqual(eval_bval_membership(singleton, singleton), 0)
        stream = iter(singleton)
        self.assertEqual(eval_bval_equality(stream, stream), 3)

    def test_malformed_nested_names(self):
        cyclic = []
        cyclic.append((cyclic, 1))
        with self.assertRaises(ValueError):
            eval_bval_equality(cyclic, ())
        with self.assertRaises(ProperClassError):
            eval_bval_membership((), [([KuratowskiPair((), 1)], 0)])
        with self.assertRaises(ValueError):
            eval_bval_equality((), [((), 2)], 5)
