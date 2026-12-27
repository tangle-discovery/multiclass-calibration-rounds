"""Read local files and reproduce both exact tables. Standard library only."""
from fractions import Fraction
from pathlib import Path
import json
import subprocess
import sys

directory = Path(__file__).resolve().parent


def body(name):
    return (directory / name).read_text(encoding="utf8")


inputs = body("input.json")
config = json.loads(inputs)
reference = json.loads(body("certificate.json"))
assert set(reference) == {"Harmonic", "TreeCal", "Peng"}
for name in ("orbits.py", "histories.py"):
    run = subprocess.run([sys.executable, "-c", body(name)], input=inputs,
                         text=True, capture_output=True, check=True)
    computed = json.loads(run.stdout)
    assert computed == reference, (name, computed, reference)
count = 0
for entries in reference.values():
    assert len(entries) == len(config["horizons"])
    for horizon, entry in zip(config["horizons"], entries):
        value = Fraction(entry)
        lower = Fraction(1, config["depth"]) - Fraction(2, config["colors"])
        assert lower * horizon <= value <= 2 * horizon
        count += 1
print(f"{count} exact scores agree across both enumerations and satisfy the finite bound.")

structural = json.loads(body("witness-certificate.json"))
for name in ("witness.py", "symbolic.py"):
    run = subprocess.run([sys.executable, "-c", body(name)], input=inputs,
                         text=True, capture_output=True, check=True)
    assert json.loads(run.stdout) == structural
assert structural["full"] == ["1/2", "1/3"]
assert Fraction(structural["omit_leaf"][0]) < Fraction(structural["full"][0])
assert Fraction(structural["use_past"][1]) > Fraction(structural["full"][1])
print("Both witness properties agree. Both degraded witnesses fail their targeted property.")
