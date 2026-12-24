# Rush-hour delivery routes: MAMUT-routing, Lera2026 (r1)

951 solutions with a shorter `Duration` than the best known ones in [ANR-MAMUT/MAMUT-routing-Lera2026](https://github.com/ANR-MAMUT/MAMUT-routing-Lera2026), commit `9a212cd`, read on 23 December 2026, 23:22 UTC. The family has 960 instances with 200 to 1,000 customers and travel times that depend on the hour.

| Problem | Scenario | Improved | Smallest gain | Median | Largest | Routes, listed -> ours |
|---|---|---:|---:|---:|---:|---:|
| TDVRP | S1 | 90 of 90 | 0.16 % | 2.55 % | 6.03 % | 3,104 -> 3,089 |
| TDVRP | S2 | 300 of 300 | 0.23 % | 3.72 % | 8.81 % | 10,409 -> 10,322 |
| TDVRP | S3 | 90 of 90 | 0.20 % | 3.44 % | 7.40 % | 3,141 -> 3,099 |
| TDVRPTW | S1 | 88 of 90 | 0.005 % | 1.02 % | 10.50 % | 3,427 -> 3,571 |
| TDVRPTW | S2 | 297 of 300 | 0.06 % | 2.23 % | 20.68 % | 11,496 -> 11,906 |
| TDVRPTW | S3 | 86 of 90 | 0.31 % | 4.16 % | 21.14 % | 3,687 -> 3,972 |

- `Lera2026-r1-951-solutions.zip`: one `<problem>/<scenario>/n=<size>/<instance>.solution.json` per instance (`instance_name`, `routes`, `cost` null, `metadata`). `values.csv`: both values, routes, shared legs and checksums per instance.
- `python3 check.py` checks all of them with the keepers' own library, mamut-routing-lib 0.13.0. `--sample 60` takes 60 at random. A second program of ours, written from the keepers' README with exact travel times, gives the same values.
- **Whose work this builds on.** Every solution was developed from the listed one, all by Florian Rascoussier (0nyr). 42 % of the directed legs are in the listed solution of the same instance (30 % in TDVRP, 53 % in TDVRPTW), and 2,824 of 35,959 routes are unchanged. For TDVRP some runs started from our own solution of the TDVRPTW twin, which was developed from his.
- With time windows our plans use 4 % more routes than the listed ones; the objective counts time only.
- **Late returns.** In TDVRP 1,329 of our 16,510 routes cannot be back at the depot before the end of the horizon; in the listed solutions these are 1,201 of 16,654. Every departure is inside the horizon, and the library accepts it.
- We do not claim that a value is the best possible. Instances and listed solutions: MIT licence, (c) 2026 ANR-MAMUT; they are fetched, not copied.
