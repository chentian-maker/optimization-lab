import numpy as np
import matplotlib.pyplot as plt
import csv

from pathlib import Path
from scipy.spatial.distance import cdist


def zdt1_front(f1):
    """ZDT1 真实 Pareto 前沿。"""

    return 1 - np.sqrt(f1)


def zdt2_front(f1):
    """ZDT2 真实 Pareto 前沿。"""

    return 1 - f1 ** 2


def weighted_sum_search(F, weights):
    """使用加权和法进行网格搜索。"""

    solutions = []

    for w1 in weights:

        w2 = 1 - w1

        # 计算加权目标函数
        J = w1 * F[:, 0] + w2 * F[:, 1]

        # 找到最小目标值对应的索引
        best_index = np.argmin(J)

        # 保存最优目标向量
        solutions.append(F[best_index])

    return np.array(solutions)


def calculate_igd(reference_front, obtained_front):
    """计算反向世代距离 IGD。"""

    distances = cdist(
        reference_front,
        obtained_front
    )

    min_distances = np.min(distances, axis=1)

    return np.mean(min_distances)


def save_results(path, weights, solutions):
    """保存不同权重对应的最优解。"""

    with open(
        path,
        "w",
        newline="",
        encoding="utf-8-sig"
    ) as file:

        writer = csv.writer(file)

        writer.writerow([
            "w1",
            "w2",
            "f1",
            "f2"
        ])

        for w1, solution in zip(weights, solutions):

            writer.writerow([
                w1,
                1 - w1,
                solution[0],
                solution[1]
            ])


def main():

    print("===== ZDT1 与 ZDT2 加权和法对比实验 =====")

    # 1. 生成前沿采样点
    f1 = np.linspace(0, 1, 10001)

    # 2. 构建真实 Pareto 前沿
    zdt1 = np.column_stack((
        f1,
        zdt1_front(f1)
    ))

    zdt2 = np.column_stack((
        f1,
        zdt2_front(f1)
    ))

    # 3. 生成101组权重
    weights = np.linspace(0, 1, 101)

    # 4. 分别进行加权和搜索
    solutions1 = weighted_sum_search(zdt1, weights)
    solutions2 = weighted_sum_search(zdt2, weights)

    # 5. 去除重复解
    unique1 = np.unique(solutions1, axis=0)
    unique2 = np.unique(solutions2, axis=0)

    # 6. 计算 IGD
    igd1 = calculate_igd(zdt1, unique1)
    igd2 = calculate_igd(zdt2, unique2)

    print("\n===== ZDT1 实验结果 =====")

    print("权重数量：", len(weights))
    print("唯一解数量：", len(unique1))
    print("重复解数量：", len(weights) - len(unique1))
    print(f"IGD：{igd1:.8f}")

    print("\n===== ZDT2 实验结果 =====")

    print("权重数量：", len(weights))
    print("唯一解数量：", len(unique2))
    print("重复解数量：", len(weights) - len(unique2))
    print(f"IGD：{igd2:.8f}")

    print("\nZDT2 获得的唯一解：")
    print(unique2)

    # 7. 权重数量敏感性分析
    print("\n===== 权重数量敏感性分析 =====")

    print(
        f"{'Weights':>10}"
        f"{'ZDT1':>12}"
        f"{'ZDT2':>12}"
    )

    weight_counts = [11, 51, 101, 201, 501]

    counts1 = []
    counts2 = []

    for n_weights in weight_counts:

        current_weights = np.linspace(0, 1, n_weights)

        s1 = weighted_sum_search(
            zdt1,
            current_weights
        )

        s2 = weighted_sum_search(
            zdt2,
            current_weights
        )

        n1 = len(np.unique(s1, axis=0))
        n2 = len(np.unique(s2, axis=0))

        counts1.append(n1)
        counts2.append(n2)

        print(
            f"{n_weights:10d}"
            f"{n1:12d}"
            f"{n2:12d}"
        )

    # 8. 正确性验证
    assert len(unique1) > 2
    assert len(unique2) == 2

    assert np.allclose(
        unique2,
        [[0, 1], [1, 0]]
    )

    assert all(n == 2 for n in counts2)

    print("\n全部检查通过！")

    # 9. 创建输出目录
    base_dir = Path(__file__).resolve().parent

    figures_dir = base_dir / "figures"
    results_dir = base_dir / "results"

    figures_dir.mkdir(exist_ok=True)
    results_dir.mkdir(exist_ok=True)

    # 10. 保存原始数据
    save_results(
        results_dir / "zdt1_weighted_sum.csv",
        weights,
        solutions1
    )

    save_results(
        results_dir / "zdt2_weighted_sum.csv",
        weights,
        solutions2
    )

    # 保存敏感性分析数据
    np.savetxt(
        results_dir / "weight_sensitivity.csv",
        np.column_stack((
            weight_counts,
            counts1,
            counts2
        )),
        delimiter=",",
        header="Weights,ZDT1,ZDT2",
        comments="",
        fmt="%d"
    )

    # 11. 科研可视化
    fig, axes = plt.subplots(
        1, 3,
        figsize=(16, 5),
        constrained_layout=True
    )

    # 图1：ZDT1
    axes[0].plot(
        zdt1[:, 0],
        zdt1[:, 1],
        color="royalblue",
        linewidth=2,
        label="True Pareto Front"
    )

    axes[0].scatter(
        unique1[:, 0],
        unique1[:, 1],
        facecolors="none",
        edgecolors="crimson",
        s=30,
        zorder=3,
        label="Weighted Sum"
    )

    axes[0].set_title("(a) ZDT1 - Convex Front")
    axes[0].set_xlabel("f1")
    axes[0].set_ylabel("f2")
    axes[0].legend()
    axes[0].grid(alpha=0.3)

    # 图2：ZDT2
    axes[1].plot(
        zdt2[:, 0],
        zdt2[:, 1],
        color="royalblue",
        linewidth=2,
        label="True Pareto Front"
    )

    axes[1].scatter(
        unique2[:, 0],
        unique2[:, 1],
        color="crimson",
        s=80,
        zorder=3,
        label="Weighted Sum"
    )

    axes[1].set_title("(b) ZDT2 - Non-convex Front")
    axes[1].set_xlabel("f1")
    axes[1].set_ylabel("f2")
    axes[1].legend()
    axes[1].grid(alpha=0.3)

    # 图3：权重数量敏感性分析
    axes[2].plot(
        weight_counts,
        counts1,
        "o-",
        color="royalblue",
        linewidth=2,
        label="ZDT1"
    )

    axes[2].plot(
        weight_counts,
        counts2,
        "s-",
        color="crimson",
        linewidth=2,
        label="ZDT2"
    )

    axes[2].set_title("(c) Weight Sensitivity")
    axes[2].set_xlabel("Number of Weights")
    axes[2].set_ylabel("Number of Unique Solutions")
    axes[2].legend()
    axes[2].grid(alpha=0.3)

    fig.savefig(
        figures_dir / "zdt_weighted_sum_comparison.png",
        dpi=300,
        bbox_inches="tight"
    )

    print("\n实验数据已保存至 results 文件夹")
    print("实验图片已保存至 figures 文件夹")

    plt.show()


if __name__ == "__main__":
    main()