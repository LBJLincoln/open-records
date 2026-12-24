"""Work out the 64 lower bounds in values.csv again from the prices in prices/.

    python3 check.py            fetch the instances from the benchmark site and compute every bound twice
    python3 check.py 16 57      only the named instances
    python3 check.py --table    also read the site's table now and compare

Python 3.8 or newer is enough, nothing is installed, nothing is sent, no solver is called, and only whole numbers
are used. first_way.py reads the text files of the instances, second_way.py the XML files with other methods; a
bound counts only if both give it. proof.txt explains why the bounds hold. The last line says PASS or FAIL.
"""
import csv
import hashlib
import json
import os
import re
import sys
import urllib.request
import zipfile

import first_way
import second_way

HERE = os.path.dirname(os.path.abspath(__file__))
STORE = os.path.join(HERE, "downloads")
SITE = "https://www.schedulingbenchmarks.org/matsp/"
SEEN = "202ddbc48da844a404298f24edecc00f717c21e334e1dfe510e9b20d081cd556"      # instances1_225.zip, 22 December 2026


def fetch(address):
    with urllib.request.urlopen(SITE + address, timeout=300) as answer:
        return answer.read()


def refuse(text):
    raise ValueError("a price file holds %s, which is not a whole number" % text)


def read_prices(instance):
    with open(os.path.join(HERE, "prices", "%03d.json" % instance), encoding="ascii") as handle:
        prices = json.load(handle, parse_float=refuse, parse_constant=refuse)
    if prices["instance"] != instance:
        raise ValueError("the price file belongs to instance %s" % prices["instance"])
    return prices


def main():
    path = os.path.join(STORE, "instances1_225.zip")
    if not os.path.exists(path):
        os.makedirs(STORE, exist_ok=True)
        data = fetch("data/instances1_225.zip")
        with open(path, "wb") as out:
            out.write(data)
    with open(path, "rb") as handle:
        if hashlib.sha256(handle.read()).hexdigest() != SEEN:
            print("note: the instance file on the site has changed since 22 December 2026")
    only = {int(w) for w in sys.argv[1:] if w.isdigit()}
    with open(os.path.join(HERE, "values.csv"), encoding="utf-8", newline="") as handle:
        rows = [r for r in csv.DictReader(handle) if not only or int(r["instance"]) in only]
    table = {}
    if "--table" in sys.argv[1:]:
        for row in re.findall(r"(?s)<tr>(.*?)</tr>", fetch("").decode("utf-8")):
            cells = [re.sub(r"<[^>]*>", "", c).strip() for c in re.findall(r"(?s)<td[^>]*>(.*?)</td>", row)]
            if len(cells) == 8 and cells[0].isdigit():
                table[int(cells[0])] = (int(cells[4]), int(cells[6]))
    good = better = 0
    with zipfile.ZipFile(path) as box:
        for row in rows:
            instance, bound, cost = int(row["instance"]), int(row["our_lower_bound"]), int(row["listed_cost"])
            try:
                prices = read_prices(instance)
                one, two = first_way.bound(box, instance, prices), second_way.bound(box, instance, prices)
            except (ValueError, KeyError, IndexError, TypeError, OSError) as problem:
                print("instance %3d  FAILED: %s" % (instance, problem), flush=True)
                continue
            fine = one == two == bound <= cost
            good += fine
            text = "instance %3d  first way %5d  second way %5d  listed cost %5d  %s" % (instance, one, two, cost, "ok" if fine else "FAILED")
            if table:
                better += bound > table[instance][0]
                text += "  listed now: bound %d, cost %d" % table[instance]
            print(text, flush=True)
    if table:
        print("%d of %d higher than the bound listed now" % (better, len(rows)))
    passed = good == len(rows) > 0
    print("%s: %d of %d lower bounds confirmed by both programs" % ("PASS" if passed else "FAIL", good, len(rows)))
    return 0 if passed else 1


if __name__ == "__main__":
    sys.exit(main())
