
import numpy as np


def initialize_population(
    n_pop,
    n_var,
    xl=0.0,
    xu=1.0,
    seed=None
):
    """
    初始化随机种群。

    n_pop: 种群数量
    n_var: 决策变量数量
    xl: 每个变量的下界
    xu: 每个变量的上界
    seed: 随机种子
    """

    if n_pop <= 0 or n_var <= 0:
        raise ValueError("种群数量和变量数量必须大于 0")

    xl = np.broadcast_to(
        np.asarray(xl, dtype=float),
        (n_var,)
    )

    xu = np.broadcast_to(
        np.asarray(xu, dtype=float),
        (n_var,)
    )

    if np.any(xl >= xu):
        raise ValueError("每个变量的下界必须小于上界")

    rng = np.random.default_rng(seed)

    population = rng.uniform(
        low=xl,
        high=xu,
        size=(n_pop, n_var)
    )

    return population


if __name__ == "__main__":

    X = initialize_population(
        n_pop=5,
        n_var=3,
        xl=[0, -5, 100],
        xu=[10, 5, 200],
        seed=42
    )

    print("===== 种群初始化实验 =====")

    print("种群矩阵：")
    print(X)

    print("\n矩阵形状：", X.shape)

    print("\n各变量最小值：", X.min(axis=0))
    print("各变量最大值：", X.max(axis=0))

    print("\n下界检查：", np.all(X >= [0, -5, 100]))
    print("上界检查：", np.all(X <= [10, 5, 200]))

    print("\n===== 随机种子可复现性实验 =====")

    X1 = initialize_population(
        n_pop=5,
        n_var=3,
        xl=[0, -5, 100],
        xu=[10, 5, 200],
        seed=42
    )

    X2 = initialize_population(
        n_pop=5,
        n_var=3,
        xl=[0, -5, 100],
        xu=[10, 5, 200],
        seed=42
    )

    X3 = initialize_population(
        n_pop=5,
        n_var=3,
        xl=[0, -5, 100],
        xu=[10, 5, 200],
        seed=123
    )

    print("相同种子，结果是否相同：", np.array_equal(X1, X2))
    print("不同种子，结果是否相同：", np.array_equal(X1, X3))