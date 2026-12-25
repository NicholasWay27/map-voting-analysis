"""Audit two voting logs independently. No event-level data is written."""
import argparse
import csv
import json
import math
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ALIASES = {
    "amrada strike": "armada strike", "apocolypse": "apocalypse",
    "collateral striek": "collateral strike", "collaterel strike": "collateral strike",
    "collaterol strike": "collateral strike", "deisel": "diesel",
    "deprogam": "deprogram", "miami sstrike": "miami strike",
    "miami stirke": "miami strike", "riad": "raid", "ruah": "rush"
}


def label(value):
    value = value.strip().casefold()
    return ALIASES.get(value, value)


def classify(row):
    first, second, chosen = [label(row[col]) for col in ("Map1", "Map2", "Choice")]
    vote = row["MapVote"].strip()
    if not first or not second or not vote:
        return "missing", None
    if first == second or chosen not in (first, second):
        return "inconsistent", None
    if {first, second} & {"collateral", "nuketown '84 halloween"}:
        return "ambiguous_variant", None
    match = re.fullmatch(r"(\d+)\s+t?o\s+(\d+)", vote)
    if not match:
        return "malformed", None
    if int(match[1]) == int(match[2]):
        return "tie", None
    other = second if chosen == first else first
    return "decisive", (chosen, other)


def summarize(rows):
    status, offered, wins = Counter(), Counter(), Counter()
    for row in rows:
        reason, pair = classify(row)
        status[reason] += 1
        if pair:
            offered.update(pair)
            wins[pair[0]] += 1
    return {"audit": dict(sorted(status.items())),
            "counts": {k: [wins[k], offered[k]] for k in sorted(offered)}}


def wilson(wins, n):
    if not 0 <= wins <= n or n == 0:
        raise ValueError("Invalid counts")
    p, z = wins / n, 1.95996398454
    center = p + z*z/(2*n)
    half = z * math.sqrt(p*(1-p)/n + z*z/(4*n*n))
    return [round((center + sign*half)/(1 + z*z/n), 4) for sign in (-1, 1)]


def rank(data, minimum):
    counts = data["counts"]
    decisive = data["audit"]["decisive"]
    if sum(x[0] for x in counts.values()) != decisive or sum(x[1] for x in counts.values()) != 2*decisive:
        raise ValueError("Each decisive vote needs two offers and one selection")
    output = []
    for name, (wins, n) in counts.items():
        interval = wilson(wins, n)
        if n >= minimum:
            output.append({"map": name, "selected": wins, "offered": n,
                           "rate": round(wins/n, 4), "wilson95": interval})
    return sorted(output, key=lambda x: (-x["selected"]/x["offered"], x["map"]))


def report(logs):
    return {k: rank(v, 20) for k, v in logs.items()}


def save(name, data):
    (ROOT / name).write_text(json.dumps(data, indent=2) + "\n", encoding="utf8", newline="\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--logs", type=Path, nargs=2)
    args = parser.parse_args()
    if args.logs:
        logs = {}
        for key, path, expected in zip("AB", args.logs, [589, 250]):
            with path.open(encoding="utf-8-sig", newline="") as file:
                logs[key] = summarize(csv.DictReader(file))
            if sum(logs[key]["audit"].values()) != expected:
                raise ValueError("Unexpected row count")
        save("summary.json", logs)
    else:
        logs = json.loads((ROOT / "summary.json").read_text())
    results = report(logs)
    save("results.json", results)
    from chart import figure
    (ROOT / "comparison.svg").write_text(figure(results["A"]), encoding="utf8", newline="\n")
    for key, data in logs.items():
        print(key, data["audit"], len(results[key]), results[key][:2])
