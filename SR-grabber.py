#!/usr/bin/env python3
"""
Find paired FASTQ files (R1/R2) for sample IDs listed in a text file,
searching recursively from a source directory, and copy the pairs
into a destination directory.

Usage:
    python SR-grabber.py SOURCE_DIR KEYWORDS_FILE DEST_DIR [--dry-run]

Keywords file: one sample ID per line. Blank lines and lines starting
with '#' are ignored.
"""

import argparse         # Enables arguments to be entered from the command line when invoking the script
import re               # A module for handling special characters more like regular expressions, mostly needed for the other script for handling consensus but I eventall plan to wrap all these tools into one pipeline. 
import shutil           # Module for copying files once found
import sys              # Module enables script to make and alter directories
from pathlib import Path # Creates a new object class "Path" sothat operations like join, read/write and copy files can be done on the object.

# Matches the read number (1 or 2) as a token, e.g. "_R1_001", "_1.", ".R2."
# The lookarounds stop it matching inside longer numbers such as "_001" or "L1".
MATE_RE = re.compile(r"(?<![A-Za-z0-9])R?([12])(?![0-9])")


def warn(msg):
    print(f"WARNING: {msg}", file=sys.stderr)


def load_keywords(path):
    keywords = []
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            kw = line.strip()
            if kw and not kw.startswith("#") and kw not in keywords:
                keywords.append(kw)
    return keywords


def is_fastq(path):
    name = path.name.lower()
    return name.endswith(".fastq") or name.endswith(".fastq.gz")


def matches_keyword(filename, keyword):
    """Filename must start with the keyword, and the keyword must end at a
    token boundary (so 'S1' does not match 'S10_R1...')."""
    if not filename.startswith(keyword):
        return False
    rest = filename[len(keyword):]
    return rest == "" or not rest[0].isalnum()


def find_mate(filename, keyword):
    """Return '1' or '2' based on the part of the filename after the keyword."""
    remainder = filename[len(keyword):]
    m = MATE_RE.search(remainder)
    return m.group(1) if m else None


def main():
    parser = argparse.ArgumentParser(description="Copy R1/R2 FASTQ pairs for listed sample IDs.")
    parser.add_argument("source", type=Path, help="Top-level folder to search recursively")
    parser.add_argument("keywords", type=Path, help="Text file with one sample ID per line")
    parser.add_argument("dest", type=Path, help="Directory to copy matched files into")
    parser.add_argument("--dry-run", action="store_true", help="Report what would be copied without copying")
    args = parser.parse_args()

    source = args.source.resolve()
    dest = args.dest.resolve()

    if not source.is_dir():
        sys.exit(f"ERROR: source directory does not exist: {source}")
    if not args.keywords.is_file():
        sys.exit(f"ERROR: keywords file does not exist: {args.keywords}")

    keywords = load_keywords(args.keywords)
    if not keywords:
        sys.exit("ERROR: no keywords found in keywords file")



    # Collect all FASTQ files recursively, skipping anything already inside the destination.
    fastq_files = []
    for path in source.rglob("*"):
        if path.is_file() and is_fastq(path):
            if dest in path.resolve().parents:
                continue
            fastq_files.append(path)

    # Map keyword -> {'1': [paths], '2': [paths]}
    # Each file is assigned to the longest keyword it matches, so overlapping IDs don't clash.
    index = {kw: {"1": [], "2": []} for kw in keywords}
    unassigned_mates = []
    for f in fastq_files:
        candidates = [kw for kw in keywords if matches_keyword(f.name, kw)]
        if not candidates:
            continue
        kw = max(candidates, key=len)
        mate = find_mate(f.name, kw)
        if mate is None:
            unassigned_mates.append(f)
            continue
        index[kw][mate].append(f)

    for f in unassigned_mates:
        warn(f"could not determine R1/R2 for file: {f}")

    copied_pairs = 0
    problems = 0

    for kw in keywords:
        r1 = index[kw]["1"]
        r2 = index[kw]["2"]

        if not r1 and not r2:
            warn(f"no FASTQ files found for keyword '{kw}'")
            problems += 1
            continue

        if not r1 or not r2:
            missing = "R2" if not r2 else "R1"
            found = r1 or r2
            warn(f"keyword '{kw}' is missing {missing} mate (found: {', '.join(p.name for p in found)})")
            problems += 1
            continue

        if len(r1) > 1 or len(r2) > 1:
            warn(f"keyword '{kw}' has multiple R1 or R2 files, skipping to avoid ambiguity: "
                 f"R1={[p.name for p in r1]} R2={[p.name for p in r2]}")
            problems += 1
            continue

        for src in (r1[0], r2[0]):
            target = dest / src.name
            if args.dry_run:
                print(f"[dry-run] would copy {src} -> {target}")
            else:
                dest.mkdir(parents=True, exist_ok=True)
                shutil.copy2(src, target)
                print(f"Copied {src} -> {target}")
        copied_pairs += 1

    print()
    print(f"Done. Pairs {'that would be ' if args.dry_run else ''}copied: {copied_pairs} of {len(keywords)} keywords.")
    if problems:
        print(f"{problems} keyword(s) had warnings (see above).")


if __name__ == "__main__":
    main()

