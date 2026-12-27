import numpy as np
from scipy.optimize import minimize


# 1. Hessian矩阵
H = np.array([
    [2.0, 0.0],
    [0.0, 2.0]
])


# 2. 一次项系数
c = np.array([0.0, 0.0])


# 3. 二次目标函数
def objective(x):

    return 0.5 * x @ H @ x + c @ x


# 4. 目标函数梯度
def gradient(x):

    return H @ x + c


# 5. 不等式约束
# SLSQP字典形式要求约束函数 >= 0
def constraint(x):

    return x[0] + x[1] - 2


# 6. 约束梯度
def constraint_gradient(x):

    return np.array([1.0, 1.0])


constraints = {
    "type": "ineq",
    "fun": constraint,
    "jac": constraint_gradient
}


# 7. 初始点
x0 = np.array([0.0, 0.0])


# 8. SLSQP求解
result = minimize(
    objective,
    x0,
    method="SLSQP",
    jac=gradient,
    constraints=constraints,
    options={
        "ftol": 1e-12,
        "maxiter": 1000
    }
)


if not result.success:

    raise RuntimeError(result.message)


# 9. 理论结果
x_true = np.array([1.0, 1.0])

f_true = 2.0


# 10. 数值误差
solution_error = np.linalg.norm(
    result.x - x_true
)

objective_error = abs(
    result.fun - f_true
)


# 11. Hessian分析
eigenvalues = np.linalg.eigvalsh(H)

condition_number = np.linalg.cond(H)

positive_definite = np.all(eigenvalues > 0)


# 12. KKT条件验证
x = result.x

tolerance = 1e-8

# 使用标准形式 g(x) <= 0
g = 2 - x[0] - x[1]

grad_g = np.array([-1.0, -1.0])

grad_f = gradient(x)

# 根据驻点条件估计拉格朗日乘子
multiplier = -np.dot(
    grad_f, grad_g
) / np.dot(grad_g, grad_g)


# 原始可行性
primal_feasible = g <= tolerance


# 对偶可行性
dual_feasible = multiplier >= -tolerance


# 驻点条件
stationarity_error = np.linalg.norm(
    grad_f + multiplier * grad_g
)


# 互补松弛条件
complementarity_error = abs(
    multiplier * g
)


# 13. 输出优化结果
print("===== 二次规划QP实验 =====")

print("求解成功：", result.success)

print("数值最优解：", result.x)

print("理论最优解：", x_true)

print("目标函数值：", result.fun)

print("最优解误差：", solution_error)

print("目标函数误差：", objective_error)

print("Hessian特征值：", eigenvalues)

print("Hessian条件数：", condition_number)

print("Hessian是否正定：", positive_definite)

print("迭代次数：", result.nit)


# 14. 输出KKT验证结果
print("\n===== KKT条件验证 =====")

print("拉格朗日乘子：", multiplier)

print("原始可行性：", primal_feasible)

print("对偶可行性：", dual_feasible)

print("驻点条件误差：", stationarity_error)

print("互补松弛误差：", complementarity_error)


# 15. 自动验证
assert solution_error < tolerance

assert objective_error < tolerance

assert positive_definite

assert primal_feasible

assert dual_feasible

assert abs(multiplier - 2.0) < tolerance

assert stationarity_error < tolerance

assert complementarity_error < tolerance

print("\nQP与KKT实验验证通过！")