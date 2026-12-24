"""Check the plans XTW-*.sol of this folder against the rules of CVRPLIB's set XTW.

    python3 check.py            fetch the three instances from CVRPLIB and check every plan
    python3 check.py --table    also read the value lists of CVRPLIB now and compare

Python 3.8 or newer is enough, nothing is installed, nothing is sent. Rules, from the page of the set: every
customer exactly once, load at most Q, service begins inside the time window (waiting is allowed), back at the
depot in time, every leg rounded to the nearest whole number. Fewer routes come first, then the shorter distance.
Only whole numbers are used. The official check of CVRPLIB needs an account:
https://galgos.inf.puc-rio.br/cvrplib/en/check/single . The last line says PASS or FAIL.
"""
import csv
import os
import re
import sys
import urllib.request
from math import isqrt

HERE = os.path.dirname(os.path.abspath(__file__))
STORE = os.path.join(HERE, "downloads")
SITE = "https://galgos.inf.puc-rio.br/cvrplib/en/"
NUMBER = {"XTW-n701": 819, "XTW-n766": 823, "XTW-n979": 834}      # number of the instance on the site


def fetch(address):
    with urllib.request.urlopen(SITE + address, timeout=120) as answer:
        return answer.read()


def read_instance(path):
    """Header and sections of a .vrp file; node 1 is the depot."""
    head, sections, current = {}, {}, None
    with open(path, encoding="ascii") as handle:
        for line in handle:
            words = line.split()
            if not words or words == ["EOF"]:
                continue
            if words[0].endswith("_SECTION"):
                current = sections.setdefault(words[0], {})
            elif current is None:
                key, value = line.split(":", 1)
                head[key.strip()] = value.strip()
            else:
                current[int(words[0])] = [int(w) for w in words[1:]]
    if head["TYPE"] != "VRPTW" or head["EDGE_WEIGHT_TYPE"] != "EUC_2D":
        raise SystemExit("not an instance of the expected kind")
    size = int(head["DIMENSION"])
    parts = [sections[s] for s in ("NODE_COORD_SECTION", "DEMAND_SECTION", "SERVICE_TIME_SECTION", "TIME_WINDOW_SECTION")]
    if any(set(p) != set(range(1, size + 1)) for p in parts):
        raise SystemExit("a section of the instance is not complete")
    return size, int(head["CAPACITY"]), parts


def read_plan(path):
    routes, cost = [], None
    with open(path, encoding="ascii") as handle:
        for line in handle:
            if line.startswith("Route #"):
                routes.append([int(w) + 1 for w in line.split(":")[1].split()])    # customer k is node k + 1
            elif line.startswith("Cost"):
                cost = int(line.split()[1])
    return routes, cost


def check(path, plan):
    """Return routes, distance, the stated cost and every broken rule."""
    size, capacity, (place, demand, service, window) = read_instance(path)
    routes, stated = read_plan(plan)
    faults = []
    if sorted(c for r in routes for c in r) != list(range(2, size + 1)):
        faults.append("not every customer is visited exactly once")
        return len(routes), None, stated, faults

    def leg(a, b):
        square = (place[a][0] - place[b][0]) ** 2 + (place[a][1] - place[b][1]) ** 2
        return (isqrt(4 * square) + 1) // 2                                        # nearest whole number, exact

    total = 0
    for number, route in enumerate(routes, 1):
        load = sum(demand[c][0] for c in route)
        if not route or load > capacity:
            faults.append("route %d: load %d of %d" % (number, load, capacity))
        clock, here = window[1][0], 1
        for stop in route + [1]:
            distance = leg(here, stop)
            total += distance
            clock = max(clock + service[here][0] + distance, window[stop][0])
            if clock > window[stop][1]:
                faults.append("route %d: too late at node %d" % (number, stop))
            here = stop
    if total != stated:
        faults.append("the file states %s, the routes add up to %d" % (stated, total))
    return len(routes), total, stated, faults


def main():
    os.makedirs(STORE, exist_ok=True)
    with open(os.path.join(HERE, "values.csv"), encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle))
    good = better = 0
    for row in rows:
        name = row["instance"]
        path = os.path.join(STORE, name + ".vrp")
        if not os.path.exists(path):
            data = fetch("download/instance/%d" % NUMBER[name])
            with open(path, "wb") as out:
                out.write(data)
        routes, total, _, faults = check(path, os.path.join(HERE, name + ".sol"))
        fine = not faults and (routes, total) == (int(row["our_routes"]), int(row["our_distance"]))
        good += fine
        text = "%s  %d routes, distance %s  %s" % (name, routes, total, "ok" if fine else "FAILED " + "; ".join(faults[:3]))
        if "--table" in sys.argv[1:]:
            page = fetch("bounds/%d" % NUMBER[name]).decode("utf-8")
            listed = min((int(a), int(b.replace("{,}", ""))) for a, b in re.findall(r"\$(\d+) / ([\d{},]+)\$", page))
            better += (routes, total) < listed
            text += "  listed now %d / %d: %s" % (listed + ("better" if (routes, total) < listed else "NOT better",))
        print(text, flush=True)
    if "--table" in sys.argv[1:]:
        print("%d of %d better than the table read now" % (better, len(rows)))
    passed = good == len(rows)
    print("%s: %d of %d plans keep every rule and have the stated value" % ("PASS" if passed else "FAIL", good, len(rows)))
    return 0 if passed else 1


if __name__ == "__main__":
    sys.exit(main())
