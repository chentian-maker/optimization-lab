import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from pathlib import Path

from optimization_lab.algorithms.environmental_selection import (
    dominates,
    fast_non_dominated_sort,
    calculate_crowding_distance
)


# 1. 创建结果目录
RESULT_DIR = Path("results") / "pareto_sorting"

RESULT_DIR.mkdir(
    parents=True,
    exist_ok=True
)


# 2. 初始化目标函数矩阵
F = np.array([
    [1, 7],
    [2, 5],
    [3, 3],
    [5, 2],
    [7, 1],
    [4, 6],
    [6, 4],
    [7, 7],
    [8, 8],
    [5, 5]
], dtype=float)


# 3. 个体名称
names = np.array(list("ABCDEFGHIJ"))

n = len(F)


# 4. 统计初始支配关系
domination_count = np.zeros(n, dtype=int)

dominated_sets = []

for i in range(n):

    dominated = []

    for j in range(n):

        if i == j:
            continue

        if dominates(F[i], F[j]):

            dominated.append(names[j])

        if dominates(F[j], F[i]):

            domination_count[i] += 1

    dominated_sets.append(
        ",".join(dominated)
    )


# 5. 调用已有的非支配排序
fronts = fast_non_dominated_sort(F)


# 6. 保存Rank和拥挤距离
ranks = np.zeros(n, dtype=int)

crowding = np.zeros(n, dtype=float)


print("===== 非支配排序实验 =====")

print("种群数量：", n)

print("目标数量：", F.shape[1])

print("非支配层数量：", len(fronts))


for rank, front in enumerate(fronts, start=1):

    indices = np.array(front, dtype=int)

    ranks[indices] = rank

    crowding[indices] = (
        calculate_crowding_distance(F[indices])
    )

    print(
        f"Rank {rank}:",
        ", ".join(names[indices])
    )


# 7. 整理实验数据
df = pd.DataFrame({
    "Individual": names,
    "F1": F[:, 0],
    "F2": F[:, 1],
    "Domination_Count": domination_count,
    "Dominated_Set": dominated_sets,
    "Rank": ranks,
    "Crowding_Distance": crowding
})


print("\n===== 个体详细信息 =====")

print(df.to_string(index=False))


# 8. 保存实验数据
df.to_csv(
    RESULT_DIR / "non_dominated_results.csv",
    index=False
)


# 9. 自动检查分层合理性
all_indices = [
    i
    for front in fronts
    for i in front
]

assert sorted(all_indices) == list(range(n))

assert np.all(ranks >= 1)

assert np.array_equal(
    ranks == 1,
    domination_count == 0
)


# 验证每个个体的层级
for i in range(n):

    dominator_ranks = [
        ranks[j]
        for j in range(n)
        if dominates(F[j], F[i])
    ]

    expected_rank = (
        1 + max(dominator_ranks, default=0)
    )

    assert ranks[i] == expected_rank


print("\n===== 实验检查 =====")

print("所有个体均完成分层：True")

print("不存在遗漏或重复分层：True")

print("支配关系与Rank一致：True")


# 10. 可视化
fig, ax = plt.subplots(
    figsize=(10, 8)
)

colors = [
    "#2563EB",
    "#16A34A",
    "#EA580C",
    "#DC2626",
    "#9333EA"
]


for rank, front in enumerate(fronts, start=1):

    indices = np.array(front, dtype=int)

    color = colors[(rank - 1) % len(colors)]

    # 按第一个目标排序，方便绘图
    order = np.argsort(F[indices, 0])

    sorted_indices = indices[order]

    ax.scatter(
        F[indices, 0],
        F[indices, 1],
        color=color,
        s=110,
        label=f"Rank {rank}",
        edgecolors="black",
        linewidths=0.6,
        zorder=3
    )

    # 虚线用于辅助识别分层
    if len(indices) > 1:

        ax.plot(
            F[sorted_indices, 0],
            F[sorted_indices, 1],
            "--",
            color=color,
            alpha=0.6
        )


# 11. 标注个体名称
for i in range(n):

    ax.annotate(
        names[i],
        (F[i, 0], F[i, 1]),
        xytext=(8, 8),
        textcoords="offset points",
        fontsize=12,
        fontweight="bold"
    )


ax.set_xlabel("Objective f1 (Minimize)")

ax.set_ylabel("Objective f2 (Minimize)")

ax.set_title(
    "Fast Non-dominated Sorting",
    fontsize=15
)

ax.set_xlim(0, 9)
ax.set_ylim(0, 9)

ax.set_aspect("equal")

ax.grid(alpha=0.3)

ax.legend()

plt.tight_layout()

plt.savefig(
    RESULT_DIR / "non_dominated_fronts.png",
    dpi=300,
    bbox_inches="tight"
)


print("\n实验数据与图像已保存。")

plt.show()