
import numpy as np

from population import Population
from optimization_lab.problems.zdt1 import ZDT1


# 1. 创建 ZDT1 优化问题
problem = ZDT1(n_var=30)

# 2. 随机初始化 100 个个体
rng = np.random.default_rng(42)

X = rng.uniform(
    0,
    1,
    size=(100, problem.n_var)
)

# 3. 创建种群
population = Population(X)

# 4. 使用 ZDT1 评价整个种群
F = population.evaluate(problem)

# 5. 输出结果
print("===== 种群目标函数评价 =====")

print("种群数量：", population.n_pop)
print("决策变量数量：", population.n_var)

print("X 矩阵形状：", population.X.shape)
print("F 矩阵形状：", F.shape)

print("\n前5个个体的目标函数值：")
print(F[:5])

print("\n是否全部评价成功：",
      np.all(np.isfinite(F)))
