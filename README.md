# Which map gets picked most often when offered?

A dashboard that counts selections will favor maps that appear more often. How much does the answer change when we divide selections by opportunities?

**Crossroads Strike led on volume with 31 selections. Nuketown '84 led on rate with 22 selections in 26 decisive votes.** Both results come from the larger of two course logs. Among the 25 maps offered at least 20 times, these four had the highest rates.

![Top six maps by selection rate with 95% Wilson intervals. The four highest rates have overlapping intervals.](comparison.svg)

| Map | Selections | Offers | Selection rate | 95% Wilson interval |
|---|---:|---:|---:|---:|
| Nuketown '84 | 22 | 26 | 84.6% | 66.5–93.9% |
| Diesel | 30 | 38 | 78.9% | 63.7–88.9% |
| Raid | 22 | 28 | 78.6% | 60.5–89.8% |
| Crossroads Strike | 31 | 40 | 77.5% | 62.5–87.7% |

I would show both counts and rates and avoid declaring a single winner. Raising the cutoff to 30 offers removes Nuketown '84 and puts Diesel first. The intervals assume independent trials and are descriptive here. Repeated groups, opponent mix and ranking many maps limit confidence in the ordering.

## How the denominator was built

| Log | Rows | Missing options or score | Unclear variant | Ties | Decisive votes |
|---|---:|---:|---:|---:|---:|
| A | 589 | 103 | 6 | 69 | 411 |
| B | 250 | 62 | 0 | 34 | 154 |

The pipeline uses only Map1, Map2, Choice and MapVote. It normalizes capitalization, whitespace and spelling, excludes ambiguous variants, and accepts two scores recorded with a missing letter in the separator. Choice identifies the selected option. Score order cannot tell us which option won. Every retained record contributes two opportunities and one selection.

Seven complete four-field entries matched across logs when counted with multiplicity. The same matchup and score can recur, so these matches cannot identify individual games. I kept the logs separate. In B, Nuketown '84 was chosen five times in six decisive appearances. Only one map in B met the 20-offer cutoff. B cannot confirm the ranking.

The earlier class chart suggested roughly 75% for Nuketown '84. This version defines its own denominator, separates the logs, and excludes ties and seasonal variants. It estimates a different quantity. The sample dates and selection mechanism are unverified.

## Reproduce

With Python 3.12.4, run `python analyze.py` followed by `python -m unittest -v`. No external dependencies are needed. [summary.json](summary.json) contains aggregate audit counts and pairs of selections and offers. [results.json](results.json) contains the rates and intervals for eligible maps. Tests include synthetic spelling errors, ties, invalid choices, score formatting, count reconciliation and a threshold check.

To regenerate summaries in a scratch copy, use `python analyze.py --logs PATH_A PATH_B` with authorized source CSVs kept outside the repository. The raw logs are necessary to check exclusions and cross-log overlap. The ranking can be rebuilt from the summaries alone.

## Contribution and source

I focused on map voting with help from collaborators in Penn State STAT 380. This AI-assisted Python rebuild covers that part of the project. It excludes the other team members’ modeling tasks, original submissions, player records and game artwork. The course logs have no confirmed redistribution terms. Use of derived results and collaborative material requires review.
