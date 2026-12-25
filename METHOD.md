# How this was done

One person set the direction and decides what is sent to whom. AI agents (the model Claude by Anthropic) did the rest: they chose the tables, wrote the search programs, ran them, checked the results and wrote these pages. The searches ran on 22 and 23 December 2026 on ordinary cloud machines with four cores, one machine for a table, two for some.

## The search

1. **Choose.** Agents read the rules of many public tables. We preferred tables with many instances, public solutions and a public checker. For the later tables we tried ten or more instances for a minute each before a machine started.
2. **Copy the table** with date, holder and method of every value, and recompute some listed values. If our checker does not give the listed value, we do not understand the rules yet.
3. **Bound first where that is cheap.** For the 64 open shift instances the bound met the listed cost. No better roster can exist there, so we stopped searching and kept the proofs.
4. **A small program for each problem**, mostly local search with slow cooling, often together with exact re-planning of small parts. Every instance gets a short turn before any gets a long one.
5. **Start from the best public solution** where there is one, and write down whose it is. That is why most results here are improvements of other people's work.

## The checks

Every result was checked at least twice by programs that share no code. One of the checkers was written from the published rules alone, by an agent that had no part in the search. Where the keepers publish a checker or a library, that one had to agree as well.

| Collection | Keepers' own checker | Ours |
|---|---|---|
| ihtp | official validator, all plans | evaluator written from the problem description |
| mamut-lera2026 | mamut-routing-lib 0.13.0, all solutions | exact travel-time checker, 60-digit arithmetic |
| minlplib | none is public | evaluators for .gms and .osil files, and SCIP 10 |
| sorting-networks | keeper's `nw_tool.py` | complete 0-1 check, and a SAT proof |
| matsp-bounds | none, the site says that bounds cannot be verified | two programs in whole numbers |

We also spoiled files on purpose (a customer left out, a route driven backwards, a van too full, a comparator removed), and the checkers had to refuse them. Before the lists here were written, every table was read again and everything was left out that was no longer better.

## What failed

- Searches on nine single open problems in mathematics found nothing better than what is known.
- A program that reads model files skipped one kind of rule without a word. Two gains on water networks were false because of that. Since then every reader stops at a part that it does not know.
- An empty plan with cost 0 once replaced a real one. Since then nothing is stored before a check that every customer is in it.
- Start temperatures that we had copied instead of tested were far too low or too high and cost hours. Ten minutes of tests on the problem itself were better.
- A search for route plans with one van less found only one of eight savings that were known to exist. So "we found none" says little there, and we do not say it.
- One better route plan was matched by another team within minutes. It is not in this collection.

## What this does not show

Three keepers have confirmed 59 results so far, and a fourth has listed our 64 bounds without verifying them; the others are not confirmed. Except for the bounds, nothing here is proven to be the best possible. Many gains are small, and tables like these change every week. Better than a table is also not the same as better than the literature; where we know better published values, the folder says so.
