"""Build a review queue from ranked retrieval runs and completed judgments."""
import argparse
import csv
import json
from collections import defaultdict


def records(stream, header):
    rows = csv.reader(stream, strict=True)
    if next(rows, None) != header.split(","):
        raise ValueError(f"expected header {header}")
    for row in rows:
        if len(row) != len(header.split(",")) or any(not x.strip() for x in row):
            raise ValueError(f"invalid fields at line {rows.line_num}")
        yield row


def build_queue(runs, judgments, depth):
    if depth < 1:
        raise ValueError("depth must be positive")
    judged = {tuple(row) for row in records(judgments, "query,document")}
    pool = defaultdict(dict)
    ranks = set()
    seen = set()
    for run, query, document, raw_rank in records(runs, "run,query,document,rank"):
        rank = int(raw_rank)
        if rank < 1 or (run, query, rank) in ranks or (run, query, document) in seen:
            raise ValueError("ranks must be positive and ranks and documents unique per run/query")
        ranks.add((run, query, rank))
        seen.add((run, query, document))
        if rank <= depth and (query, document) not in judged:
            pool[query, document][run] = rank
    queue = [dict(query=q, document=d, ranks=dict(sorted(provenance.items())))
             for (q, d), provenance in pool.items()]
    return sorted(queue, key=lambda row: (row["query"], min(row["ranks"].values()),
                                          -len(row["ranks"]), row["document"]))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("runs")
    parser.add_argument("judgments")
    parser.add_argument("--depth", type=int, default=10)
    args = parser.parse_args()
    try:
        with open(args.runs, encoding="utf-8-sig", newline="") as runs, open(
                args.judgments, encoding="utf-8-sig", newline="") as judgments:
            print(json.dumps(build_queue(runs, judgments, args.depth), indent=2))
    except (OSError, ValueError, csv.Error) as error:
        parser.exit(2, f"Queue error: {error}\n")


if __name__ == "__main__":
    main()
