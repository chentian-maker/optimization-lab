import unittest
import numpy as np

from optimization_lab.algorithms.population import Population
from optimization_lab.algorithms.offspring import generate_offspring


class TestOffspring(unittest.TestCase):

    def setUp(self):
        # 创建随机数生成器
        rng = np.random.default_rng(42)

        # 创建100个个体，每个个体30个决策变量
        X = rng.random((100, 30))

        self.population = Population(X)

        # 模拟非支配等级
        self.ranks = np.zeros(100, dtype=int)

        # 模拟拥挤距离
        self.crowding = rng.random(100)

    def test_output_shape(self):
        """检查子代数量和变量数量"""

        offspring = generate_offspring(
            self.population,
            self.ranks,
            self.crowding,
            n_offspring=100,
            rng=np.random.default_rng(123)
        )

        self.assertEqual(offspring.X.shape, (100, 30))

    def test_odd_offspring_number(self):
        """检查奇数子代数量"""

        offspring = generate_offspring(
            self.population,
            self.ranks,
            self.crowding,
            n_offspring=101,
            rng=np.random.default_rng(123)
        )

        self.assertEqual(offspring.X.shape, (101, 30))

    def test_default_offspring_number(self):
        """默认生成与父代数量相同的子代"""

        offspring = generate_offspring(
            self.population,
            self.ranks,
            self.crowding,
            rng=np.random.default_rng(123)
        )

        self.assertEqual(offspring.n_pop, 100)

    def test_bounds(self):
        """检查所有决策变量是否在边界内"""

        offspring = generate_offspring(
            self.population,
            self.ranks,
            self.crowding,
            n_offspring=100,
            rng=np.random.default_rng(123)
        )

        self.assertTrue(np.all(offspring.X >= 0.0))
        self.assertTrue(np.all(offspring.X <= 1.0))

    def test_reproducibility(self):
        """检查相同随机种子是否产生相同结果"""

        offspring1 = generate_offspring(
            self.population,
            self.ranks,
            self.crowding,
            n_offspring=100,
            rng=np.random.default_rng(42)
        )

        offspring2 = generate_offspring(
            self.population,
            self.ranks,
            self.crowding,
            n_offspring=100,
            rng=np.random.default_rng(42)
        )

        np.testing.assert_array_equal(
            offspring1.X,
            offspring2.X
        )

    def test_parents_unchanged(self):
        """检查生成子代后父代是否保持不变"""

        original_X = self.population.X.copy()

        generate_offspring(
            self.population,
            self.ranks,
            self.crowding,
            n_offspring=100,
            rng=np.random.default_rng(123)
        )

        np.testing.assert_array_equal(
            self.population.X,
            original_X
        )

    def test_invalid_ranks_shape(self):
        """检查非支配等级数组长度错误"""

        with self.assertRaises(ValueError):
            generate_offspring(
                self.population,
                self.ranks[:50],
                self.crowding
            )


if __name__ == "__main__":
    unittest.main()