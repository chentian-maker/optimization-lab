
import unittest
import numpy as np

from population import Population


class TestPopulationValidation(unittest.TestCase):

    def test_normal_population(self):
        """正常种群应该创建成功"""
        X = np.random.rand(100, 30)
        pop = Population(X)

        self.assertEqual(pop.n_pop, 100)
        self.assertEqual(pop.n_var, 30)

    def test_empty_population(self):
        """空种群应该报错"""
        X = np.empty((0, 30))

        with self.assertRaises(ValueError):
            Population(X)

    def test_nan_input(self):
        """包含 NaN 的种群应该报错"""
        X = np.random.rand(10, 30)
        X[0, 0] = np.nan

        with self.assertRaises(ValueError):
            Population(X)

    def test_infinite_input(self):
        """包含无穷大的种群应该报错"""
        X = np.random.rand(10, 30)
        X[0, 0] = np.inf

        with self.assertRaises(ValueError):
            Population(X)


if __name__ == "__main__":
    unittest.main(verbosity=2)
