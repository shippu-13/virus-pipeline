#!/usr/bin/env python3

"""
Assign each contig to the best reference-supported target.

Why this script exists:
- BLAST itself only reports hits.
- For downstream alignment and phylogeny we need a cleaner table:
  contig -> best reference -> target name.
- The target name is read from refs.csv, so the logic is not hardcoded
  only for orthoreovirus.

The script keeps the logic intentionally simple in v1:
- pick the best hit using (bitscore, pident, coverage)
- attach target metadata from refs.csv
- write a clean summary table
"""

import argparse
import csv
from typing import Dict


def read_refs_csv(path: str) -> Dict[str, dict]:
    """Read reference metadata and index it by ref_id."""
    refs = {}
    with open(path, newline="", encoding="utf-8") as fh:
        reader = csv.DictReader(fh)
        for row in reader:
            refs[row["ref_id"]] = row
    return refs


def main() -> None:
    parser = argparse.ArgumentParser(description="Assign contigs to targets based on BLAST and refs metadata.")
    parser.add_argument("--blast", required=True, help="BLAST output in TSV format")
    parser.add_argument("--refs-csv", required=True, help="Reference metadata CSV")
    parser.add_argument("--out", required=True, help="Output assignment TSV")
    args = parser.parse_args()

    refs = read_refs_csv(args.refs_csv)
    best_hits = {}

    with open(args.blast, newline="", encoding="utf-8") as fh:
        reader = csv.reader(fh, delimiter="\t")
        for row in reader:
            if not row:
                continue

            # BLAST columns defined in main workflow:
            # qseqid sseqid pident length mismatch gapopen qstart qend sstart send evalue bitscore qlen slen
            qseqid = row[0]
            sseqid = row[1]
            pident = float(row[2])
            length = int(row[3])
            evalue = row[10]
            bitscore = float(row[11])
            qlen = int(row[12])

            coverage = length / qlen if qlen else 0.0
            score = (bitscore, pident, coverage)

            if qseqid not in best_hits or score > best_hits[qseqid]["score"]:
                ref_meta = refs.get(sseqid, {})
                best_hits[qseqid] = {
                    "contig_id": qseqid,
                    "best_ref": sseqid,
                    "virus_name": ref_meta.get("virus_name", "NA"),
                    "target_name": ref_meta.get("target_name", "UNASSIGNED"),
                    "target_type": ref_meta.get("target_type", "unknown"),
                    "pident": pident,
                    "aligned_length": length,
                    "query_coverage": round(coverage, 4),
                    "bitscore": bitscore,
                    "evalue": evalue,
                    "score": score,
                }

    with open(args.out, "w", newline="", encoding="utf-8") as out_fh:
        writer = csv.writer(out_fh, delimiter="\t")
        writer.writerow([
            "contig_id",
            "best_ref",
            "virus_name",
            "target_name",
            "target_type",
            "pident",
            "aligned_length",
            "query_coverage",
            "bitscore",
            "evalue",
        ])

        for contig_id in sorted(best_hits):
            hit = best_hits[contig_id]
            writer.writerow([
                hit["contig_id"],
                hit["best_ref"],
                hit["virus_name"],
                hit["target_name"],
                hit["target_type"],
                hit["pident"],
                hit["aligned_length"],
                hit["query_coverage"],
                hit["bitscore"],
                hit["evalue"],
            ])


if __name__ == "__main__":
    main()
