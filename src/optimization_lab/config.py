"""Read and validate an NSGA-II experiment."""
import json
import math
from pathlib import Path

OPERATORS = ("crossover_prob", "crossover_eta", "prob_var",
             "mutation_eta", "mutation_prob")


def load_config(path):
    with Path(path).open(encoding="utf-8-sig") as stream:
        return validate(json.load(stream))


def validate(data):
    required = {"problem", "n_var", "pop_size", "n_gen", "seed", *OPERATORS}
    if not isinstance(data, dict) or set(data) != required:
        raise ValueError(f"Expected exactly these fields: {sorted(required)}")
    cfg = data.copy()
    if cfg["problem"] not in ("ZDT1", "ZDT2"):
        raise ValueError("Expected ZDT1 or ZDT2")
    for name, minimum in (("n_var", 2), ("pop_size", 2), ("n_gen", 1), ("seed", 0)):
        if type(cfg[name]) is not int or cfg[name] < minimum:
            raise ValueError(f"{name} must be an integer >= {minimum}")
    # null 表示每个变量的变异概率为 1 / n_var
    if cfg["mutation_prob"] is None:
        cfg["mutation_prob"] = 1 / cfg["n_var"]
    for name in OPERATORS:
        value = cfg[name]
        if type(value) not in (int, float) or not math.isfinite(value):
            raise ValueError(f"Invalid number: {name}")
        if name.endswith("_eta"):
            if value <= 0:
                raise ValueError(f"{name} must be positive")
        elif not 0 <= value <= 1:
            raise ValueError(f"{name} must be in [0, 1]")
    return cfg
