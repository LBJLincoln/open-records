"""Second way to compute a lower bound from the prices. It shares no code with first_way.py.

This program reads the XML file of the instance, and takes the rules from it as well: the
start windows, the shortest and the longest shift and the shortest time on a task.
Its methods are other ones:
  - A shift is followed interval by interval. The state is the task and how long it has run.
  - The best number of workers in a cell is found by trying every number that can be best.
  - Rounding is done by counting upwards.
  - The most that an extra price can take away is found by trying every number of workers.
It uses whole numbers only. The proof is in proof.txt.
"""
import re
from datetime import datetime, timedelta
from xml.etree import ElementTree

FAR = 10 ** 30          # stands for "not possible"; Python numbers cannot run over


def minutes(clock):
    hour, minute = clock.strip().split(":")
    return int(hour) * 60 + int(minute)


class Instance:
    """The data and rules of one XML file, in intervals."""

    def __init__(self, box, number):
        pattern = r"(^|/)xml/%d_[0-9_]+\.ros$" % number
        names = [x for x in box.namelist() if re.search(pattern, x)]
        if len(names) != 1:
            raise ValueError("no single XML file for this instance")
        root = ElementTree.fromstring(box.read(names[0]))
        self.unit = int(root.findtext("IntervalLength"))
        day, last = root.findall("DayRanges/DayRange")
        self.begin = datetime.fromisoformat(day.findtext("Date") + "T" + day.findtext("StartTime"))
        end = datetime.fromisoformat(last.findtext("Date") + "T" + last.findtext("EndTime"))
        self.n = self.intervals((end - self.begin) // timedelta(minutes=1))
        tasks = [t.get("ID") for t in root.findall("Tasks/Task")]
        contracts = {c.get("ID"): c for c in root.findall("Contracts/Contract")}
        rules = contracts["All"]
        self.windows = [(minutes(r.findtext("Min")), minutes(r.findtext("Max")))
                        for r in rules.findall("ShiftStartTimes/Range")]
        self.shortest = self.intervals(int(rules.findtext("ShiftLengths/Min/Length")))
        self.longest = self.intervals(int(rules.findtext("ShiftLengths/Max/Length")))
        run = {r.findtext("Task"): self.intervals(int(r.findtext("Length")))
               for r in rules.findall("TaskLengths/Min")}
        self.run = [run[t] for t in tasks]
        self.workers, self.least = 0, 0
        for worker in root.findall("Employees/Employee"):
            own = [c.text for c in worker.findall("ContractID") if c.text != "All"]
            if len(own) != 1:
                raise ValueError("a worker without a single contract")
            low = int(contracts[own[0]].findtext("Workload/TimeUnits/Min/Count"))
            self.workers += 1
            while low > 0:                      # count the intervals that he needs at least
                low -= self.unit
                self.least += 1
        self.demand = [[0] * len(tasks) for _ in range(self.n)]
        seen = set()
        for cover in root.findall("CoverRequirements/Cov"):
            start, stop = (datetime.fromisoformat(cover.get(k)) for k in ("start", "end"))
            low, high = cover.find("Min"), cover.find("Max")
            kind = high.get("weight"), high.get("function")
            if low.text != high.text or kind != ("1", "quadratic"):
                raise ValueError("a demand of another kind")
            i = self.intervals((start - self.begin) // timedelta(minutes=1))
            a = tasks.index(cover.get("task"))
            if stop - start != timedelta(minutes=self.unit):
                raise ValueError("a demand of another length")
            if not 0 <= i < self.n or (i, a) in seen:
                raise ValueError("a demand at a strange place")
            seen.add((i, a))
            self.demand[i][a] = int(low.text)

    def intervals(self, length):
        if length % self.unit:
            raise ValueError("a time that is not a whole number of intervals")
        return length // self.unit

    def starts(self):
        """Every interval in which a shift may begin and still reach the shortest length."""
        found = []
        for i in range(self.n - self.shortest + 1):
            time = self.begin + timedelta(minutes=self.unit * i)
            clock = time.hour * 60 + time.minute
            if any(low <= clock <= high for low, high in self.windows):
                found.append(i)
        return found


def cheapest_shift(value, starts, shortest, longest, run):
    """Smallest sum of value[i][a] over one legal shift."""
    tasks, best = range(len(value[0])), FAR
    if min(run) < 2:
        raise ValueError("a shortest time on a task of less than two intervals")
    for s in starts:
        # state[a][r]: cheapest way to be on task a for r + 1 intervals now;
        # the last entry means "at least the shortest time", only then the task may end
        state = [[FAR] * run[a] for a in tasks]
        for i in range(s, min(s + longest, len(value))):
            may_end = [state[a][-1] for a in tasks]
            for a in tasks:
                old, price = state[a], value[i][a]
                change = 0 if i == s else min(may_end[:a] + may_end[a + 1:], default=FAR)
                new = [change] + old[:-2] + [min(old[-2], old[-1])]
                state[a] = [x + price for x in new]
            if i - s + 1 >= shortest:
                best = min(best, min(state[a][-1] for a in tasks))
    return best


def branches(node, limits, workers):
    """All price systems of a file with the numbers of workers that are possible there."""
    if "ask" in node:
        i, most = node["ask"]["interval"], node["ask"]["most"]
        yield from branches(node["yes"], limits + [(i, range(0, most + 1))], workers)
        yield from branches(node["no"], limits + [(i, range(most + 1, workers + 1))], workers)
    else:
        yield node, limits


def smallest_cost(number, scale, odd):
    """Count up over the odd or the even costs until cost * scale >= number."""
    cost = odd
    while cost * scale < number:
        cost += 2
    return cost


def bound(box, number, paper):
    """The lower bound that the prices prove. Unfair prices are refused."""
    file, scale = Instance(box, number), paper["D"]
    starts, demand = file.starts(), file.demand
    if scale < 1:
        raise ValueError("a strange scale")
    found = []
    for system, limits in branches(paper["tree"], [], file.workers):
        m, g, pays = system["m"], system["g"], system["pay"]
        if g < 0 or len(pays) != len(limits) or [len(r) for r in m] != [len(r) for r in demand]:
            raise ValueError("prices of another form")
        value = [[price - g for price in row] for row in m]
        taken = 0
        for pay, (i, possible) in zip(pays, limits):
            value[i] = [x + pay for x in value[i]]
            taken += max(pay * there for there in possible)
        if cheapest_shift(value, starts, file.shortest, file.longest, file.run) < 0:
            raise ValueError("the prices are not fair")
        base = 0
        for row, line in zip(m, demand):
            for price, d in zip(row, line):
                # above y = price / scale, y spare workers are not better than none
                possible = range(max(0, price // scale) + 2)
                base += min(scale * y * y - price * (d + y) for y in possible)
        spare = file.least - sum(map(sum, demand))
        for more in (0, 1):
            value = base + g * (file.least + more) - taken
            found.append(smallest_cost(value, scale, (spare + more) % 2))
    return min(found)
