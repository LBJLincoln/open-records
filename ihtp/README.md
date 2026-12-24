# Hospital plans: Integrated Healthcare Timetabling Problem (IHTP)

55 plans that cost less than the [upper bounds listed by the keepers of the IHTC 2024](https://ihtc2024.github.io/ihtp/index.html), read on 23 December 2026, 23:21 UTC. The table has 60 instances. The gains are 1 to 594 cost units (median 52); the largest are m28 (41,239 against 41,833), m26 and m29. In half of the cases the gain is below 0.25 %.

- `plans/sol_*.json`: the plans in the format of the competition. `values.csv`: our cost, the listed cost, its holder and date.
- `ihtp-55-plans.zip`: the same plans and `values.csv` as one download.
- `python3 check.py` fetches the instances and the keepers' own validator, compiles it (g++) and runs it on every plan. `--table` also reads the table as it stands now.
- Checked with the official validator and with a second program written from the problem description: no violation, same costs.
- **Whose work this builds on.** Every plan was developed from a published plan. When our search began, on 22 December, the plans on the page were by Adam Faust, MOBLUEHQ, Inc. (most of them), Uran Lajçi and Kadri Sylejmani (University of Prishtina), Sangyeon Wang and Alfonso Gippini Requeijo; `values.csv` says which one for each instance. Compared with the plans that were on the page on 23 December at 09:41 UTC, 90 % of the patients we admit keep their day and 15 % keep day, room and theatre.
- We found nothing better for i01, i02, i03, m01 and m03, and we do not claim that any value is the best possible.
- Instances and published plans: IHTC 2024, CC BY 4.0. Paper: Ceschia, Rosati, Schaerf, Smet, Vanden Berghe, Zanazzo, *The Integrated Healthcare Timetabling Competition 2024*, [doi 10.1016/j.ordal.2025.200481](https://doi.org/10.1016/j.ordal.2025.200481).
