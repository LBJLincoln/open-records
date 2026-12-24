"""Check the plans in plans/ with the official validator of the IHTC 2024.

    python3 check.py            fetch the instances and the validator, compile it, run it on every plan
    python3 check.py --table    also read the public table now and compare every plan with it

Needs Python 3.8 or newer, g++ and an internet connection. Nothing is installed, nothing is sent.
What is fetched stays in downloads/. The last line says PASS or FAIL.
"""
import csv
import hashlib
import io
import os
import re
import subprocess
import sys
import urllib.request
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
STORE = os.path.join(HERE, "downloads")
SITE = "https://ihtc2024.github.io/"
VALIDATOR_SEEN = "0b56fa75ea7de1d4a7e3dbd2d5b88e7ac779d69e4287e1247305d873a06a8afa"  # source on the site, 23 December 2026
FILES = {
    "IHTP_Validator.cc": SITE + "assets/files/IHTP_Validator.cc",
    "json.hpp": "https://raw.githubusercontent.com/nlohmann/json/v3.11.3/single_include/nlohmann/json.hpp",
    "public.zip": SITE + "assets/files/ihtc2024_competition_instances.zip",
    "hidden.zip": SITE + "assets/files/ihtc2024_final_instances.zip",
}


def fetch(url):
    with urllib.request.urlopen(url, timeout=120) as answer:
        return answer.read()


def prepare():
    """Fetch what is missing and compile the validator; return the path of the program."""
    os.makedirs(os.path.join(STORE, "instances"), exist_ok=True)
    for name, url in FILES.items():
        path = os.path.join(STORE, name)
        if not os.path.exists(path):
            print("fetching", url, flush=True)
            data = fetch(url)
            with open(path, "wb") as out:
                out.write(data)
    for name in ("public.zip", "hidden.zip"):
        with zipfile.ZipFile(os.path.join(STORE, name)) as box:
            for member in box.namelist():
                base = os.path.basename(member)
                if re.fullmatch(r"[im]\d\d\.json", base):
                    with open(os.path.join(STORE, "instances", base), "wb") as out:
                        out.write(box.read(member))
    source = os.path.join(STORE, "IHTP_Validator.cc")
    with open(source, "rb") as handle:
        if hashlib.sha256(handle.read()).hexdigest() != VALIDATOR_SEEN:
            print("note: the validator on the site has changed since 23 December 2026")
    program = os.path.join(STORE, "IHTP_Validator")
    if not os.path.exists(program):
        subprocess.run(["g++", "-O2", "-I", STORE, "-o", program, source], check=True)
    return program


def read_table():
    """Cost per instance in the public table as it stands now."""
    page = fetch(SITE + "ihtp/index.html").decode("utf-8")
    table = {}
    for row in re.findall(r"(?s)<tr>(.*?)</tr>", page):
        cells = [re.sub(r"<[^>]*>", "", c).strip() for c in re.findall(r"(?s)<td[^>]*>(.*?)</td>", row)]
        if len(cells) == 5 and re.fullmatch(r"[im]\d\d", cells[0]):
            table[cells[0]] = (int(cells[1]), cells[3], cells[4])
    if len(table) != 60:
        raise SystemExit("the table has another form than expected: %d rows" % len(table))
    return table


def main():
    program = prepare()
    table = read_table() if "--table" in sys.argv[1:] else None
    with open(os.path.join(HERE, "values.csv"), encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(io.StringIO(handle.read())))
    good = better = 0
    for row in rows:
        case, cost = row["instance"], int(row["our_cost"])
        run = subprocess.run([program, os.path.join(STORE, "instances", case + ".json"), os.path.join(HERE, "plans", "sol_%s.json" % case)],
                             capture_output=True, text=True, check=False)
        broken = re.search(r"Total violations = (\d+)", run.stdout)
        found = re.search(r"Total cost = (\d+)", run.stdout)
        fine = run.returncode == 0 and broken and found and int(broken.group(1)) == 0 and int(found.group(1)) == cost
        good += bool(fine)
        text = "%s  violations %s  cost %s  %s" % (case, broken.group(1) if broken else "?", found.group(1) if found else "?", "ok" if fine else "FAILED")
        if table:
            better += cost < table[case][0]
            text += "  listed now %d (%s, %s) %s" % (table[case] + ("cheaper" if cost < table[case][0] else "NOT cheaper",))
        print(text, flush=True)
    if table:
        print("%d of %d cheaper than the table read now" % (better, len(rows)))
    passed = good == len(rows) == len([f for f in os.listdir(os.path.join(HERE, "plans")) if f.endswith(".json")])
    print("%s: %d of %d plans accepted by the official validator with the stated cost" % ("PASS" if passed else "FAIL", good, len(rows)))
    return 0 if passed else 1


if __name__ == "__main__":
    sys.exit(main())
