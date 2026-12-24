# Delivery routes with time windows: CVRPLIB, set XTW

Three plans that are better than the ones [listed by CVRPLIB](https://galgos.inf.puc-rio.br/cvrplib/en/vrptw/instances), read on 23 December 2026, 23:26 UTC. The set has 100 instances. Fewer routes come first, then the shorter distance; the numbers of routes are the listed ones.

| Instance | Ours | Listed | Listed plan by, which ours was developed from | Its routes still in ours |
|---|---:|---:|---|---:|
| [XTW-n701](https://galgos.inf.puc-rio.br/cvrplib/en/bounds/819) | 25 / 60,077 | 25 / 60,090 | Leon Lan and Niels Wouda (Applied Routing) | 15 of 25 |
| [XTW-n766](https://galgos.inf.puc-rio.br/cvrplib/en/bounds/823) | 54 / 123,847 | 54 / 123,864 | Nam Dũng Hoang and Tuan Le (Optima Lab, Vietnam) | 34 of 54 |
| [XTW-n979](https://galgos.inf.puc-rio.br/cvrplib/en/bounds/834) | 85 / 208,858 | 85 / 208,898 | Akribia Team | 59 of 85 |

- `XTW-*.sol`: the plans in CVRPLIB's format. `values.csv`: the same table with dates and checksums.
- `python3 check.py` fetches the instances from CVRPLIB and checks every rule with whole numbers only. `--table` also reads the value lists as they stand now.
- Checked with three programs of our own, written separately. CVRPLIB checked and listed the plans on 24 December 2026. The same day somebody else improved XTW-n766 to 123,843.
- These are small steps (0.014 % to 0.022 %) on other people's plans, and this table changes almost daily. We do not claim that a value is the best possible. The set XTW is not part of the VRPTW challenge that CVRPLIB has announced for 2027.
- The instances are not copied here: CVRPLIB provides them for research use.
