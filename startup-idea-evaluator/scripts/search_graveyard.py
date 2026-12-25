#!/usr/bin/env python3
"""Rank local case notes by keyword overlap. Python 3.10+, standard library."""

import argparse
import re
from pathlib import Path

STOPWORDS = set("""
    a an the and or for to of in on with by is are was were be that this it
    as at from into startup company app platform based no do we us our you
""".split())
FIELDS = "Name Sector Subcategory Raised Years Failure_Tags History Lesson".split()


def tokenize(text: str) -> set[str]:
    words = re.findall(r"[^\W_]+", text.casefold())
    return {w for w in words if len(w) >= 2 and w not in STOPWORDS}


def tag_tokens(tags: str) -> set[str]:
    # Preserve full tags and split both NegativeUnitEconomics and BOMCostTrap.
    spaced = re.sub(r"(?<=[a-z0-9])(?=[A-Z])|(?<=[A-Z])(?=[A-Z][a-z])", " ", tags)
    return tokenize(tags) | tokenize(spaced)


def read_table(path: Path, fields: list[str]):
    with path.open(encoding="utf-8-sig") as stream:
        if stream.readline().rstrip("\r\n").split("\t") != fields:
            raise ValueError(f"{path.name}: unexpected header")
        for number, line in enumerate(stream, 2):
            if not line.strip():
                continue
            cells = [cell.strip() for cell in line.rstrip("\r\n").split("\t")]
            if len(cells) != len(fields) or not all(cells) or r"\t" in line:
                raise ValueError(f"{path.name}:{number}: expected {len(fields)} nonempty tab-separated fields")
            yield dict(zip(fields, cells))


def load_rows(data_dir: str | Path, sector_filter: str | None = None) -> list[dict[str, str]]:
    directory = Path(data_dir)
    index = read_table(directory / "index.tsv", "File Sector_Scope Record_Count Key_Themes".split())
    counts = {}
    for entry in index:
        name = entry["File"]
        if name in counts or not re.fullmatch(r"[a-z0-9_]+\.tsv", name):
            raise ValueError(f"Invalid or duplicate sector file in index: {name}")
        counts[name] = int(entry["Record_Count"])
    files = {p.name for p in directory.glob("*.tsv") if p.name != "index.tsv"}
    if not counts or files != set(counts):
        raise ValueError(f"Check index.tsv and sector files. Differences: {sorted(files ^ set(counts))}")
    rows = []
    for name in sorted(files):
        if sector_filter and sector_filter.casefold() not in Path(name).stem:
            continue
        records = list(read_table(directory / name, FIELDS))
        if not records or len(records) != counts[name]:
            raise ValueError(f"{name}: expected {counts[name]} records, found {len(records)}")
        for record in records:
            record["_source_file"] = name
            rows.append(record)
    return rows


def match(record, query):
    groups = (
        (4, tokenize(record["Name"])),
        (3, tokenize(record["Sector"] + " " + record["Subcategory"])),
        (2.5, tag_tokens(record["Failure_Tags"])),
        (1.5, tokenize(record["History"] + " " + record["Lesson"])),
    )
    hits = set()
    score = 0
    for weight, tokens in groups:
        common = query & tokens
        hits.update(common)
        score += weight * len(common)
    return score, sorted(hits)


def score_record(record, query_tokens):
    return match(record, query_tokens)[0]


def main() -> None:
    parser = argparse.ArgumentParser(description="Search unverified startup case notes.")
    parser.add_argument("query", help="Keywords describing the idea, sector, business model or risks")
    parser.add_argument("--top", type=int, default=5, help="Maximum results (default 5)")
    parser.add_argument("--sector", help="Sector filename substring, e.g. saas or fintech")
    args = parser.parse_args()
    if args.top < 1:
        parser.error("--top must be positive")
    query = tokenize(args.query)
    if not query:
        parser.error("Include at least one searchable keyword, e.g. AI or robotics")
    try:
        rows = load_rows(Path(__file__).resolve().parents[1] / "data", args.sector)
    except (OSError, ValueError) as error:
        parser.error(str(error))
    if not rows:
        parser.error("Unknown sector. See data/index.tsv for sector filenames.")

    ranked = []
    for row in rows:
        score, hits = match(row, query)
        if hits:
            ranked.append((score, hits, row))
    ranked.sort(key=lambda item: (-item[0], item[2]["Name"].casefold()))
    if not ranked:
        print("No keyword matches. Try synonyms or inspect data/index.tsv.")
        return

    print("UNVERIFIED CASE NOTES | Check outcomes, dates, amounts and claims before citing.")
    for idx, (_, hits, row) in enumerate(ranked[:args.top], 1):
        print(f"\n[{idx}] {row['Name']} | {row['Sector']} / {row['Subcategory']}")
        print(f"    File: {row['_source_file']} | Matched: {', '.join(hits)}")
        print(f"    Case period: {row['Years']} | Amount as recorded: {row['Raised']}")
        print(f"    Tags: {row['Failure_Tags']}")
        print(f"    History: {row['History']}")
        print(f"    Lesson: {row['Lesson']}")


if __name__ == "__main__":
    main()
