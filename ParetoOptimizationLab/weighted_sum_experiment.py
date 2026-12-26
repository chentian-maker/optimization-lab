import numpy as np
import matplotlib.pyplot as plt
import csv

from pathlib import Path
from scipy.optimize import minimize


def weighted_objective(x, w1, w2):
    """计算加权目标函数。"""

    value = x[0]

    f1 = value ** 2
    f2 = (value - 2) ** 2

    return w1 * f1 + w2 * f2


def analytical_solution(w1, w2):
    """计算理论最优解和最优目标值。"""

    x_star = 2 * w2
    j_star = 4 * w1 * w2

    return x_star, j_star


def main():

    print("===== 加权和法数值优化实验 =====")

    weights = np.linspace(0, 1, 11)

    results = []

    for w1 in weights:

        w2 = 1 - w1

        # 计算解析解
        x_exact, j_exact = analytical_solution(w1, w2)

        # 使用 SciPy 求解
        result = minimize(
            weighted_objective,
            x0=np.array([1.0]),
            args=(w1, w2),
            method="SLSQP",
            bounds=[(-1, 3)],
            options={
                "ftol": 1e-12,
                "maxiter": 1000
            }
        )

        if not result.success:
            raise RuntimeError(result.message)

        # 提取数值结果
        x_numeric = result.x[0]
        j_numeric = result.fun

        # 计算两个原始目标
        f1 = x_numeric ** 2
        f2 = (x_numeric - 2) ** 2

        # 误差分析
        x_error = abs(x_numeric - x_exact)
        j_error = abs(j_numeric - j_exact)

        results.append([
            w1,
            w2,
            x_exact,
            x_numeric,
            j_exact,
            j_numeric,
            f1,
            f2,
            x_error,
            j_error
        ])

    results = np.array(results)

    print("\n===== 解析解与数值解对比 =====")

    print(
        f"{'w1':>6}"
        f"{'w2':>6}"
        f"{'Exact':>12}"
        f"{'Numeric':>12}"
        f"{'Error':>15}"
    )

    for row in results:

        print(
            f"{row[0]:6.2f}"
            f"{row[1]:6.2f}"
            f"{row[2]:12.6f}"
            f"{row[3]:12.6f}"
            f"{row[8]:15.6e}"
        )

    max_x_error = np.max(results[:, 8])
    max_j_error = np.max(results[:, 9])

    print("\n===== 精度检查 =====")

    print("权重组合数量：", len(results))
    print("最优解最大绝对误差：", max_x_error)
    print("目标值最大绝对误差：", max_j_error)

    assert max_x_error < 1e-6
    assert max_j_error < 1e-8

    print("精度检查全部通过！")

    # 创建输出目录
    base_dir = Path(__file__).resolve().parent

    figures_dir = base_dir / "figures"
    results_dir = base_dir / "results"

    figures_dir.mkdir(exist_ok=True)
    results_dir.mkdir(exist_ok=True)

    # 保存实验数据
    csv_path = results_dir / "weighted_sum_results.csv"

    with open(
        csv_path,
        "w",
        newline="",
        encoding="utf-8-sig"
    ) as file:

        writer = csv.writer(file)

        writer.writerow([
            "w1", "w2",
            "x_exact", "x_numeric",
            "j_exact", "j_numeric",
            "f1", "f2",
            "x_error", "j_error"
        ])

        writer.writerows(results)

    # 创建绘图窗口
    fig, axes = plt.subplots(
        1, 3,
        figsize=(16, 5),
        constrained_layout=True
    )

    # 图1：权重与最优解
    axes[0].plot(
        results[:, 0],
        results[:, 2],
        color="royalblue",
        linewidth=2,
        label="Analytical"
    )

    axes[0].scatter(
        results[:, 0],
        results[:, 3],
        facecolors="none",
        edgecolors="crimson",
        s=65,
        label="Numerical"
    )

    axes[0].set_xlabel("Weight w1")
    axes[0].set_ylabel("Optimal x")
    axes[0].set_title("(a) Weight vs Optimal Solution")
    axes[0].legend()
    axes[0].grid(alpha=0.3)

    # 图2：加权和法得到的 Pareto 前沿
    f1_true = np.linspace(0, 4, 1000)
    f2_true = (np.sqrt(f1_true) - 2) ** 2

    axes[1].plot(
        f1_true,
        f2_true,
        color="royalblue",
        linewidth=2,
        label="True Pareto Front"
    )

    axes[1].scatter(
        results[:, 6],
        results[:, 7],
        color="crimson",
        s=45,
        label="Weighted Sum"
    )

    axes[1].set_xlabel("Objective f1")
    axes[1].set_ylabel("Objective f2")
    axes[1].set_title("(b) Weighted Sum Solutions")
    axes[1].legend()
    axes[1].grid(alpha=0.3)

    # 图3：数值误差
    axes[2].bar(
        results[:, 0],
        results[:, 8],
        width=0.06,
        color="mediumseagreen"
    )

    axes[2].set_xlabel("Weight w1")
    axes[2].set_ylabel("Absolute Error")
    axes[2].set_title("(c) Numerical Error")
    axes[2].grid(axis="y", alpha=0.3)

    fig.savefig(
        figures_dir / "weighted_sum_experiment.png",
        dpi=300,
        bbox_inches="tight"
    )

    print("\n实验数据已保存：", csv_path)
    print("实验图片已保存：weighted_sum_experiment.png")

    plt.show()


if __name__ == "__main__":
    main()