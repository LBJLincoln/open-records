# Sorting network for 50 inputs: 375 comparators in 20 layers

[Bert Dobbelaere's list of sorting networks](https://bertdobbelaere.github.io/sorting_networks_extended.html), read on 23 December 2026, 23:21 UTC, has three networks for 50 inputs: 375 comparators in 21 layers, 376 in 20 and 378 in 19. Ours has 375 in 20 and could stand in place of the first two. The smallest size (375) and the smallest depth (19) on the list stay as they are.

- `Sort_50_375_20.txt`: one line per layer, in the format of the list. `Sort_50_375_20.json`: the same network in the format of the SorterHunter repository.
- `python3 check.py` follows the complete set of zero-one patterns through the network. `--control` also leaves out each comparator in turn; each time some input must come out unsorted. `--table` reads the list as it stands now.
- Checked completely, not by samples: with two pattern programs of our own, with 49 SAT formulas (no counterexample, two solvers) and with the keeper's `nw_tool.py`.
- **Whose work this builds on.** The search started from Brian Pursley's network with 376 comparators and 20 layers ([doi 10.5281/zenodo.25173420](https://doi.org/10.5281/zenodo.25173420), CC BY 4.0). The first seven layers are the same, and 335 of his 376 comparators are still in ours. The listed network with 375 comparators and 21 layers is by Dustin Habersang.
- We do not claim that 375 or 20 is the least possible.
