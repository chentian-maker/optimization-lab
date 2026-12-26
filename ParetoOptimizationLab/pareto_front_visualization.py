import numpy as np
import matplotlib.pyplot as plt

from pathlib import Path

from pareto_dominance_demo import find_non_dominated


def evaluate(x):
    """计算两个目标函数。"""

    f1 = x ** 2
    f2 = (x - 2) ** 2

    return np.column_stack((f1, f2))


def main():

    print("===== Pareto 最优解集与前沿可视化实验 =====")

    # 1. 生成决策变量
    x = np.linspace(-1, 3, 401)

    # 2. 计算目标函数
    F = evaluate(x)

    # 3. 识别非支配解
    mask = find_non_dominated(F)

    # 4. 提取非支配解
    pareto_x = x[mask]
    pareto_F = F[mask]

    # 5. 生成理论 Pareto 前沿
    theoretical_f1 = np.linspace(0, 4, 1000)
    theoretical_f2 = (np.sqrt(theoretical_f1) - 2) ** 2

    # 6. 正确性验证
    expected_mask = (x >= 0) & (x <= 2)

    error = np.abs(
        pareto_F[:, 1]
        - (np.sqrt(pareto_F[:, 0]) - 2) ** 2
    )

    print("\n===== 数据统计 =====")

    print("决策变量数量：", len(x))
    print("目标函数矩阵形状：", F.shape)
    print("非支配解数量：", len(pareto_x))
    print("被支配解数量：", np.sum(~mask))

    print("\n===== Pareto 最优解集 =====")

    print("最小决策变量：", np.min(pareto_x))
    print("最大决策变量：", np.max(pareto_x))

    print("\n===== 正确性验证 =====")

    print(
        "最优解集识别正确：",
        np.array_equal(mask, expected_mask)
    )

    print("前沿最大绝对误差：", np.max(error))

    assert np.array_equal(mask, expected_mask)
    assert np.max(error) < 1e-10

    # 7. 创建绘图窗口
    fig, axes = plt.subplots(
        1, 2,
        figsize=(13, 5.5),
        constrained_layout=True
    )

    # 8. 左图：决策空间
    axes[0].plot(
        x, F[:, 0],
        color="royalblue",
        linewidth=2,
        label="f1(x) = x²"
    )

    axes[0].plot(
        x, F[:, 1],
        color="darkorange",
        linewidth=2,
        label="f2(x) = (x - 2)²"
    )

    axes[0].axvspan(
        0, 2,
        color="mediumseagreen",
        alpha=0.2,
        label="Pareto Set"
    )

    axes[0].set_xlabel("Decision Variable x")
    axes[0].set_ylabel("Objective Value")
    axes[0].set_title("(a) Pareto Set in Decision Space")
    axes[0].legend()
    axes[0].grid(alpha=0.3)

    # 9. 右图：目标空间
    axes[1].scatter(
        F[~mask, 0],
        F[~mask, 1],
        color="gray",
        s=15,
        alpha=0.5,
        label="Dominated Solutions"
    )

    axes[1].plot(
        theoretical_f1,
        theoretical_f2,
        color="royalblue",
        linewidth=2.5,
        label="True Pareto Front"
    )

    axes[1].scatter(
        pareto_F[::5, 0],
        pareto_F[::5, 1],
        facecolors="none",
        edgecolors="crimson",
        s=35,
        label="Non-dominated Solutions"
    )

    axes[1].set_xlabel("Objective f1")
    axes[1].set_ylabel("Objective f2")
    axes[1].set_title("(b) Pareto Front in Objective Space")
    axes[1].legend()
    axes[1].grid(alpha=0.3)

    # 10. 保存科研图片
    output_dir = Path(__file__).resolve().parent / "figures"

    output_dir.mkdir(exist_ok=True)

    fig.savefig(
        output_dir / "pareto_front.png",
        dpi=300,
        bbox_inches="tight"
    )

    print("\n图片已保存：figures/pareto_front.png")
    print("全部检查通过！")

    plt.show()


if __name__ == "__main__":
    main()