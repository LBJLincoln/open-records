# Open Records

Many research groups keep public tables with the best known solutions of their benchmark problems. This repository holds **1,068 solutions and 64 lower bounds that are better than the values listed in six of these tables**, read on 23 December 2026. AI agents computed them. Every folder has the files, their origin and a program that checks them.

| Collection | Problem | Better than listed | Largest gain | Started from |
|---|---|---:|---:|---|
| [mamut-lera2026](mamut-lera2026) | delivery routes in rush-hour traffic | 951 of 960 | 21.1 % | listed solutions |
| [minlplib](minlplib) | nonlinear and mixed-integer models | 58, and 18 first points | 91 % | own work and listed points |
| [ihtp](ihtp) | hospital admissions, theatres, nurses | 55 of 60 | 1.4 % | published plans |
| [cvrplib-xtw](cvrplib-xtw) | delivery routes with time windows | 3 of 100 | 0.02 % | listed plans |
| [sorting-networks](sorting-networks) | sorting network for 50 inputs | 1 | one layer | a listed network |
| [matsp-bounds](matsp-bounds) | shift scheduling, lower bounds | 64 of 64 open | 0.3 % | own proofs |

**Confirmed so far: 59.** On 24 December 2026 the keepers of three tables checked and listed the results of ihtp, cvrplib-xtw and sorting-networks. By 18:08 UTC the same day others had improved 35 of the 59 again; 24 stood as the best known.

**Listed, not verified by the keeper: 64.** Our lower bounds for shift scheduling stand on [schedulingbenchmarks.org](https://www.schedulingbenchmarks.org/matsp/) since the same day. With them, the page shows a bound equal to the best known cost for all 225 multi-activity instances. That page does not verify bounds; the proof and two programs are in [matsp-bounds](matsp-bounds), and we would be glad if somebody checked them.

**Second round, 25 December: 11 more hospital plans** that are better than the values listed that evening: [ihtp-2](ihtp-2). They are sent to the keeper and not confirmed.

Every value with its source and time of reading: [RESULTS.md](RESULTS.md) and [results.csv](results.csv).

**Check everything** (needs python3, git and g++):

    git clone https://github.com/LBJLincoln/open-records && cd open-records && ./check.sh

`./check.sh ihtp` checks one folder. The programs fetch the instances, and the keepers' own checkers where these are public, from the keepers' sites.

**How it was made.** Agents chose the tables, read the rules and wrote a small search program for each problem. Most searches started from the best listed solution. At least two programs that share no code checked every result, the keepers' own among them where it is public. All tables were read again before this list was written. One person gave the direction and decides what is sent. [METHOD.md](METHOD.md) says more, also about what failed.

**What is not claimed**

- The other results are not confirmed by a keeper yet, and somebody may have found better ones since.
- No solution is claimed to be the best possible. Only the 64 bounds are proofs, and they are about other people's rosters.
- Better than a table is not better than the literature. For 7 of the 58 MINLPLib points, the one with the largest gain among them, papers report better values. 8 of the 58 are points of others that the library already has in a sister form.
- Most solutions were developed from listed ones and still hold parts of them. We thank their authors: Florian Rascoussier (rush-hour routes); Adam Faust, Uran Lajçi, Kadri Sylejmani, Sangyeon Wang, Alfonso Gippini Requeijo (hospitals); Leon Lan, Niels Wouda, Nam Dũng Hoang, Tuan Le, Akribia Team (time windows); Brian Pursley (sorting); Didier Stadelmann, Satoshi Kawasaki, Syed Inayatullah, Bragalli et al., Xiang He, Shaowei Cai and several solver teams (MINLPLib); Zeel Patel and Jun-ichi Kushida (shifts). Each folder says who made what.

**Cite** with [CITATION.cff](CITATION.cff), together with the authors of the instances. **Licence:** data CC BY 4.0, programs MIT, see [LICENSE](LICENSE). **Questions, errors, better values:** please open an issue.
