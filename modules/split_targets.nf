// ------------------------------------------------------------
// Group contigs and references into target-specific FASTA files.
// ------------------------------------------------------------

process SPLIT_TARGETS {
    tag 'split_targets'

    input:
    path assignments
    path contigs_fasta
    path refs_fasta
    path refs_csv

    output:
    path 'grouped_fastas'

    script:
    """
    mkdir -p grouped_fastas

    python3 ${projectDir}/bin/split_by_target.py \
      --assignment ${assignments} \
      --contigs ${contigs_fasta} \
      --refs ${refs_fasta} \
      --refs-csv ${refs_csv} \
      --outdir grouped_fastas
    """
}
