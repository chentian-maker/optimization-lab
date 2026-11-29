
import numpy as np

from optimization_lab.problems.zdt1 import ZDT1
from optimization_lab.algorithms.population import Population
from optimization_lab.algorithms.offspring import generate_offspring
from optimization_lab.algorithms.environmental_selection import (
    environmental_selection,
)


def main():

    rng = np.random.default_rng(42)

    # Experiment settings
    pop_size = 100
    n_gen = 30

    problem = ZDT1(n_var=30)

    # 1. Initialize and evaluate the initial population.
    X = rng.random((pop_size, problem.n_var))
    parent = Population(X)
    parent.evaluate(problem)

    # Assign initial rank and crowding distance.
    parent = environmental_selection(
        parent,
        n_survive=pop_size,
    )

    initial_F = parent.F.copy()

    print("===== NSGA-II Full Evolution =====")
    print("Initial population:", parent.n_pop)
    print("Decision variables:", parent.n_var)
    print("Objectives:", problem.n_obj)

    # 2. Evolution loop.
    for generation in range(1, n_gen + 1):

        # Generate offspring using current rank and crowding.
        offspring = generate_offspring(
            population=parent,
            ranks=parent.rank,
            crowding=parent.crowding_distance,
            n_offspring=pop_size,
            rng=rng,
        )

        offspring.evaluate(problem)

        # Merge parent and offspring.
        merged = Population(
            np.vstack([parent.X, offspring.X])
        )
        merged.F = np.vstack([
            parent.F,
            offspring.F,
        ])

        # Environmental selection.
        parent = environmental_selection(
            merged,
            n_survive=pop_size,
        )

        if generation % 5 == 0 or generation == 1:
            print(
                f"Generation {generation:02d}: "
                f"population={parent.n_pop}, "
                f"best_f1={np.min(parent.F[:, 0]):.6f}, "
                f"best_f2={np.min(parent.F[:, 1]):.6f}"
            )

    # 3. Final checks.
    print("\n===== Final Results =====")

    print("Final population:", parent.n_pop)
    print("Final objective shape:", parent.F.shape)

    print(
        "Population size correct:",
        parent.n_pop == pop_size,
    )

    print(
        "Decision variables within bounds:",
        np.all((parent.X >= 0) & (parent.X <= 1)),
    )

    print(
        "Objective values finite:",
        np.all(np.isfinite(parent.F)),
    )

    print(
        "Ranks assigned:",
        parent.rank is not None
        and np.all(parent.rank >= 0),
    )

    print(
        "Crowding distances assigned:",
        parent.crowding_distance is not None
        and not np.any(np.isnan(parent.crowding_distance)),
    )

    print("\nInitial best f1:", np.min(initial_F[:, 0]))
    print("Final best f1:", np.min(parent.F[:, 0]))

    print("\nFirst five final objective vectors:")
    print(parent.F[:5])


if __name__ == "__main__":
    main()
