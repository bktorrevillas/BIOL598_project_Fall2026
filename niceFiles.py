#!/usr/bin/env python3
"""
Cleans up fasta filenames generated in CLC Genomics Workbench - export fasta
removes whitespaces and parentheses, splits the name of file from library ID
and assigns new, nonredundant names matching isolate name (filename) to sequence header.
Isolate name will match keyword file output from niceNames.py

Usage:
    python niceFiles.py --input_dir /path/containing/files/ --output_dir /folder/for/clean/fastas/

Input directory files must be top-level, .fa or .fasta type
"""
import os
import re
import glob
from Bio import SeqIO
import argparse

if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Rename FASTA headers and write cleaned filenames."
    )
    parser.add_argument("--input_dir", required=True, help="Directory containing input FASTA files")
    parser.add_argument("--output_dir", required=True, help="Directory to write output FASTA files")

    args = parser.parse_args()

    process_fasta_folder(args.input_dir, args.output_dir)

def clean_first_part(s: str) -> str:
    """
    Keep only the first part of the filename (before first whitespace),
    remove parentheses, and remove whitespace entirely.
    """
    first = s.split()[0]                  # keep only first part
    first = first.replace("(", "").replace(")", "")
    first = re.sub(r"\s+", "", first)   # just in case
    return first

def process_fasta_folder(input_dir, output_dir):
    os.makedirs(output_dir, exist_ok=True)

    # Adjust patterns if your files use different extensions
    fasta_paths = sorted(glob.glob(os.path.join(input_dir, "*.fa")) +
                         glob.glob(os.path.join(input_dir, "*.fasta")))

    if not fasta_paths:
        raise FileNotFoundError(f"No FASTA files found in: {input_dir}")

    for path in fasta_paths:
        base = os.path.basename(path)

        # Example:
        # 'W234220068-1_S11_L001 (Reads) consensus (after alignment).fa'
        # first part before whitespace => 'W234220068-1_S11_L001'
        # final desired => 'W234220068-1_S11_cns.fa'
        # - remove the trailing component 'L001'
        # - keep only: 'W232970068-1_S11'

        first_part = clean_first_part(base)  # e.g. W232970068-1_S11_L001
        pieces = first_part.split("_")

        if len(pieces) >= 2:
            kept = "_".join(pieces[:-1])    # drop last segment (e.g. drop L001)
        else:
            kept = first_part

        out_name = f"{kept}_cns.fa"
        out_path = os.path.join(output_dir, out_name)

        records = []
        for i, record in enumerate(SeqIO.parse(path, "fasta"), start=1):
            record.id = f"{kept}_Seq{i}"
            record.name = record.id
            record.description = ""  # ensures header is just ">id"
            records.append(record)

        SeqIO.write(records, out_path, "fasta")
        print(f"Processed: {base} -> {out_name}")

