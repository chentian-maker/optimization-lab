import csv
import json
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from optimization_lab.config import load_config, validate
from optimization_lab.runner import run

ROOT = Path(__file__).resolve().parents[1]


class TestRunner(unittest.TestCase):
    def setUp(self):
        self.cfg = load_config(ROOT / "configs/nsga2_zdt1.json")
        self.cfg.update(pop_size=10, n_gen=2)

    def test_configuration(self):
        self.assertEqual(self.cfg["mutation_prob"], 1/30)
        for change in (dict(problem="ZDT9"), dict(seed=True), dict(n_gen=0),
                       dict(prob_var=-1), dict(mutation_prob=2), dict(pop_size=1),
                       dict(crossover_eta=0), dict(extra=0)):
            with self.subTest(change=change), self.assertRaises(ValueError):
                validate(self.cfg | change)

    def test_repeat(self):
        with TemporaryDirectory() as tmp:
            a, b = run(self.cfg, tmp), run(self.cfg, tmp)
            self.assertNotEqual(a, b)
            for name in ("config.json", "history.csv", "final_population.csv", "summary.json"):
                self.assertEqual((a/name).read_bytes(), (b/name).read_bytes())

    def test_budget_and_population(self):
        with TemporaryDirectory() as tmp:
            for problem in ("ZDT1", "ZDT2"):
                p = run(self.cfg | dict(problem=problem), tmp)
                with (p/"history.csv").open() as f:
                    rows = list(csv.DictReader(f))
                self.assertEqual([int(r["nfe"]) for r in rows], [10, 20, 30])
                self.assertEqual(json.loads((p/"summary.json").read_text())["nfe"], 30)
                with (p/"final_population.csv").open() as f:
                    pop = list(csv.DictReader(f))
                self.assertEqual(len(pop), 10)
                self.assertEqual(sum(r["rank_zero_based"] == "0" for r in pop),
                                 int(rows[-1]["front_size"]))
