"""Validate published fixture checksums and recompute recorded statistics."""
from pathlib import Path
import hashlib
import json
import math
import statistics

ROOT = Path(__file__).resolve().parent
def read(name):
    return json.loads((ROOT / name).read_text(encoding="utf-8"))

for entry in read("fixture-manifest.json")["fixtures"]:
    blob = (ROOT / entry["file"]).read_bytes()
    assert len(blob) == entry["bytes"], entry["file"]
    assert hashlib.sha256(blob).hexdigest() == entry["sha256"], entry["file"]
    assert entry["reference_valid"] and entry["solids"] == 1
    print("Fixture checksum OK:", entry["file"])

mass = read("mass.json")
print("CPU medians (ms):")
for case in mass["cases"]:
    print(case["triangles"], end=" triangles: ")
    for label, result in case["results"].items():
        samples = result["ms"]
        assert len(samples) == mass["runs"]
        assert math.isclose(statistics.median(samples), result["median_ms"], abs_tol=1e-8)
        p95 = sorted(samples)[math.ceil(len(samples)*.95)-1]
        assert math.isclose(p95, result["p95_ms"], abs_tol=1e-8)
        print(f"{label}={statistics.median(samples):.3f}", end="  ")
    print()
for case in read("retest.json")["tests"]:
    for label, samples in case["raw_ms"].items():
        assert math.isclose(statistics.median(samples), case["medians"][label], abs_tol=1e-8)
        assert math.isclose(sorted(samples)[math.ceil(len(samples)*.95)-1], case["p95"][label], abs_tol=1e-8)
print("CPU and retest statistics verified from recorded raw values.")
print("No ZENTREKS runtime execution or independent import verification is performed by this script.")
