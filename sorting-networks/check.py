"""Check the sorting network in Sort_50_375_20.txt completely.

    python3 check.py              does it sort every input? (a few seconds)
    python3 check.py --control    also leave out each comparator in turn: every one of these must fail
    python3 check.py --table      also read the keeper's list now and compare

Python 3.8 or newer is enough, nothing is installed, nothing is sent. By the 0-1 principle a network sorts every
input if it sorts every pattern of zeros and ones. There are 2^50 of them, but only few different patterns are left
after the first layers. The program keeps the complete set of patterns that can still occur. Groups of wires that no
comparator has joined yet are independent of each other, so their patterns are only multiplied when a comparator joins
two groups. The last line says PASS or FAIL.
"""
import json
import os
import re
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
LIST = "https://bertdobbelaere.github.io/sorting_networks_extended.html"
SIZE, DEPTH, WIRES = 375, 20, 50


def leaves(wires, network):
    """The complete set of 0-1 patterns that can leave the network (bit w = value on wire w), and the largest set on the way."""
    group = {w: w for w in range(wires)}
    patterns = {w: {0, 1 << w} for w in range(wires)}
    line = {w: [k for k, pair in enumerate(network) if w in pair] for w in range(wires)}
    open_, peak = set(range(len(network))), 2
    while open_:
        ready = [k for k in open_ if line[network[k][0]][0] == k == line[network[k][1]][0]]
        inside = [k for k in ready if group[network[k][0]] == group[network[k][1]]]
        if not inside:                                      # join the two groups that make the smallest new set
            k = min(ready, key=lambda j: len(patterns[group[network[j][0]]]) * len(patterns[group[network[j][1]]]))
            a, b = group[network[k][0]], group[network[k][1]]
            other = patterns.pop(b)
            patterns[a] = {x | y for x in patterns[a] for y in other}
            group = {w: a if g == b else g for w, g in group.items()}
            peak = max(peak, len(patterns[a]))
            inside = [k]
        for k in inside:
            a, b = network[k]                               # the smaller value goes to wire a, the larger one to wire b
            high, both = 1 << a, (1 << a) | (1 << b)
            g = group[a]
            patterns[g] = {p ^ both if p & both == high else p for p in patterns[g]}
            line[a].pop(0)
            line[b].pop(0)
            open_.remove(k)
    out = {0}
    for g in patterns.values():
        out = {x | y for x in out for y in g}
    return out, peak


def sorts(wires, network):
    out, peak = leaves(wires, network)
    wanted = {((1 << k) - 1) << (wires - k) for k in range(wires + 1)}      # k ones on the last k wires
    return out == wanted, peak


def main():
    with open(os.path.join(HERE, "Sort_50_375_20.txt"), encoding="ascii") as handle:
        layers = [[tuple(map(int, p)) for p in re.findall(r"\((\d+),(\d+)\)", text)] for text in handle if text.strip()]
    network = [pair for layer in layers for pair in layer]
    faults = []
    if any(len({w for pair in layer for w in pair}) != 2 * len(layer) for layer in layers):
        faults.append("a wire is used twice in one layer")
    if not all(0 <= a < b < WIRES for a, b in network):
        faults.append("a comparator is not of the form (a,b) with a < b")
    if (len(network), len(layers)) != (SIZE, DEPTH):
        faults.append("size %d and depth %d instead of %d and %d" % (len(network), len(layers), SIZE, DEPTH))
    with open(os.path.join(HERE, "Sort_50_375_20.json"), encoding="ascii") as handle:
        if sorted(map(tuple, json.load(handle)["nw"])) != sorted(network):
            faults.append("the two files hold different networks")
    if not faults:
        fine, peak = sorts(WIRES, network)
        print("%d inputs, %d comparators, %d layers; at most %d patterns at a time" % (WIRES, len(network), len(layers), peak))
        if not fine:
            faults.append("some input comes out unsorted")
    if "--control" in sys.argv[1:] and not faults:
        still = [k for k in range(len(network)) if sorts(WIRES, network[:k] + network[k + 1:])[0]]
        print("left out one by one: %d of %d shortened networks fail, as they should" % (len(network) - len(still), len(network)))
        if still:
            faults.append("comparator %s is not needed" % (network[still[0]],))
    if "--table" in sys.argv[1:]:
        with urllib.request.urlopen(LIST, timeout=120) as answer:
            page = answer.read().decode("utf-8", "replace")
        listed = sorted({(int(a), int(b)) for a, b in re.findall(r"Sorting network for 50 inputs, (\d+) CEs, (\d+) layers", page)})
        beaten = [v for v in listed if v[0] >= SIZE and v[1] >= DEPTH and v != (SIZE, DEPTH)]
        print("listed now for 50 inputs (size, depth): %s; at least as large and as deep as ours: %s" % (listed, beaten or "none"))
    print("PASS: the network sorts every input" if not faults else "FAIL: " + "; ".join(faults))
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main())
