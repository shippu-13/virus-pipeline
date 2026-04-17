// ------------------------------------------------------------
// Use Python to assign each contig to the best target.
//
// Here "target" is a universal term and can represent:
// - segment
// - gene
// - region
// ------------------------------------------------------------

process ASSIGN_TARGETS {
    tag 'assign_targets'

    input:
    path blast_hits
    path refs_csv

    output:
    path 'contig_target_assignment.tsv'

    script:
    """
    python3 ${projectDir}/bin/assign_targets.py \
      --blast ${blast_hits} \
      --refs-csv ${refs_csv} \
      --out contig_target_assignment.tsv
    """
}
