import numpy as np
from scipy.optimize import minimize

from kkt_validation import (
    objective,
    objective_gradient,
    constraint,
    constraint_gradient,
    check_kkt
)


def main():

    # 1. 设置初始点
    x0 = np.array([1.0, 2.0])

    # 2. 定义SciPy不等式约束
    constraints = {
        "type": "ineq",
        "fun": lambda x: -constraint(x),
        "jac": lambda x: -constraint_gradient(x)
    }

    # 3. 调用SLSQP求解
    result = minimize(
        fun=objective,
        x0=x0,
        jac=objective_gradient,
        method="SLSQP",
        constraints=constraints,
        options={
            "ftol": 1e-12,
            "maxiter": 1000,
            "disp": True
        }
    )

    # 4. 检查求解状态
    if not result.success:
        raise RuntimeError(result.message)

    # 5. 提取数值解
    x_opt = result.x
    f_opt = result.fun

    # 6. 设置理论解
    x_true = np.array([5.0, 5.0])
    f_true = 50.0
    lam_true = 10.0

    # 7. 根据平稳性估计乘子
    grad_f = objective_gradient(x_opt)
    grad_g = constraint_gradient(x_opt)

    lam_opt = -np.dot(grad_f, grad_g) / np.dot(
        grad_g, grad_g
    )

    # 8. 计算误差
    x_error = np.linalg.norm(x_opt - x_true)
    f_error = abs(f_opt - f_true)
    lam_error = abs(lam_opt - lam_true)

    # 9. 输出求解结果
    print("\n===== SLSQP 自动求解实验 =====")

    print("初始点：", x0)
    print("求解是否成功：", result.success)
    print("迭代次数：", result.nit)
    print("函数评价次数：", result.nfev)

    print("\n===== 数值计算结果 =====")

    print("数值最优解：", x_opt)
    print("数值最优目标值：", f_opt)
    print("估计拉格朗日乘子：", lam_opt)

    print("\n===== 理论解与数值解误差 =====")

    print(f"决策变量误差：{x_error:.8e}")
    print(f"目标函数误差：{f_error:.8e}")
    print(f"乘子误差：{lam_error:.8e}")

    # 10. 自动验证KKT条件
    print("\n===== 自动验证 =====")

    check_kkt(x_opt, lam_opt, tol=1e-6)


if __name__ == "__main__":
    main()