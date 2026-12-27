import numpy as np
import pandas as pd

from scipy.optimize import minimize
from pathlib import Path


# 1. 创建结果目录
RESULT_DIR = Path("results")
RESULT_DIR.mkdir(exist_ok=True)


# 2. 原始目标函数
def objective(x):

    return x[0] ** 2


# 3. 约束违反程度
def constraint_violation(x):

    return max(0.0, 2.0 - x[0])


# 4. 构造罚函数
def penalty_function(x, r):

    violation = constraint_violation(x)

    return objective(x) + r * violation ** 2


# 5. 罚函数梯度
def penalty_gradient(x, r):

    violation = constraint_violation(x)

    gradient = 2 * x[0] - 2 * r * violation

    return np.array([gradient])


# 6. 理论最优解
def analytical_solution(r):

    return 2 * r / (1 + r)


# 7. 参数敏感性实验
def run_experiment():

    penalty_values = [
        0.1,
        1,
        10,
        100,
        1000,
        10000,
        100000,
        1000000
    ]

    records = []

    for r in penalty_values:

        x0 = np.array([0.0])

        result = minimize(
            penalty_function,
            x0,
            args=(r,),
            method="BFGS",
            jac=penalty_gradient,
            options={
                "gtol": 1e-8,
                "maxiter": 1000
            }
        )

        # 数值最优解
        x_numerical = result.x[0]

        # 解析最优解
        x_analytical = analytical_solution(r)

        # 解析解与数值解误差
        numerical_error = abs(
            x_numerical - x_analytical
        )

        # 与原约束最优解的距离
        solution_error = abs(
            x_numerical - 2.0
        )

        # 约束违反程度
        violation = constraint_violation(result.x)

        records.append({
            "Penalty": r,
            "Numerical_X": x_numerical,
            "Analytical_X": x_analytical,
            "Numerical_Error": numerical_error,
            "Solution_Error": solution_error,
            "Violation": violation,
            "Original_F": objective(result.x),
            "Penalty_F": result.fun,
            "Iterations": result.nit,
            "NFEV": result.nfev,
            "Success": result.success,
            "Message": str(result.message)
        })

    df = pd.DataFrame(records)

    return df


if __name__ == "__main__":

    df = run_experiment()

    print("===== 罚函数法参数敏感性实验 =====")

    print(
        df.drop(columns=["Message"]).to_string(
            index=False,
            float_format=lambda x: f"{x:.6e}"
        )
    )

    df.to_csv(
        RESULT_DIR / "penalty_results.csv",
        index=False
    )

    print("\n===== 实验检查 =====")

    print("实验次数：", len(df))

    print(
        "最大数值误差：",
        df["Numerical_Error"].max()
    )

    print(
        "最小约束违反程度：",
        df["Violation"].min()
    )

    print(
        "数值解与解析解是否一致：",
        np.allclose(
            df["Numerical_X"],
            df["Analytical_X"],
            atol=1e-6,
            rtol=0
        )
    )

    print(
        "约束违反程度是否单调递减：",
        df["Violation"].is_monotonic_decreasing
    )

    print(
        "算法是否全部成功停止：",
        df["Success"].all()
    )

    print("实验结果已保存。")