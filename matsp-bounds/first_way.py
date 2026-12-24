"""First way to compute a lower bound from the prices. The proof is in proof.txt.

This program reads the text file of the instance. The rules are typed in from the format
page of the site. It uses whole numbers only.
"""
import re

SCALE = 10 ** 8                 # all prices are multiples of 1 / SCALE
SHORTEST, LONGEST, RUN = 24, 40, 4      # intervals: 6 hours, 10 hours, 1 hour on a task


def need(condition, text):
    if not condition:
        raise ValueError(text)


def read_instance(box, instance):
    """Demand per interval and task, and the least number of intervals of all workers."""
    names = [x for x in box.namelist() if re.search(r"(^|/)txt/%d_[0-9_]+\.txt$" % instance, x)]
    need(len(names) == 1, "no single text file for this instance")
    part, days, tasks, least, cover = "", 0, 0, 0, {}
    for line in box.read(names[0]).decode("ascii").splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        if line.startswith("SECTION"):
            part = line
        elif part == "SECTION_HORIZON":
            days = int(line)
        elif part == "SECTION_TASKS":
            tasks = int(line)
        elif part == "SECTION_STAFF":
            _, low, high = map(int, line.split(","))
            need(0 <= low <= high, "strange working time")
            least += -(-low // 15)
        elif part == "SECTION_COVER":
            day, clock, task, low, high = line.split(",")
            hour, minute = map(int, clock.split("-")[0].split(":"))
            passed = (int(day) - 1) * 1440 + hour * 60 + minute - 360
            need(passed % 15 == 0 and low == high, "minimum and maximum cover differ")
            key = (passed // 15, int(task) - 1)
            need(key not in cover, "a demand is given twice")
            cover[key] = int(low)
        else:
            raise ValueError("unknown line in the text file: " + line)
    n = days * 96
    need(all(0 <= i < n and 0 <= a < tasks for i, a in cover), "a demand lies outside")
    return [[cover.get((i, a), 0) for a in range(tasks)] for i in range(n)], least


def may_start(i):
    """06:00-10:00, 14:00-18:00, 20:00-00:00, the last time of each window included."""
    clock = (360 + 15 * i) % 1440
    return 360 <= clock <= 600 or 840 <= clock <= 1080 or clock >= 1200 or clock == 0


def cheapest_shift(value):
    """Smallest sum of value[i][a] over one legal shift, over all starts, lengths and splits."""
    n, tasks, best = len(value), len(value[0]), None
    for s in range(n):
        if not may_start(s):
            continue
        done = [0]                  # done[l]: cheapest legal split of the first l intervals
        run = [None] * tasks        # the same with the last run on task a
        for l in range(1, min(LONGEST, n - s) + 1):
            row = value[s + l - 1]
            for a in range(tasks):
                longer = None if run[a] is None else run[a] + row[a]
                if l >= RUN and done[l - RUN] is not None:
                    fresh = done[l - RUN] + sum(value[s + j][a] for j in range(l - RUN, l))
                    if longer is None or fresh < longer:
                        longer = fresh
                run[a] = longer
            ends = [x for x in run if x is not None]
            done.append(min(ends) if ends else None)
            if l >= SHORTEST and (best is None or done[l] < best):
                best = done[l]
    return best


def cell_minimum(price, demand):
    """Smallest SCALE * y^2 - price * (demand + y) over all whole numbers y >= 0."""
    y = 0
    while SCALE * (2 * y + 1) < price:
        y += 1
    return SCALE * y * y - price * (demand + y)


def round_up(number, parity):
    """Smallest whole number >= number / SCALE that is odd or even as asked, never below 0."""
    whole = max(0, -(-number // SCALE))
    return whole + (whole - parity) % 2


def leaves(node, limits):
    """All price systems of a file, each with the limits that hold in its branch."""
    if "ask" not in node:
        yield node, limits
        return
    where, most = node["ask"]["interval"], node["ask"]["most"]
    yield from leaves(node["yes"], limits + [(where, 0, most)])
    yield from leaves(node["no"], limits + [(where, most + 1, None)])


def bound(box, instance, paper):
    """The lower bound that the prices prove. Unfair prices are refused."""
    demand, least = read_instance(box, instance)
    need(paper["D"] == SCALE, "another scale")
    work = sum(map(sum, demand))
    result = []
    for leaf, limits in leaves(paper["tree"], []):
        m, g, pay = leaf["m"], leaf["g"], leaf["pay"]
        need(g >= 0, "the price of work is negative")
        need(len(m) == len(demand) and all(len(r) == len(demand[0]) for r in m), "wrong size")
        need(len(pay) == len(limits), "a branch without its price")
        extra, most_paid = [0] * len(demand), 0
        for price, (where, low, high) in zip(pay, limits):
            extra[where] += price
            if high is None:
                need(price <= 0, "a positive price where the number of workers has no upper limit")
                most_paid += price * low
            else:
                most_paid += max(price * low, price * high)
        value = [[x + extra[i] - g for x in m[i]] for i in range(len(m))]
        need(cheapest_shift(value) >= 0, "the prices are not fair")
        base = 0
        for row, line in zip(m, demand):
            base += sum(cell_minimum(price, d) for price, d in zip(row, line))
        for total in (least, least + 1):
            result.append(round_up(base + g * total - most_paid, (total - work) % 2))
    return min(result)
