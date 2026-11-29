import numpy as np

from optimization_lab.problems.zdt1 import ZDT1
from optimization_lab.algorithms.population import Population
from optimization_lab.algorithms.offspring import generate_offspring


def main():

    rng = np.random.default_rng(42)

    # 1. 创建 ZDT1 问题
    problem = ZDT1(n_var=30)

    # 2. 初始化100个父代
    X_parent = rng.random((100, 30))
    parent = Population(X_parent)

    # 3. 评价父代
    parent_F = parent.evaluate(problem)

    # 4. 暂时使用模拟的等级和拥挤距离
    ranks = np.zeros(100, dtype=int)
    crowding = rng.random(100)

    # 5. 生成100个子代
    offspring = generate_offspring(
        population=parent,
        ranks=ranks,
        crowding=crowding,
        n_offspring=100,
        rng=rng,
    )

    # 6. 评价子代
    offspring_F = offspring.evaluate(problem)

    # 7. 输出结果
    print("===== ZDT1 子代生成实验 =====")

    print("父代决策变量矩阵：", parent.X.shape)
    print("父代目标函数矩阵：", parent_F.shape)

    print("子代决策变量矩阵：", offspring.X.shape)
    print("子代目标函数矩阵：", offspring_F.shape)

    print("\n前5个子代的目标函数值：")
    print(offspring_F[:5])

    print("\n===== 数据检查 =====")

    print(
        "子代数量正确：",
        offspring.n_pop == 100
    )

    print(
        "决策变量全部在边界内：",
        np.all((offspring.X >= 0) & (offspring.X <= 1))
    )

    print(
        "目标函数值全部有效：",
        np.all(np.isfinite(offspring_F))
    )

    print(
        "父代没有被修改：",
        np.allclose(parent.X, X_parent)
    )


if __name__ == "__main__":
    main()