"""Check the points in points/ against the library's own OSiL files.

    python3 check.py                 all points; one model at a time is fetched, read and deleted again
    python3 check.py waternd_modena  only the named problems
    python3 check.py --keep          keep the fetched models in downloads/
    python3 check.py --table         also read the library's table now and compare every point with it
    python3 check.py --scip          let SCIP check the points too (needs: pip install pyscipopt)

Python 3.8 or newer is enough, nothing is installed, nothing is sent. For every point the program works out
the objective and the largest violation of a row, a bound and a whole number from the model file. A point
passes if all three are at most 1e-8 (the library's own limit) and the objective is the one in values.csv
or first-points.csv. The last line says PASS or FAIL.
"""
import csv
import io
import math
import os
import sys
import urllib.request
import xml.etree.ElementTree as ET

HERE = os.path.dirname(os.path.abspath(__file__))
STORE = os.path.join(HERE, "downloads")
SITE = "https://www.minlplib.org/"
LIMIT = 1e-8


def fetch(name):
    with urllib.request.urlopen(SITE + name, timeout=300) as answer:
        return answer.read()


def number(text):
    text = text.strip()
    if text.lstrip("+-").lower() in ("inf", "infinity"):
        return -math.inf if text.startswith("-") else math.inf
    return float(text)


def tag(node):
    return node.tag.rsplit("}", 1)[-1]


def expanded(node):
    """The values of an OSiL list; the attributes mult and incr shorten runs."""
    out = []
    for e in node:
        first, count, step = number(e.text), int(e.get("mult", "1")), float(e.get("incr", "0"))
        out.extend(first + k * step for k in range(count))
    return out


UNARY = {
    "negate": lambda a: -a, "square": lambda a: a * a, "sqrt": math.sqrt, "abs": abs,
    "ln": math.log, "exp": math.exp, "sin": math.sin, "cos": math.cos,
}
BINARY = {
    "minus": lambda a, b: a - b, "divide": lambda a, b: a / b, "power": lambda a, b: a ** b,
    "signpower": lambda a, b: math.copysign(abs(a) ** b, a),
}


def expression(top, x):
    """Value of a nonlinear expression. It stops at every kind of node that it does not know."""
    todo, values = [(top, False)], []
    while todo:
        node, ready = todo.pop()
        kind = tag(node)
        if kind == "variable":
            values.append(float(node.get("coef", "1")) * x[int(node.get("idx"))])
        elif kind == "number":
            values.append(number(node.get("value")))
        elif not ready:
            todo.append((node, True))
            todo.extend((child, False) for child in reversed(list(node)))
        else:
            args = values[len(values) - len(node):]
            del values[len(values) - len(node):]
            if kind in ("sum", "plus"):
                values.append(math.fsum(args))
            elif kind in ("product", "times"):
                values.append(math.prod(args))
            elif kind in UNARY:
                values.append(UNARY[kind](*args))
            elif kind in BINARY:
                values.append(BINARY[kind](*args))
            else:
                raise SystemExit("unknown kind of node: " + kind)
    return values[0]


def evaluate(model, point):
    """Return objective, sense and the largest violation of a row, a bound and a whole number."""
    root = ET.fromstring(model)
    data = {tag(part): part for block in root if tag(block) == "instanceData" for part in block}
    known = {"variables", "objectives", "constraints", "linearConstraintCoefficients", "quadraticCoefficients", "nonlinearExpressions"}
    if set(data) - known:
        raise SystemExit("unknown parts of the model: %s" % sorted(set(data) - known))
    given = {}
    for line in point.splitlines():
        words = line.split()
        if len(words) == 2:
            given[words[0]] = float(words[1])
    variables = list(data["variables"])
    names = [v.get("name") for v in variables]
    strange = sorted(set(given) - set(names) - {"objvar"})
    if strange:
        raise SystemExit("names that the model does not know: %s" % strange[:5])
    x = [given.get(n, 0.0) for n in names]                  # the library counts missing variables as 0
    bound = whole = 0.0
    for v, value in zip(variables, x):
        kind = v.get("type", "C")
        if kind not in "CBI":
            raise SystemExit("unknown type of variable: " + kind)
        bound = max(bound, number(v.get("lb", "0")) - value, value - number(v.get("ub", "1" if kind == "B" else "INF")))
        if kind != "C":
            whole = max(whole, abs(value - round(value)))
    goal = data["objectives"][0]
    terms = {-1: [number(goal.get("constant", "0"))] + [number(c.text) * x[int(c.get("idx"))] for c in goal]}
    rows = list(data["constraints"]) if "constraints" in data else []
    for k, row in enumerate(rows):
        terms[k] = [number(row.get("constant", "0"))]
    if "linearConstraintCoefficients" in data:
        part = {tag(p): p for p in data["linearConstraintCoefficients"]}
        start, value = [int(v) for v in expanded(part["start"])], expanded(part["value"])
        by_row = "colIdx" in part
        index = [int(v) for v in expanded(part["colIdx" if by_row else "rowIdx"])]
        for k in range(len(start) - 1):
            for p in range(start[k], start[k + 1]):
                r, c = (k, index[p]) if by_row else (index[p], k)
                terms[r].append(value[p] * x[c])
    for q in data.get("quadraticCoefficients", ()):
        terms[int(q.get("idx"))].append(float(q.get("coef", "1")) * x[int(q.get("idxOne"))] * x[int(q.get("idxTwo"))])
    for n in data.get("nonlinearExpressions", ()):
        terms[int(n.get("idx"))].append(expression(n[0], x))
    broken = 0.0
    for k, row in enumerate(rows):
        activity = math.fsum(terms[k])
        broken = max(broken, number(row.get("lb", "-INF")) - activity, activity - number(row.get("ub", "INF")))
    return math.fsum(terms[-1]), goal.get("maxOrMin"), broken, bound, whole


def scip_says(path, solution):
    """SCIP reads the same model file and checks the same point with tolerance 1e-9."""
    from pyscipopt import Model
    given = {w[0]: float(w[1]) for w in (line.split() for line in solution.splitlines()) if len(w) == 2}
    m = Model()
    m.hideOutput()
    m.setParam("numerics/feastol", 1e-9)
    m.readProblem(path)
    s, own = m.createSol(), []
    for v in m.getVars():
        if v.name in given:
            m.setSolVal(s, v, given[v.name])
        elif v.name.endswith("objvar") or v.name == "objconstvar":
            own.append(v)                                    # helper variables of SCIP's reader
    for v in sorted(own, key=lambda v: v.name != "objconstvar"):
        fixed = v.getLbOriginal() == v.getUbOriginal()
        m.setSolVal(s, v, v.getLbOriginal() if fixed else given["objvar"] - m.getSolObjVal(s, original=True))
    return m.checkSol(s, printreason=False, completely=True, original=True)


def main():
    words = sys.argv[1:]
    only = {w for w in words if not w.startswith("--")}
    rows = []
    for name in ("values.csv", "first-points.csv"):
        with open(os.path.join(HERE, name), encoding="utf-8", newline="") as handle:
            rows += list(csv.DictReader(handle))
    rows = [r for r in rows if not only or r["instance"] in only]
    table = None
    if "--table" in words:
        table = {r["name"]: r for r in csv.DictReader(io.StringIO(fetch("instancedata.csv").decode("utf-8")), delimiter=";")}
    os.makedirs(STORE, exist_ok=True)
    good = better = first = 0
    for row in rows:
        name, ours = row["instance"], float(row["our_value"])
        path = os.path.join(STORE, name + ".osil")
        if not os.path.exists(path):
            data = fetch("osil/%s.osil" % name)
            with open(path, "wb") as out:
                out.write(data)
        with open(path, "rb") as handle:
            model = handle.read()
        with open(os.path.join(HERE, "points", name + ".sol"), encoding="ascii") as handle:
            solution = handle.read()
        value, sense, broken, bound, whole = evaluate(model, solution)
        fine = max(broken, bound, whole) <= LIMIT and abs(value - ours) <= 1e-9 * max(1.0, abs(ours)) and sense == row["sense"]
        text = "%-28s %s %.12g  row %.1e  bound %.1e  whole number %.1e" % (name, sense, value, broken, bound, whole)
        if "--scip" in words:
            agreed = scip_says(path, solution)
            fine = fine and agreed
            text += "  SCIP " + ("accepts" if agreed else "REFUSES")
        good += fine
        text += "  ok" if fine else "  FAILED"
        if table:
            listed = table[name]["primalbound"]
            if not listed:
                first += 1
                text += "  no listed value"
            else:
                ahead = (float(listed) - ours) * (1 if sense == "min" else -1) > 1e-6 * abs(float(listed))
                better += ahead
                text += "  listed now %s: %s" % (listed, "better" if ahead else "NOT better")
        print(text, flush=True)
        if "--keep" not in words:
            os.remove(path)
    if table:
        print("%d better than the table read now, %d without a listed value" % (better, first))
    passed = good == len(rows) > 0
    print("%s: %d of %d points keep every rule of the model and have the stated value" % ("PASS" if passed else "FAIL", good, len(rows)))
    return 0 if passed else 1


if __name__ == "__main__":
    sys.exit(main())
