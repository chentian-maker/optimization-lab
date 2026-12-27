"""Reproducible NSGA-II experiments on the unit box."""
import csv
import json
import platform
from pathlib import Path
from tempfile import mkdtemp

import numpy as np

from .config import validate, OPERATORS
from .algorithms.population import Population
from .algorithms.environmental_selection import environmental_selection
from .algorithms.offspring import generate_offspring
from .problems.zdt1 import ZDT1
from .problems.zdt2 import ZDT2


def save_json(path, data):
    path.write_text(json.dumps(data, indent=2, allow_nan=False) + "\n", encoding="utf-8")


def run(config, output="results/nsga2"):
    cfg = validate(config)
    root = Path(output)
    root.mkdir(parents=True, exist_ok=True)
    folder = Path(mkdtemp(prefix=f"{cfg['problem']}_s{cfg['seed']}_", dir=root))
    save_json(folder / "config.json", cfg)

    n, d = cfg["pop_size"], cfg["n_var"]
    problem = {"ZDT1": ZDT1, "ZDT2": ZDT2}[cfg["problem"]](n_var=d)
    rng = np.random.default_rng(cfg["seed"])
    options = {key: cfg[key] for key in OPERATORS}
    parent = Population(rng.random((n, d)))
    parent.evaluate(problem)
    parent = environmental_selection(parent, n_survive=n)
    nfe = n

    with (folder / "history.csv").open("w", newline="", encoding="utf-8") as stream:
        log = csv.writer(stream)
        log.writerow(["generation", "nfe", "min_f1", "min_f2", "front_size"])
        # 第 0 代只评价初始种群。以后每代只评价新增子代。
        for generation in range(cfg["n_gen"] + 1):
            if generation:
                child = generate_offspring(
                    population=parent, ranks=parent.rank,
                    crowding=parent.crowding_distance, n_offspring=n,
                    rng=rng, **options
                )
                child.evaluate(problem)
                nfe += child.n_pop
                merged = Population(np.vstack([parent.X, child.X]))
                merged.F = np.vstack([parent.F, child.F])
                parent = environmental_selection(merged, n_survive=n)
            if not np.all((parent.X >= 0) & (parent.X <= 1)):
                raise ValueError("Decision variables outside [0,1]")
            size = int(np.count_nonzero(parent.rank == 0))
            log.writerow([generation, nfe, *parent.F.min(axis=0), size])
            stream.flush()
            if generation % 5 == 0 or generation == cfg["n_gen"]:
                print(f"Gen {generation:03d} | NFE {nfe} | Front size {size}")

    with (folder / "final_population.csv").open("w", newline="", encoding="utf-8") as stream:
        writer = csv.writer(stream)
        writer.writerow([f"x{i+1}" for i in range(d)] +
                        ["f1", "f2", "rank_zero_based", "crowding_distance"])
        for x, f, rank, cd in zip(parent.X, parent.F, parent.rank, parent.crowding_distance):
            writer.writerow([*x, *f, rank, cd])
    save_json(folder / "summary.json", {
        "problem": cfg["problem"], "seed": cfg["seed"], "nfe": nfe,
        "n_gen": generation, "front_size": size, "min_objectives": parent.F.min(axis=0).tolist(),
        "python": platform.python_version(), "numpy": np.__version__, "version": "0.2.0"
    })
    return folder
