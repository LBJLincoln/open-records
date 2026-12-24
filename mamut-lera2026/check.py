"""Check the solutions in Lera2026-r1-951-solutions.zip with the keepers' own library.

    python3 check.py               all 951 solutions (a few minutes of processor time)
    python3 check.py --sample 60   60 solutions drawn at random
    python3 check.py --repo DIR    use a copy of the keepers' repository that you already have

Needs Python 3.11 or newer, git and an internet connection. Nothing is sent. The program makes a shallow copy
of github.com/ANR-MAMUT/MAMUT-routing-Lera2026 and an own Python environment with mamut-routing-lib 0.13.0,
both in downloads/. For every solution the library works out the Duration (exact rational arithmetic) and
tests every rule; so that this is fast, it loads only the arcs that the routes use. The listed solution of the
same instance goes the same way, so the comparison is always with the table as it stands now.
The last line says PASS or FAIL.
"""
import csv
import functools
import json
import os
import random
import subprocess
import sys
import venv
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
STORE = os.path.join(HERE, "downloads")
SOURCE = "https://github.com/ANR-MAMUT/MAMUT-routing-Lera2026.git"
LIBRARY = "mamut-routing-lib==0.13.0"


def option(name):
    return sys.argv[sys.argv.index(name) + 1] if name in sys.argv else None


def main():
    os.makedirs(STORE, exist_ok=True)
    repo = option("--repo") or os.path.join(STORE, "MAMUT-routing-Lera2026")
    if not os.path.isdir(repo):
        subprocess.run(["git", "clone", "--quiet", "--depth", "1", SOURCE, repo], check=True)
    try:
        import mamut_routing_lib  # noqa: F401
    except ImportError:
        python = os.path.join(STORE, "venv", "bin", "python")
        if "--inside" in sys.argv:
            raise
        if not os.path.exists(python):
            venv.create(os.path.join(STORE, "venv"), with_pip=True)
            subprocess.run([python, "-m", "pip", "install", "--quiet", LIBRARY], check=True)
        return subprocess.run([python, os.path.abspath(__file__), *sys.argv[1:], "--inside"], check=False).returncode

    from mamut_routing_lib.models import BenchmarkSolution
    from mamut_routing_lib.td import igp
    from mamut_routing_lib.td.checker import check_td_solution
    from mamut_routing_lib.td.selected_arcs import load_td_instance_for_routes

    # Up to six instances share one categories file. Keeping the last ones in memory changes no result.
    igp.load_instance_categories = functools.lru_cache(maxsize=2)(igp.load_instance_categories)

    def value(instance, name, routes):
        loaded = load_td_instance_for_routes(instance, routes, collection_root=repo, verify_sidecar_sha256=True)
        result = check_td_solution(loaded, BenchmarkSolution(instance_name=name, routes=routes, cost=None, metadata={}))
        return result.status.value, result.routing_cost

    with open(os.path.join(HERE, "values.csv"), encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle))
    box = zipfile.ZipFile(os.path.join(HERE, "Lera2026-r1-951-solutions.zip"))
    complete = {n for n in box.namelist() if n.endswith(".solution.json")} == {r["file"] for r in rows}
    if option("--sample"):
        rows = random.sample(rows, int(option("--sample")))
    rows.sort(key=lambda r: (r["instance"].rsplit("-", 1)[0], r["file"]))
    good = better = 0
    for number, row in enumerate(rows, 1):
        solution = json.loads(box.read(row["file"]))
        instance = os.path.join(repo, row["file"].replace(".solution.json", ".vrp.json"))
        with open(instance.replace(".vrp.json", ".bks.Duration.json"), encoding="utf-8") as handle:
            listed = json.load(handle)
        status, ours = value(instance, solution["instance_name"], solution["routes"])
        listed_status, theirs = value(instance, listed["instance_name"], listed["routes"])
        fine = status == "valid" and abs(ours - float(row["our_duration"])) < 1e-6 and theirs == listed["cost"]
        good += fine
        better += status == "valid" and ours < listed["cost"]
        if not fine or number % 50 == 0 or number == len(rows) or len(rows) <= 100:
            print("%4d of %d  %s  %s  ours %s  listed %s (%s)  %s" % (
                number, len(rows), row["file"], status, ours, theirs, listed_status, "ok" if fine else "FAILED"), flush=True)
    print("%d of %d shorter than the solution listed now" % (better, len(rows)))
    passed = good == len(rows) > 0 and complete
    print("%s: %d of %d solutions valid with the stated Duration" % ("PASS" if passed else "FAIL", good, len(rows)))
    return 0 if passed else 1


if __name__ == "__main__":
    sys.exit(main())
