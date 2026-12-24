import numpy as np
from scipy.optimize import minimize


# 1. 定义目标函数
def objective(X):
    x, y = X

    return x**2 + 2 * y**2


# 2. 定义等式约束
def constraint(X):
    x, y = X

    return x + y - 6


# 3. 设置约束条件
constraints = {
    "type": "eq",
    "fun": constraint
}


# 4. 设置初始点
x0 = np.array([0.0, 0.0])


# 5. 执行优化
result = minimize(
    fun=objective,
    x0=x0,
    method="SLSQP",
    constraints=constraints,
    options={
        "ftol": 1e-12,
        "maxiter": 100
    }
)


# 6. 提取优化结果
optimal_x = result.x

optimal_value = result.fun

constraint_error = abs(constraint(optimal_x))


# 7. 输出实验结果
print("===== SciPy 约束优化实验 =====")

print("初始点：", x0)
print("初始目标函数值：", objective(x0))

print("优化是否成功：", result.success)
print("最优解：", optimal_x)
print("最优目标函数值：", optimal_value)
print("约束残差：", constraint_error)

print("迭代次数：", result.nit)
print("目标函数评价次数：", result.nfev)
print("终止信息：", result.message)


# 8. 结果验证
print("\n===== 结果验证 =====")

print("求解成功：", result.success)

print(
    "最优解正确：",
    np.allclose(optimal_x, [4, 2], atol=1e-6)
)

print(
    "目标函数值正确：",
    np.isclose(optimal_value, 24, atol=1e-6)
)

print(
    "约束条件满足：",
    constraint_error < 1e-8
)