
import unittest

import numpy as np

from optimization_lab.algorithms.population import Population
from optimization_lab.algorithms.environmental_selection import (
    dominates,
    fast_non_dominated_sort,
    calculate_crowding_distance,
    environmental_selection,
)


class TestEnvironmentalSelection(unittest.TestCase):

    def test_dominates(self):
        a = np.array([1.0, 2.0])
        b = np.array([2.0, 3.0])

        self.assertTrue(dominates(a, b))
        self.assertFalse(dominates(b, a))
        self.assertFalse(dominates(a, a))

    def test_non_dominated_sort(self):
        F = np.array([
            [1.0, 4.0],
            [2.0, 3.0],
            [3.0, 2.0],
            [4.0, 1.0],
            [3.0, 4.0],
            [5.0, 5.0],
        ])

        fronts = fast_non_dominated_sort(F)

        self.assertEqual(set(fronts[0]), {0, 1, 2, 3})
        self.assertEqual(fronts[1], [4])
        self.assertEqual(fronts[2], [5])

    def test_crowding_distance(self):
        F = np.array([
            [0.0, 3.0],
            [1.0, 2.0],
            [2.0, 1.0],
            [3.0, 0.0],
        ])

        distance = calculate_crowding_distance(F)

        self.assertTrue(np.isinf(distance[0]))
        self.assertTrue(np.isinf(distance[3]))
        self.assertTrue(np.all(distance[1:3] > 0))

    def test_environmental_selection_size(self):
        X = np.arange(12, dtype=float).reshape(6, 2)

        population = Population(X)
        population.F = np.array([
            [1.0, 4.0],
            [2.0, 3.0],
            [3.0, 2.0],
            [4.0, 1.0],
            [3.0, 4.0],
            [5.0, 5.0],
        ])

        survivors = environmental_selection(
            population,
            n_survive=3,
        )

        self.assertEqual(survivors.n_pop, 3)
        self.assertEqual(survivors.F.shape, (3, 2))
        self.assertEqual(survivors.rank.shape, (3,))
        self.assertEqual(
            survivors.crowding_distance.shape,
            (3,),
        )

        self.assertTrue(np.all(survivors.rank == 0))

        # Boundary solutions must be preserved.
        self.assertTrue(
            any(np.array_equal(x, X[0]) for x in survivors.X)
        )
        self.assertTrue(
            any(np.array_equal(x, X[3]) for x in survivors.X)
        )

    def test_survivors_come_from_original_population(self):
        X = np.arange(12, dtype=float).reshape(6, 2)

        population = Population(X)
        population.F = np.array([
            [1.0, 4.0],
            [2.0, 3.0],
            [3.0, 2.0],
            [4.0, 1.0],
            [3.0, 4.0],
            [5.0, 5.0],
        ])

        survivors = environmental_selection(
            population,
            n_survive=3,
        )

        for x in survivors.X:
            self.assertTrue(
                any(np.array_equal(x, original) for original in X)
            )

    def test_population_must_be_evaluated(self):
        population = Population(
            np.random.default_rng(42).random((5, 2))
        )

        with self.assertRaises(ValueError):
            environmental_selection(population)

    def test_invalid_survivor_number(self):
        population = Population(
            np.random.default_rng(42).random((5, 2))
        )
        population.F = np.ones((5, 2))

        with self.assertRaises(ValueError):
            environmental_selection(population, n_survive=0)


if __name__ == "__main__":
    unittest.main()
