
import numpy as np
import time

from optimization_lab.problems.zdt1 import ZDT1


def vectorized_zdt1(X):
    """使用 NumPy 一次评价整个种群。"""

    f1 = X[:, 0]

    g = 1 + 9 * np.sum(
        X[:, 1:],
        axis=1
    ) / (X.shape[1] - 1)

    f2 = g * (1 - np.sqrt(f1 / g))

    return np.column_stack((f1, f2))


# 创建问题和种群
problem = ZDT1(n_var=30)

rng = np.random.default_rng(42)

X = rng.uniform(
    0, 1,
    size=(10000, 30)
)

# 方法一：逐个个体循环评价
start = time.perf_counter()

F_loop = np.array([
    problem.evaluate(x)
    for x in X
])

loop_time = time.perf_counter() - start

# 方法二：NumPy 向量化评价
start = time.perf_counter()

F_vectorized = vectorized_zdt1(X)

vectorized_time = time.perf_counter() - start

# 比较计算结果
print("===== 两种评价方式对比 =====")

print("种群形状：", X.shape)
print("循环评价结果：", F_loop.shape)
print("向量化评价结果：", F_vectorized.shape)

print("\n循环评价时间：", loop_time)
print("向量化评价时间：", vectorized_time)

print(
    "最大误差：",
    np.max(np.abs(F_loop - F_vectorized))
)

print(
    "结果是否一致：",
    np.allclose(F_loop, F_vectorized)
)

print(
    "速度提升倍数：",
    loop_time / vectorized_time
)
