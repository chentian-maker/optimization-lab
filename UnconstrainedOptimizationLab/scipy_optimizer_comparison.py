import time
from pathlib import Path

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from scipy.optimize import minimize
from scipy.optimize import OptimizeResult

from benchmark_functions import (
    sphere,
    sphere_gradient,
    rosenbrock,
    rosenbrock_gradient
)


# ==========================
# 1. 实验参数
# ==========================

RESULT_DIR = Path("results")
RESULT_DIR.mkdir(exist_ok=True)

X0 = np.array([-1.2, 1.0])

MAX_ITER = 10000

TOL = 1e-6

TARGET = 1e-8

REPEATS = 5


# ==========================
# 2. 梯度下降法
# ==========================

def gradient_descent(func, grad, x0):

    x = x0.copy()

    fx = func(x)

    nfev = 1
    njev = 0
    nit = 0

    for _ in range(MAX_ITER):

        g = grad(x)

        njev += 1

        # 梯度停止准则
        if np.linalg.norm(g) < TOL:

            return OptimizeResult(
                x=x,
                fun=fx,
                nit=nit,
                nfev=nfev,
                njev=njev,
                success=True,
                message="Gradient tolerance reached"
            )

        # 初始化步长
        alpha = 1.0

        # Armijo回溯线搜索
        while True:

            x_new = x - alpha * g

            f_new = func(x_new)

            nfev += 1

            if f_new <= fx - 1e-4 * alpha * np.dot(g, g):
                break

            alpha *= 0.5

            if alpha < 1e-14:

                return OptimizeResult(
                    x=x,
                    fun=fx,
                    nit=nit,
                    nfev=nfev,
                    njev=njev,
                    success=False,
                    message="Step size too small"
                )

        x = x_new
        fx = f_new

        nit += 1

    return OptimizeResult(
        x=x,
        fun=fx,
        nit=nit,
        nfev=nfev,
        njev=njev,
        success=False,
        message="Maximum iterations reached"
    )


# ==========================
# 3. 统一算法调用接口
# ==========================

def run_optimizer(method, func, grad, x0):

    history = []

    # 记录每次目标函数评价
    def recorded_func(x):

        value = float(func(x))

        history.append(value)

        return value

    if method == "GD":

        result = gradient_descent(
            recorded_func,
            grad,
            x0
        )

    elif method == "BFGS":

        result = minimize(
            recorded_func,
            x0.copy(),
            method="BFGS",
            jac=grad,
            options={
                "maxiter": MAX_ITER,
                "gtol": TOL
            }
        )

    elif method == "Nelder-Mead":

        result = minimize(
            recorded_func,
            x0.copy(),
            method="Nelder-Mead",
            options={
                "maxiter": MAX_ITER,
                "xatol": TOL,
                "fatol": 1e-12
            }
        )

    elif method == "Powell":

        result = minimize(
            recorded_func,
            x0.copy(),
            method="Powell",
            options={
                "maxiter": MAX_ITER,
                "xtol": TOL,
                "ftol": 1e-12
            }
        )

    else:

        raise ValueError("Unknown method")

    return result, np.array(history)


# ==========================
# 4. 定义测试问题
# ==========================

problems = {
    "Sphere": (
        sphere,
        sphere_gradient,
        np.array([0.0, 0.0])
    ),

    "Rosenbrock": (
        rosenbrock,
        rosenbrock_gradient,
        np.array([1.0, 1.0])
    )
}

methods = [
    "GD",
    "BFGS",
    "Nelder-Mead",
    "Powell"
]


# ==========================
# 5. 执行对比实验
# ==========================

records = []

histories = {}

for problem_name, problem in problems.items():

    func, grad, optimum = problem

    for method in methods:

        print(f"Running {problem_name} - {method}")

        for repeat in range(REPEATS):

            start_time = time.perf_counter()

            result, history = run_optimizer(
                method,
                func,
                grad,
                X0
            )

            runtime = (
                time.perf_counter() - start_time
            ) * 1000

            # 记录首次运行的收敛历史
            if repeat == 0:

                histories[(problem_name, method)] = (
                    np.minimum.accumulate(history)
                )

            # 计算最优解距离
            solution_error = np.linalg.norm(
                result.x - optimum
            )

            # 首次达到目标精度的评价次数
            hits = np.flatnonzero(history <= TARGET)

            first_hit = (
                int(hits[0] + 1)
                if len(hits) > 0
                else np.nan
            )

            records.append({
                "Problem": problem_name,
                "Method": method,
                "Run": repeat + 1,
                "X1": result.x[0],
                "X2": result.x[1],
                "Final_F": result.fun,
                "Solution_Error": solution_error,
                "Iterations": result.nit,
                "NFEV": result.nfev,
                "NJEV": getattr(result, "njev", 0),
                "First_Hit": first_hit,
                "Time_ms": runtime,
                "Success": result.success,
                "Target_Reached": result.fun <= TARGET,
                "Message": str(result.message)
            })


# ==========================
# 6. 保存原始实验数据
# ==========================

df = pd.DataFrame(records)

df.to_csv(
    RESULT_DIR / "optimizer_raw_results.csv",
    index=False
)


# ==========================
# 7. 汇总实验结果
# ==========================

summary = df.groupby(
    ["Problem", "Method"],
    sort=False
).agg(
    Final_F=("Final_F", "median"),
    Solution_Error=("Solution_Error", "median"),
    Iterations=("Iterations", "median"),
    NFEV=("NFEV", "median"),
    NJEV=("NJEV", "median"),
    First_Hit=("First_Hit", "median"),
    Time_ms=("Time_ms", "median"),
    Success_Rate=("Success", "mean"),
    Target_Rate=("Target_Reached", "mean")
).reset_index()

print("\n===== 实验汇总 =====")

print(
    summary.to_string(
        index=False,
        float_format=lambda x: f"{x:.6e}"
    )
)

summary.to_csv(
    RESULT_DIR / "optimizer_summary.csv",
    index=False
)


# ==========================
# 8. 绘制收敛曲线
# ==========================

fig, axes = plt.subplots(
    1, 2,
    figsize=(14, 5)
)

for ax, problem_name in zip(axes, problems):

    for method in methods:

        history = histories[
            (problem_name, method)
        ]

        evaluations = np.arange(
            1,
            len(history) + 1
        )

        ax.loglog(
            evaluations,
            np.maximum(history, 1e-30),
            label=method,
            linewidth=2
        )

    ax.axhline(
        TARGET,
        color="black",
        linestyle="--",
        label="Target: 1e-8"
    )

    ax.set_title(problem_name)

    ax.set_xlabel("Function Evaluations")

    ax.set_ylabel("Best Objective Value")

    ax.grid(
        True,
        which="both",
        alpha=0.25
    )

    ax.legend()

plt.tight_layout()

plt.savefig(
    RESULT_DIR / "optimizer_convergence.png",
    dpi=300,
    bbox_inches="tight"
)

print("\n===== 实验检查 =====")

print("实验总次数：", len(df))

print("算法数量：", df["Method"].nunique())

print("测试函数数量：", df["Problem"].nunique())

print("实验数据是否有效：",
      np.isfinite(df["Final_F"]).all())

print("结果已保存。")

plt.show()