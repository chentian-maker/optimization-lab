
"""Environmental selection for NSGA-II."""

import numpy as np

from .population import Population


def dominates(a, b):
    """Return True if solution a dominates solution b (minimization)."""
    return np.all(a <= b) and np.any(a < b)


def fast_non_dominated_sort(F):
    """Sort objective vectors into non-dominated fronts."""

    F = np.asarray(F, dtype=float)

    if F.ndim != 2 or F.shape[0] == 0 or F.shape[1] == 0:
        raise ValueError("F must be a non-empty 2D array.")

    if not np.all(np.isfinite(F)):
        raise ValueError("F must contain only finite values.")

    n = len(F)
    domination_count = np.zeros(n, dtype=int)
    dominated_solutions = [[] for _ in range(n)]
    fronts = [[]]

    # Compare every pair of individuals.
    for i in range(n):
        for j in range(i + 1, n):

            if dominates(F[i], F[j]):
                dominated_solutions[i].append(j)
                domination_count[j] += 1

            elif dominates(F[j], F[i]):
                dominated_solutions[j].append(i)
                domination_count[i] += 1

    # Rank 0 contains individuals not dominated by anyone.
    for i in range(n):
        if domination_count[i] == 0:
            fronts[0].append(i)

    # Generate subsequent fronts.
    current = 0

    while current < len(fronts) and fronts[current]:

        next_front = []

        for i in fronts[current]:
            for j in dominated_solutions[i]:
                domination_count[j] -= 1

                if domination_count[j] == 0:
                    next_front.append(j)

        if next_front:
            fronts.append(next_front)

        current += 1

    return fronts


def calculate_crowding_distance(F):
    """Calculate crowding distance for one non-dominated front."""

    F = np.asarray(F, dtype=float)

    if F.ndim != 2 or F.shape[0] == 0 or F.shape[1] == 0:
        raise ValueError("F must be a non-empty 2D array.")

    if not np.all(np.isfinite(F)):
        raise ValueError("F must contain only finite values.")

    n, n_obj = F.shape
    distance = np.zeros(n, dtype=float)

    if n <= 2:
        distance[:] = np.inf
        return distance

    for m in range(n_obj):

        order = np.argsort(F[:, m], kind="stable")

        # Preserve boundary solutions.
        distance[order[0]] = np.inf
        distance[order[-1]] = np.inf

        f_min = F[order[0], m]
        f_max = F[order[-1], m]
        span = f_max - f_min

        if span == 0:
            continue

        for i in range(1, n - 1):

            index = order[i]

            if np.isinf(distance[index]):
                continue

            previous_value = F[order[i - 1], m]
            next_value = F[order[i + 1], m]

            distance[index] += (
                next_value - previous_value
            ) / span

    return distance


def environmental_selection(population, n_survive=None):
    """Select the next generation using NSGA-II."""

    if not isinstance(population, Population):
        raise TypeError("population must be a Population object.")

    if population.F is None:
        raise ValueError("Population must be evaluated first.")

    if n_survive is None:
        n_survive = population.n_pop // 2

    if (
        not isinstance(n_survive, (int, np.integer))
        or isinstance(n_survive, (bool, np.bool_))
        or not 1 <= n_survive <= population.n_pop
    ):
        raise ValueError("Invalid n_survive.")

    F = population.F

    # Step 1: Non-dominated sorting.
    fronts = fast_non_dominated_sort(F)

    selected = []
    ranks = np.full(population.n_pop, -1, dtype=int)
    crowding = np.zeros(population.n_pop, dtype=float)

    # Step 2: Fill the next generation front by front.
    for rank, front in enumerate(fronts):

        front = np.asarray(front, dtype=int)
        ranks[front] = rank

        front_crowding = calculate_crowding_distance(F[front])
        crowding[front] = front_crowding

        remaining = n_survive - len(selected)

        if remaining <= 0:
            break

        if len(front) <= remaining:
            selected.extend(front.tolist())

        else:
            # Step 3: Keep the most widely distributed solutions.
            order = np.argsort(
                -front_crowding,
                kind="stable",
            )

            selected.extend(front[order[:remaining]].tolist())
            break

    selected = np.asarray(selected, dtype=int)

    # Construct the next generation.
    survivors = Population(population.X[selected])
    survivors.F = population.F[selected].copy()
    survivors.rank = ranks[selected].copy()
    survivors.crowding_distance = crowding[selected].copy()

    return survivors
