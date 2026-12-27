
import numpy as np


class Population:
    """管理多目标优化算法中的种群。"""

    def __init__(self, X):

        X = np.asarray(X, dtype=float)

        # 检查是否为二维矩阵
        if X.ndim != 2:
            raise ValueError("种群必须是二维矩阵")

        # 检查是否为空
        if X.shape[0] == 0 or X.shape[1] == 0:
            raise ValueError("种群不能为空")

        # 检查是否包含 NaN 或无穷大
        if not np.all(np.isfinite(X)):
            raise ValueError("决策变量必须是有限数值")

        self.X = X.copy()

        # 目标函数值尚未计算
        self.F = None

        # 非支配排序等级
        self.rank = None

        # 拥挤距离
        self.crowding_distance = None

    def evaluate(self, problem):

        # 检查决策变量数量
        if self.n_var != problem.n_var:
            raise ValueError(
                f"决策变量数量不匹配："
                f"种群有 {self.n_var} 个，"
                f"问题要求 {problem.n_var} 个"
            )

        # 批量评价所有个体
        results = [
            problem.evaluate(x)
            for x in self.X
        ]

        F = np.asarray(results, dtype=float)

        # 检查目标函数结果形状
        if F.shape != (self.n_pop, problem.n_obj):
            raise ValueError(
                "目标函数评价结果形状不正确"
            )

        # 检查目标函数结果是否有限
        if not np.all(np.isfinite(F)):
            raise ValueError(
                "目标函数结果包含 NaN 或无穷大"
            )

        self.F = F

        return self.F

    @property
    def n_pop(self):
        return self.X.shape[0]

    @property
    def n_var(self):
        return self.X.shape[1]


if __name__ == "__main__":

    X = np.random.default_rng(42).uniform(
        0, 1, size=(100, 30)
    )

    population = Population(X)

    print("===== Population 类测试 =====")
    print("个体数量：", population.n_pop)
    print("决策变量数量：", population.n_var)
    print("决策变量矩阵形状：", population.X.shape)
    print("目标函数值：", population.F)
    print("非支配等级：", population.rank)
    print("拥挤距离：", population.crowding_distance)
