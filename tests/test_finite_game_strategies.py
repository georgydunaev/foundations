import unittest

from foundations.type_semantics import (
    eval_is_winning_strategy_p1, eval_is_winning_strategy_p2, eval_strategy_exclusivity,
)


class FiniteGameStrategyTest(unittest.TestCase):
    def test_player_one_must_answer_both_opponent_moves(self):
        plays = [(0, 0, 0), (0, 1, 0)]
        partial = [((), 0), ((0, 0), 0)]
        self.assertFalse(eval_is_winning_strategy_p1(plays, plays[:1], partial))
        self.assertFalse(eval_is_winning_strategy_p1(plays, plays, partial + [((0, 1), 2)]))
        self.assertTrue(eval_is_winning_strategy_p1(plays, plays, partial + [((0, 1), 0)]))

    def test_player_two_must_answer_both_openings(self):
        plays = [(0, 0), (1, 0)]
        self.assertFalse(eval_is_winning_strategy_p2(plays, [], [((0,), 0)]))
        strategy = [((0,), 0), ((1,), 0)]
        result = eval_strategy_exclusivity(iter(plays), iter([]), [((), 1)], strategy)
        self.assertTrue(result["p2_wins"])
        self.assertFalse(result["p1_wins"])

    def test_conflicting_moves_and_nonterminal_leaves(self):
        with self.assertRaises(ValueError):
            eval_is_winning_strategy_p1([(0,), (1,)], [(1,)], [((), 0), ((), 1)])
        with self.assertRaises(ValueError):
            eval_is_winning_strategy_p2([(1,), (1, 1)], [], [((1,), 1)])

    def test_empty_play_can_be_terminal(self):
        self.assertTrue(eval_is_winning_strategy_p1([()], [()], []))
        self.assertTrue(eval_is_winning_strategy_p2([()], [], []))
