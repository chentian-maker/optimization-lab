import numpy as np
from scipy.optimize import linprog


# 1. 目标函数系数
# 最大化转换为最小化
c = np.array([-3.0, -2.0])


# 2. 不等式约束系数矩阵
A = np.array([
    [2.0, 1.0],
    [1.0, 2.0]
])


# 3. 约束右端项
b = np.array([8.0, 8.0])


# 4. 决策变量上下界
bounds = [
    (0, None),
    (0, None)
]


# 5. 求解线性规划
result = linprog(
    c=c,
    A_ub=A,
    b_ub=b,
    bounds=bounds,
    method="highs"
)


# 6. 检查算法是否成功
if not result.success:

    raise RuntimeError(result.message)


# 7. 获取数值解
x_numerical = result.x

max_profit = -result.fun


# 8. 理论最优解
x_analytical = np.array([
    8 / 3,
    8 / 3
])

profit_analytical = 40 / 3


# 9. 计算误差
solution_error = np.linalg.norm(
    x_numerical - x_analytical
)

objective_error = abs(
    max_profit - profit_analytical
)


# 10. 检查约束条件
constraint_values = A @ x_numerical

slack = b - constraint_values

feasible = (
    np.all(constraint_values <= b + 1e-8)
    and np.all(x_numerical >= -1e-8)
)


# 11. 输出实验结果
print("===== 线性规划LP实验 =====")

print("求解成功：", result.success)

print("数值最优解：", x_numerical)

print("理论最优解：", x_analytical)

print("最大利润：", max_profit)

print("理论最大利润：", profit_analytical)

print("最优解误差：", solution_error)

print("目标函数误差：", objective_error)

print("约束左端值：", constraint_values)

print("松弛变量：", slack)

print("是否满足约束：", feasible)

print("迭代次数：", result.nit)

print("停止原因：", result.message)


# 12. 自动验证
assert solution_error < 1e-8

assert objective_error < 1e-8

assert feasible

print("LP实验验证通过！")