// ------------------------------------------------------------
// Concatenate a set of FASTA files into one multi-FASTA.
//
// The input is a text file containing one FASTA path per line.
// This keeps the process simple and transparent.
// ------------------------------------------------------------

process CONCAT_FASTAS {
    tag 'concat_fastas'

    input:
    path fasta_list

    output:
    path 'combined.fasta'

    script:
    """
    while read file; do
        cat "\$file" >> combined.fasta
        printf "\n" >> combined.fasta
    done < ${fasta_list}
    """
}
