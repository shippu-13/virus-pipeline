// ------------------------------------------------------------
// Run one MAFFT alignment per grouped FASTA.
// ------------------------------------------------------------

process ALIGN_TARGETS {
    tag { target_name }

    publishDir { "${params.outdir}/alignments" }, mode: 'copy'

    input:
    path grouped_dir

    output:
    path '*.aligned.fasta'

    script:
    """
    mkdir -p tmp_alignments
    shopt -s nullglob
    for f in ${grouped_dir}/*.fasta; do
        name=$(basename "\$f" .fasta)
        mafft --auto "\$f" > "\${name}.aligned.fasta"
    done
    """
}
