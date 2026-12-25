# Most picks or best chance of getting picked?

**Crossroads Strike won 31 votes. Nuketown '84 won 22.** I’d have put Crossroads first on a chart of total selections. But it appeared 40 times, while Nuketown had only 26 chances.

I worked on map voting with classmates in Penn State STAT 380. For this comparison I ranked the 25 maps with at least 20 decisive offers in the larger log. Here are the four highest selection rates.

![Top six maps by selection rate with 95% Wilson intervals. The four highest rates have overlapping intervals.](comparison.svg)

| Map | Selections | Offers | Selection rate | 95% Wilson interval |
|---|---:|---:|---:|---:|
| Nuketown '84 | 22 | 26 | 84.6% | 66.5–93.9% |
| Diesel | 30 | 38 | 78.9% | 63.7–88.9% |
| Raid | 22 | 28 | 78.6% | 60.5–89.8% |
| Crossroads Strike | 31 | 40 | 77.5% | 62.5–87.7% |

I’d show offers next to every rate. Raising the minimum from 20 to 30 drops Nuketown from the ranking and puts Diesel first. The Wilson intervals describe uncertainty under independent votes. Repeated groups, the opposing map and the number of maps compared make a definitive winner hard to defend.

## Counting an opportunity

| Log | Rows | Missing options or score | Unclear variant | Ties | Decisive votes |
|---|---:|---:|---:|---:|---:|
| A | 589 | 103 | 6 | 69 | 411 |
| B | 250 | 62 | 0 | 34 | 154 |

I used `Map1`, `Map2`, `Choice` and `MapVote`. Every decisive row contributes two offers and one selection. `Choice` identifies the winner. Score order alone can’t tell me which map was picked. The cleaning rules standardize spelling, case and spaces, handle two malformed separators and exclude ambiguous variants.

**Why keep the logs separate?** Seven full entries matched across files, including multiplicity. A matchup and score can recur, so identical entries don’t prove these were the same games. In log B, Nuketown won five of six appearances. Only one map in that log cleared 20 offers.

The original chart put Nuketown around 75%. Here the 84.6% rate refers specifically to decisive offers in log A after excluding ties and seasonal variants. The collection dates and sampling process are unknown.

## Reproduce

With Python 3.12.4, run `python analyze.py` followed by `python -m unittest -v`. No external dependencies are needed. [summary.json](summary.json) contains aggregate audit counts and pairs of selections and offers. [results.json](results.json) contains the rates and intervals for eligible maps. Tests include synthetic spelling errors, ties, invalid choices, score formatting, count reconciliation and a threshold check.

To regenerate summaries in a scratch copy, use `python analyze.py --logs PATH_A PATH_B` with authorized source CSVs kept outside the repository. The raw logs are necessary to check exclusions and cross-log overlap. The ranking can be rebuilt from the summaries alone.

## Scope

My part of the team project was the voting analysis. I used AI to help rebuild it in Python and check the denominator. Only aggregate counts are included. The course logs have no confirmed redistribution terms.
