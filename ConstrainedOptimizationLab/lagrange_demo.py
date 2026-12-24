import numpy as np


# 1. 构造系数矩阵
A = np.array([
    [2, 0, 1],
    [0, 4, 1],
    [1, 1, 0]
], dtype=float)


# 2. 构造常数向量
b = np.array([0, 0, 6], dtype=float)


# 3. 求解线性方程组
solution = np.linalg.solve(A, b)


# 4. 提取决策变量和拉格朗日乘子
x, y, lam = solution


# 5. 计算目标函数值
objective = x**2 + 2 * y**2


# 6. 计算约束残差
constraint_error = abs(x + y - 6)


# 7. 输出实验结果
print("===== 拉格朗日乘子法实验 =====")

print("系数矩阵 A：")
print(A)

print("常数向量 b：", b)

print("最优解 x：", x)
print("最优解 y：", y)
print("拉格朗日乘子：", lam)
print("最优目标函数值：", objective)
print("约束残差：", constraint_error)


# 8. 验证实验结果
print("\n===== 结果验证 =====")

print("方程组是否满足：", np.allclose(A @ solution, b))
print("约束是否满足：", constraint_error < 1e-8)
print("最优解是否正确：", np.allclose([x, y], [4, 2]))
print("目标函数值是否正确：", np.isclose(objective, 24))