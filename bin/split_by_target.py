#!/usr/bin/env python3

"""
Create one FASTA file per target.

Each target-specific FASTA contains:
- contigs assigned to that target
- matching reference sequences for the same target

This makes downstream alignment transparent and publication-friendly.
"""

import argparse
import csv
import os
from collections import defaultdict
from typing import Dict


def read_fasta(path: str) -> Dict[str, str]:
    """Simple FASTA parser returning a dict of header -> sequence."""
    records = {}
    header = None
    seq_lines = []

    with open(path, encoding="utf-8") as fh:
        for raw_line in fh:
            line = raw_line.strip()
            if not line:
                continue
            if line.startswith(">"):
                if header is not None:
                    records[header] = "".join(seq_lines)
                header = line[1:].split()[0]
                seq_lines = []
            else:
                seq_lines.append(line)

    if header is not None:
        records[header] = "".join(seq_lines)

    return records


def append_fasta(path: str, header: str, seq: str) -> None:
    """Append one sequence to a FASTA file."""
    with open(path, "a", encoding="utf-8") as fh:
        fh.write(f">{header}\n")
        for i in range(0, len(seq), 80):
            fh.write(seq[i:i+80] + "\n")


def read_refs_csv(path: str) -> Dict[str, dict]:
    """Read reference metadata and index by ref_id."""
    refs = {}
    with open(path, newline="", encoding="utf-8") as fh:
        reader = csv.DictReader(fh)
        for row in reader:
            refs[row["ref_id"]] = row
    return refs


def main() -> None:
    parser = argparse.ArgumentParser(description="Split contigs and refs into target-specific FASTA files.")
    parser.add_argument("--assignment", required=True, help="Assignment TSV")
    parser.add_argument("--contigs", required=True, help="Combined contigs FASTA")
    parser.add_argument("--refs", required=True, help="Combined refs FASTA")
    parser.add_argument("--refs-csv", required=True, help="Reference metadata CSV")
    parser.add_argument("--outdir", required=True, help="Output directory")
    args = parser.parse_args()

    os.makedirs(args.outdir, exist_ok=True)

    contigs = read_fasta(args.contigs)
    refs = read_fasta(args.refs)
    refs_meta = read_refs_csv(args.refs_csv)

    # target -> list of contig IDs
    assigned_contigs = defaultdict(list)

    with open(args.assignment, newline="", encoding="utf-8") as fh:
        reader = csv.DictReader(fh, delimiter="\t")
        for row in reader:
            contig_id = row["contig_id"]
            target_name = row["target_name"]
            if contig_id in contigs and target_name and target_name != "UNASSIGNED":
                assigned_contigs[target_name].append(contig_id)

    # Build a reverse index: target -> reference IDs
    refs_by_target = defaultdict(list)
    for ref_id, meta in refs_meta.items():
        refs_by_target[meta["target_name"]].append(ref_id)

    all_targets = sorted(set(list(assigned_contigs.keys()) + list(refs_by_target.keys())))

    for target_name in all_targets:
        outpath = os.path.join(args.outdir, f"{target_name}.fasta")

        # First add user contigs assigned to this target
        for contig_id in assigned_contigs.get(target_name, []):
            append_fasta(outpath, contig_id, contigs[contig_id])

        # Then add references associated with the same target
        for ref_id in refs_by_target.get(target_name, []):
            if ref_id in refs:
                append_fasta(outpath, ref_id, refs[ref_id])


if __name__ == "__main__":
    main()
