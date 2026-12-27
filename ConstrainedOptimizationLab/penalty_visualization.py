import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from pathlib import Path


RESULT_DIR = Path("results")


# 1. 读取实验数据
df = pd.read_csv(
    RESULT_DIR / "penalty_results.csv"
)


# 2. 计算二维罚函数Hessian条件数
condition_numbers = []

for r in df["Penalty"]:

    H = np.array([
        [2 + 2 * r, 0],
        [0, 2]
    ])

    condition_number = np.linalg.cond(H)

    condition_numbers.append(condition_number)


df["Condition_Number"] = condition_numbers


# 3. 保存完整数据
df.to_csv(
    RESULT_DIR / "penalty_analysis.csv",
    index=False
)


# 4. 创建画布
fig, axes = plt.subplots(
    2, 2,
    figsize=(14, 10)
)


# 图1：不同惩罚系数下的函数形状
x = np.linspace(-1, 4, 1000)

for r in [0.1, 1, 10, 100]:

    y = x ** 2 + r * np.maximum(0, 2 - x) ** 2

    axes[0, 0].plot(
        x,
        y,
        label=f"r={r}"
    )

axes[0, 0].axvline(
    2,
    color="black",
    linestyle="--",
    label="Constraint boundary"
)

axes[0, 0].set_ylim(0, 20)
axes[0, 0].set_title("Penalty Functions")
axes[0, 0].set_xlabel("x")
axes[0, 0].set_ylabel("P(x, r)")
axes[0, 0].grid(alpha=0.3)
axes[0, 0].legend()


# 图2：解析解与数值解
axes[0, 1].semilogx(
    df["Penalty"],
    df["Numerical_X"],
    "o-",
    label="Numerical solution"
)

axes[0, 1].semilogx(
    df["Penalty"],
    df["Analytical_X"],
    "--",
    label="Analytical solution"
)

axes[0, 1].axhline(
    2,
    color="red",
    linestyle=":",
    label="Constrained optimum"
)

axes[0, 1].set_title("Solution Convergence")
axes[0, 1].set_xlabel("Penalty coefficient")
axes[0, 1].set_ylabel("Optimal x")
axes[0, 1].grid(alpha=0.3)
axes[0, 1].legend()


# 图3：约束违反程度
axes[1, 0].loglog(
    df["Penalty"],
    df["Violation"],
    "o-",
    color="green",
    label="Constraint violation"
)

axes[1, 0].set_title("Constraint Violation")
axes[1, 0].set_xlabel("Penalty coefficient")
axes[1, 0].set_ylabel("Violation")
axes[1, 0].grid(True, which="both", alpha=0.3)
axes[1, 0].legend()


# 图4：Hessian条件数
axes[1, 1].loglog(
    df["Penalty"],
    df["Condition_Number"],
    "s-",
    color="red",
    label="Hessian condition number"
)

axes[1, 1].set_title("Numerical Conditioning")
axes[1, 1].set_xlabel("Penalty coefficient")
axes[1, 1].set_ylabel("Condition number")
axes[1, 1].grid(True, which="both", alpha=0.3)
axes[1, 1].legend()


plt.tight_layout()

plt.savefig(
    RESULT_DIR / "penalty_visualization.png",
    dpi=300,
    bbox_inches="tight"
)


print("===== 二维罚函数条件数分析 =====")

print(
    df[
        [
            "Penalty",
            "Violation",
            "Condition_Number"
        ]
    ].to_string(index=False)
)

print(
    "条件数理论验证：",
    np.allclose(
        df["Condition_Number"],
        1 + df["Penalty"]
    )
)

print("实验图像已保存。")

plt.show()