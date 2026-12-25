# Shift scheduling: lower bounds for 64 multi-activity instances

[schedulingbenchmarks.org/matsp](https://www.schedulingbenchmarks.org/matsp/) lists 225 instances with a best known cost and a best known lower bound. On 23 December 2026, 23:27 UTC, the bound was below the cost for 64 of them. For each of these 64 this folder has a lower bound that equals the listed cost. The steps are 2 to 34 cost units, 428 in all.

- These are bounds, not rosters. The best known rosters are by Jun-ichi Kushida (KUS26 on the site); we have not seen them. If the listed costs are right, these rosters are optimal.
- `values.csv`: our bound, the listed bound and the listed cost. `prices/`: one file of whole numbers per instance, which proves the bound. `proof.txt`: why the bounds hold, step by step.
- `matsp-bounds.zip`: everything in this folder as one download.
- `python3 check.py` works out every bound again with two programs that share no code (`first_way.py` reads the text files, `second_way.py` the XML files), with whole numbers only and without a solver. About five minutes on one core.
- **What this builds on.** The earlier bounds are by Zeel Patel (PAT26). The instances and rules are by Yi Qu and Tim Curtois. The prices were found with the solver HiGHS; the check does not need it.
- The site has listed our 64 bounds since 24 December 2026 (as MOR26). It says that it does not verify lower bounds. The proof is computer-assisted, and nobody outside has reviewed it yet.
- The bounds hold for rosters that keep every rule. The rules were taken in the words of the problem definition; `proof.txt`, section 9, names three places where its formulas say less.
