import numpy as np


# 目标函数
def objective(x):
    return x[0] ** 2 + x[1] ** 2


# 目标函数梯度
def objective_gradient(x):
    return np.array([
        2 * x[0],
        2 * x[1]
    ])


# 约束函数
def constraint(x):
    return 10 - x[0] - x[1]


# 约束函数梯度
def constraint_gradient(x):
    return np.array([-1.0, -1.0])


# KKT条件验证
def check_kkt(x, lam, tol=1e-8):

    # 计算目标函数梯度
    grad_f = objective_gradient(x)

    # 计算约束函数梯度
    grad_g = constraint_gradient(x)

    # 计算约束函数值
    g = constraint(x)

    # 计算拉格朗日函数梯度
    grad_L = grad_f + lam * grad_g

    # 条件1：平稳性
    stationarity = np.linalg.norm(grad_L) <= tol

    # 条件2：原始可行性
    primal_feasibility = g <= tol

    # 条件3：对偶可行性
    dual_feasibility = lam >= -tol

    # 条件4：互补松弛性
    complementary_slackness = abs(lam * g) <= tol

    # 判断是否全部满足
    all_satisfied = all([
        stationarity,
        primal_feasibility,
        dual_feasibility,
        complementary_slackness
    ])

    print("===== KKT 条件验证实验 =====")

    print("\n决策变量：", x)
    print("拉格朗日乘子：", lam)
    print("目标函数值：", objective(x))

    print("\n目标函数梯度：", grad_f)
    print("约束函数梯度：", grad_g)
    print("拉格朗日函数梯度：", grad_L)
    print("约束函数值：", g)

    print("\n===== KKT 四大条件 =====")

    print("平稳性：", stationarity)
    print("原始可行性：", primal_feasibility)
    print("对偶可行性：", dual_feasibility)
    print("互补松弛性：", complementary_slackness)

    print("\n是否满足全部KKT条件：", all_satisfied)

    return all_satisfied


if __name__ == "__main__":

    test_cases = [
        ("A：正确最优解", [5.0, 5.0], 10.0),
        ("B：违反原始约束", [3.0, 3.0], 6.0),
        ("C：负拉格朗日乘子", [5.0, 5.0], -2.0),
        ("D：互补松弛性失效", [6.0, 6.0], 12.0)
    ]

    for name, x, lam in test_cases:

        print("\n" + "=" * 50)
        print(name)
        print("=" * 50)

        check_kkt(np.array(x), lam)