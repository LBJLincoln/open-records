# Results

Every value is in [results.csv](results.csv): the listed value with its holder, date, source link and time of reading, our value, the difference, how it was found, which programs checked it, and the file. On 24 December 2026 the keepers confirmed and listed the 55 plans of ihtp, the three of cvrplib-xtw and the network of sorting-networks. By 18:08 UTC the same day others had improved 34 of the 55 and XTW-n766 again; 21 plans of ihtp, two of cvrplib-xtw and the network stood as the best known. The 64 bounds of matsp-bounds are listed too; their keeper does not verify bounds. The results for mamut-lera2026 and minlplib are sent and not yet confirmed.

| Collection | Table, read on 23 December 2026 (UTC) | Values | Gain: smallest, median, largest | How found |
|---|---|---:|---|---|
| mamut-lera2026 | [ANR-MAMUT/MAMUT-routing-Lera2026](https://github.com/ANR-MAMUT/MAMUT-routing-Lera2026), commit 9a212cd, 23:22 | 951 | 0.005 %, 2.9 %, 21.1 % | all improved from listed solutions |
| minlplib | [MINLPLib](https://www.minlplib.org/instances.html), state a3162f89, 23:21 | 58 | 0.0002 %, 0.6 %, 91 % | 12 own, 22 improved from listed points, 16 the same finds carried over to a sister form (another formulation of the same problem), 8 points of others carried over in this way |
| ihtp | [IHTP upper bounds](https://ihtc2024.github.io/ihtp/index.html), 23:21 | 55 | 0.01 %, 0.2 %, 1.4 % | all improved from published plans |
| cvrplib-xtw | [CVRPLIB, set XTW](https://galgos.inf.puc-rio.br/cvrplib/en/vrptw/instances), 23:26 | 3 | 0.014 %, 0.019 %, 0.022 % | all improved from listed plans |
| sorting-networks | [list by Bert Dobbelaere](https://bertdobbelaere.github.io/sorting_networks_extended.html), 23:21 | 1 | one layer or one comparator | improved from a listed network |
| **Solutions** | | **1,068** | | |
| matsp-bounds | [multi-activity shift scheduling](https://www.schedulingbenchmarks.org/matsp/), 23:27 | 64 | 0.02 %, 0.08 %, 0.3 % | own proofs; each bound equals the listed cost |

Not in these numbers: 18 first points for MINLPLib problems without a listed one ([first-points.csv](minlplib/first-points.csv)).

## Examples: large gains and what stands behind them

| Instance | Listed | Ours | |
|---|---:|---:|---|
| waternd_fosspoly1 (MINLPLib) | 322,922.24 | 28,081.07 | papers report 27,051 |
| densitymod (MINLPLib) | 0.087078 | 0.059906 | own work |
| Lera-RC2_10_1-S3, TDVRPTW (MAMUT) | 64,993.79 | 51,255.62 | from the listed solution |
| pooling_sppc3stp (MINLPLib) | -104,854.41 | -123,992.51 | a paper reports -124,531.25 |
| mpbp_06 (MINLPLib, maximise) | 296.92 | 337.15 | from the listed point |
| i16 (IHTP) | 10,067 | 9,922 | from a published plan |
