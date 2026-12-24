# Points for MINLPLib

58 points with a better objective value than the best point listed in [MINLPLib](https://www.minlplib.org) (state 2026-12-22, `a3162f89`, read on 23 December 2026, 23:21 UTC), and 18 first points for `mpbp` problems without a listed one. The largest steps are waternd_fosspoly1 (28,081.07 against 322,922.24), densitymod, pooling_sppc3stp and mpbp_06; the median is 0.6 %.

- `points/*.sol`: the points in the library's format. `values.csv` (58) and `first-points.csv` (18): the values, whose point is listed, where ours comes from, and what we found in the literature.
- `minlplib-76-points.zip`: the same points and both tables as one download.
- `python3 check.py` fetches each model as an OSiL file, works out the objective and every row, bound and whole number, and deletes the model again. `--table` reads the library's table as it stands now, `--scip` asks SCIP as well.
- Checked with two programs on the .gms files, one on the .osil files and with SCIP 10: largest violation 9e-10 (the library allows 1e-8), whole numbers exact.
- **Where they come from.** 34 of the 58 are from our own search or construction; 22 of these started from listed points. 16 are the same finds carried over to a sister form of the problem. 8 are other people's points (ALPHAECP, ANTIGONE, BARON, KNITRO, LINDO) that the library already has for a sister form; they are no finds of ours.
- **Better than the library is not better than the literature.** For 7 of the 58 we know papers with better values: waternd_fosspoly1, waternd_pescara, the three pooling_sppc3 forms, polygon50 and polygon100. For 8 more, papers have an equal or almost equal value. The authors of the mpbp problems may have better points than ours.
- Two bounds on the library's pages lie above checked points and seem to be wrong: waternd_pescara (1837440.41) and nuclear14 (-1.12965944).
- MINLPLib is licensed under CC BY 4.0.
