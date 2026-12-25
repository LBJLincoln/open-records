# Hospital plans, second round

11 plans that cost less than the [upper bounds listed by the keepers of the IHTC 2024](https://ihtc2024.github.io/ihtp/index.html), read on 2026-12-25, 20:22 UTC. The first round is in [ihtp](../ihtp); 42 of its 55 entries had been improved by then.

| Instance | Ours | Listed | Difference |
|---|---:|---:|---:|
| [i08](plans/sol_i08.json) | 5,972 | 5,985 | -13 |
| [i17](plans/sol_i17.json) | 39,355 | 39,365 | -10 |
| [i21](plans/sol_i21.json) | 23,327 | 23,342 | -15 |
| [i22](plans/sol_i22.json) | 44,615 | 44,758 | -143 |
| [i26](plans/sol_i26.json) | 60,685 | 60,863 | -178 |
| [i28](plans/sol_i28.json) | 74,662 | 74,698 | -36 |
| [i30](plans/sol_i30.json) | 36,164 | 36,198 | -34 |
| [m15](plans/sol_m15.json) | 27,704 | 27,807 | -103 |
| [m19](plans/sol_m19.json) | 21,407 | 21,510 | -103 |
| [m21](plans/sol_m21.json) | 24,218 | 24,339 | -121 |
| [m28](plans/sol_m28.json) | 40,927 | 41,203 | -276 |

- Every plan was developed from the listed plan by Adam Faust, MOBLUEHQ, Inc.: 74 to 97 % of the patients keep the day of admission given there, 7 to 38 % keep day, room and theatre.
- `ihtp-2-plans.zip`: the eleven plan files as one download.
- A simulated annealing program found them: one thread and at most nine minutes for each run, one slow cooling over the whole time, some million moves per second. An AI agent wrote the program; none took part in the search itself.
- `python3 check.py` fetches the instances and the keepers' own validator, compiles it (g++) and runs it on every plan. `--table` also reads the table as it stands now.
- We do not claim that a value is the best possible. This table changes almost every day.
