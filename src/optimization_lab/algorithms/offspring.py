"""Offspring generation for evolutionary algorithms."""

import numpy as np

from .population import Population
from .selection import tournament_selection
from .crossover import sbx_crossover
from .mutation import polynomial_mutation


def generate_offspring(
    population,
    ranks,
    crowding,
    n_offspring=None,
    xl=0.0,
    xu=1.0,
    crossover_prob=0.9,
    crossover_eta=20.0,
    prob_var=0.5,
    mutation_eta=20.0,
    mutation_prob=None,
    rng=None,
):
    """Generate offspring using selection, crossover and mutation."""

    if not isinstance(population, Population):
        raise TypeError("population must be a Population object.")

    if rng is None:
        rng = np.random.default_rng()

    if n_offspring is None:
        n_offspring = population.n_pop

    if (
        not isinstance(n_offspring, (int, np.integer))
        or isinstance(n_offspring, (bool, np.bool_))
        or n_offspring <= 0
    ):
        raise ValueError("n_offspring must be a positive integer.")

    ranks = np.asarray(ranks)
    crowding = np.asarray(crowding, dtype=float)

    if ranks.shape != (population.n_pop,):
        raise ValueError("Invalid ranks shape.")

    if crowding.shape != (population.n_pop,):
        raise ValueError("Invalid crowding shape.")

    # 计算需要进行多少次交叉
    n_matings = (n_offspring + 1) // 2

    # 选择每次交叉所需要的两个父母
    parent_indices = tournament_selection(
        ranks,
        crowding,
        n_select=2 * n_matings,
        rng=rng,
    )

    offspring_list = []

    # 逐对生成子代
    for i in range(n_matings):

        # 获取两个父代的决策变量
        parent1 = population.X[parent_indices[2 * i]]
        parent2 = population.X[parent_indices[2 * i + 1]]

        # SBX 交叉
        child1, child2 = sbx_crossover(
            parent1,
            parent2,
            xl=xl,
            xu=xu,
            eta=crossover_eta,
            prob=crossover_prob,
            prob_var=prob_var,
            rng=rng,
        )

        # 多项式变异
        child1 = polynomial_mutation(
            child1,
            xl=xl,
            xu=xu,
            eta=mutation_eta,
            prob=mutation_prob,
            rng=rng,
        )

        child2 = polynomial_mutation(
            child2,
            xl=xl,
            xu=xu,
            eta=mutation_eta,
            prob=mutation_prob,
            rng=rng,
        )

        offspring_list.append(child1)
        offspring_list.append(child2)

    # 转换成二维决策变量矩阵，并控制数量
    X_offspring = np.asarray(
        offspring_list[:n_offspring],
        dtype=float,
    )

    return Population(X_offspring)