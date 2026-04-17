# Workflow overview

## Current logic

The current repository implements a contig-first workflow for viral sequence analysis.

### Steps

1. collect all project contig FASTA files
2. collect all project reference FASTA files
3. concatenate contigs into one multi-FASTA
4. concatenate references into one multi-FASTA
5. build BLAST database from references
6. run BLAST of contigs against references
7. assign each contig to the best target using refs metadata
8. build grouped FASTA files per target
9. align each target separately with MAFFT

## Why this is useful

This structure is especially suitable for manuscript-linked analyses where:

- contigs already exist
- reference-guided grouping is needed
- segment-wise or gene-wise alignment is required
- reproducibility must be demonstrated in a public repository
