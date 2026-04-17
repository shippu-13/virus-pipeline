// ------------------------------------------------------------
// Build a BLAST database from references and BLAST the contigs
// against it.
// ------------------------------------------------------------

process BLAST_REFS {
    tag 'blast_refs'

    input:
    path contigs_fasta
    path refs_fasta

    output:
    path 'blast_hits.tsv'

    script:
    """
    makeblastdb -in ${refs_fasta} -dbtype nucl -out refdb

    blastn \
      -query ${contigs_fasta} \
      -db refdb \
      -out blast_hits.tsv \
      -outfmt '6 qseqid sseqid pident length mismatch gapopen qstart qend sstart send evalue bitscore qlen slen' \
      -max_target_seqs 10 \
      -evalue 1e-10
    """
}
