#!/usr/bin/env python3
"""Zero-dependency keyword & tag matcher for startup graveyard TSV datasets.
Prints only the top N matching failed startups to minimize LLM token usage.
"""

import argparse
import glob
import os
import re
import sys

STOPWORDS = {
    "a", "an", "the", "and", "or", "for", "to", "of", "in", "on", "with",
    "by", "is", "are", "was", "were", "be", "that", "this", "it", "as",
    "at", "from", "into", "startup", "company", "app", "platform", "based"
}


def tokenize(text: str) -> set[str]:
    tokens = re.findall(r"[a-z0-9]+", text.lower())
    return {t for t in tokens if len(t) > 2 and t not in STOPWORDS}


def load_rows(data_dir: str, sector_filter: str | None = None) -> list[dict[str, str]]:
    rows = []
    pattern = os.path.join(data_dir, "*.tsv")
    for path in sorted(glob.glob(pattern)):
        basename = os.path.basename(path)
        if basename == "index.tsv":
            continue
        if sector_filter and sector_filter.lower() not in basename.lower():
            continue
        with open(path, "r", encoding="utf-8") as f:
            lines = [line.rstrip("\n") for line in f if line.strip()]
        if len(lines) < 2:
            continue
        headers = [h.strip() for h in lines[0].split("\t")]
        for line in lines[1:]:
            parts = [p.strip() for p in line.split("\t")]
            if len(parts) < len(headers):
                parts.extend([""] * (len(headers) - len(parts)))
            record = dict(zip(headers, parts))
            record["_source_file"] = basename
            rows.append(record)
    return rows


def score_record(record: dict[str, str], query_tokens: set[str]) -> float:
    if not query_tokens:
        return 0.0
    name_tokens = tokenize(record.get("Name", ""))
    sector_tokens = tokenize(record.get("Sector", "") + " " + record.get("Subcategory", ""))
    tag_tokens = tokenize(record.get("Failure_Tags", ""))
    body_tokens = tokenize(record.get("History", "") + " " + record.get("Lesson", ""))

    score = 0.0
    score += 4.0 * len(query_tokens & name_tokens)
    score += 3.0 * len(query_tokens & sector_tokens)
    score += 2.5 * len(query_tokens & tag_tokens)
    score += 1.5 * len(query_tokens & body_tokens)

    full_blob = " ".join(record.values()).lower()
    for qt in query_tokens:
        if len(qt) >= 5 and qt in full_blob:
            score += 0.5
    return score


def main() -> None:
    parser = argparse.ArgumentParser(description="Search startup graveyard TSV files.")
    parser.add_argument("query", help="Keywords describing idea, sector, business model, or risks")
    parser.add_argument("--top", type=int, default=5, help="Number of top matches to return (default: 5)")
    parser.add_argument("--sector", default=None, help="Optional filename substring filter (e.g., saas, fintech)")
    args = parser.parse_args()

    script_dir = os.path.dirname(os.path.abspath(__file__))
    data_dir = os.path.join(os.path.dirname(script_dir), "data")

    rows = load_rows(data_dir, args.sector)
    if not rows:
        print("No graveyard records found in data directory.", file=sys.stderr)
        sys.exit(1)

    query_tokens = tokenize(args.query)
    scored = []
    for row in rows:
        s = score_record(row, query_tokens)
        if s > 0:
            scored.append((s, row))

    scored.sort(key=lambda x: x[0], reverse=True)
    top_matches = scored[: args.top]

    if not top_matches:
        print(f"No direct keyword matches for: {args.query}. Broaden keywords or inspect data/index.tsv.")
        return

    print(f"TOP {len(top_matches)} GRAVEYARD MATCHES FOR: {args.query}\n")
    for idx, (score, r) in enumerate(top_matches, 1):
        print(
            f"[{idx}] {r.get('Name')} ({r.get('Years')}) | Sector: {r.get('Sector')} / {r.get('Subcategory')} "
            f"| Burned: {r.get('Raised')} | Tags: {r.get('Failure_Tags')}"
        )
        print(f"    History: {r.get('History')}")
        print(f"    Lesson:  {r.get('Lesson')}\n")


if __name__ == "__main__":
    main()
