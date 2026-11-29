
import numpy as np

from optimization_lab.problems.zdt1 import ZDT1
from optimization_lab.algorithms.population import Population
from optimization_lab.algorithms.offspring import generate_offspring
from optimization_lab.algorithms.environmental_selection import (
    fast_non_dominated_sort,
    environmental_selection,
)


def main():

    rng = np.random.default_rng(42)

    # 1. Create the ZDT1 problem.
    problem = ZDT1(n_var=30)

    # 2. Initialize 100 parent individuals.
    X_parent = rng.random((100, 30))
    parent = Population(X_parent)
    parent.evaluate(problem)

    # 3. Calculate actual parent ranks and crowding distances.
    parent_fronts = fast_non_dominated_sort(parent.F)

    parent_ranks = np.zeros(parent.n_pop, dtype=int)
    parent_crowding = np.zeros(parent.n_pop, dtype=float)

    for rank, front in enumerate(parent_fronts):
        front = np.asarray(front, dtype=int)
        parent_ranks[front] = rank

        from optimization_lab.algorithms.environmental_selection import (
            calculate_crowding_distance,
        )

        parent_crowding[front] = calculate_crowding_distance(
            parent.F[front]
        )

    # 4. Generate 100 offspring.
    offspring = generate_offspring(
        population=parent,
        ranks=parent_ranks,
        crowding=parent_crowding,
        n_offspring=100,
        rng=rng,
    )

    offspring.evaluate(problem)

    # 5. Merge parents and offspring.
    merged = Population(
        np.vstack([parent.X, offspring.X])
    )
    merged.F = np.vstack([parent.F, offspring.F])

    # 6. Select 100 survivors.
    next_generation = environmental_selection(
        merged,
        n_survive=100,
    )

    # 7. Display results.
    print("===== NSGA-II 环境选择实验 =====")

    print("父代数量：", parent.n_pop)
    print("子代数量：", offspring.n_pop)
    print("合并种群数量：", merged.n_pop)
    print("下一代数量：", next_generation.n_pop)

    print("\n===== 合并种群 Pareto 层分布 =====")

    fronts = fast_non_dominated_sort(merged.F)

    for rank, front in enumerate(fronts):
        print(f"Rank {rank}: {len(front)} 个个体")

    print("\n===== 下一代信息 =====")

    unique_ranks, rank_counts = np.unique(
        next_generation.rank,
        return_counts=True,
    )

    for rank, count in zip(unique_ranks, rank_counts):
        print(f"Rank {rank}: {count} 个个体")

    print(
        "拥挤距离包含无穷大边界值：",
        np.any(np.isinf(next_generation.crowding_distance)),
    )

    print("\n===== 数据正确性检查 =====")

    print(
        "合并种群数量正确：",
        merged.n_pop == 200,
    )

    print(
        "下一代数量正确：",
        next_generation.n_pop == 100,
    )

    print(
        "下一代决策变量在边界内：",
        np.all(
            (next_generation.X >= 0)
            & (next_generation.X <= 1)
        ),
    )

    print(
        "下一代目标函数值有效：",
        np.all(np.isfinite(next_generation.F)),
    )

    print(
        "下一代个体均来自合并种群：",
        all(
            np.any(np.all(merged.X == x, axis=1))
            for x in next_generation.X
        ),
    )

    print(
        "父代没有被修改：",
        np.allclose(parent.X, X_parent),
    )

    print("\n前5个下一代个体的目标函数值：")
    print(next_generation.F[:5])


if __name__ == "__main__":
    main()
