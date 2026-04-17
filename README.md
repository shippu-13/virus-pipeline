# virus-pipeline

A modular Nextflow + Python workflow for preparing viral contigs for reference-based grouping, alignment, and phylogenetic analysis.

This repository was designed to be **general enough for different viruses**, but the first included project preset is aimed at **orthoreovirus phylogeny from contigs**.

## What this repository does

In the current `contig` mode, the workflow:

1. reads contig FASTA files
2. reads reference FASTA files and reference metadata
3. concatenates contigs and references
4. builds a BLAST database from the references
5. runs `blastn`
6. assigns each contig to the best-supported target (segment / gene / region)
7. writes grouped FASTA files by target
8. aligns each target separately with MAFFT
9. produces summary tables for downstream phylogeny

This is especially useful when you already have assembled contigs from Geneious / SPAdes / other pipelines, but need a **reproducible and publishable workflow** for grouping and alignment.

---

## Current supported mode

- `contig` — for already assembled FASTA contigs

The repository is structured so it can be extended later with:

- raw read mode
- reference-guided consensus mode
- ORF validation
- automated phylogeny building (IQ-TREE / FastTree)

---

## Repository structure

```text
virus-pipeline/
├── main.nf
├── nextflow.config
├── .gitignore
├── README.md
├── conf/
├── modules/
├── subworkflows/
├── bin/
├── assets/
├── docs/
├── projects/
│   └── orthoreovirus/
│       ├── samplesheet.csv
│       ├── refs.csv
│       └── data/
│           ├── contigs/
│           └── refs/
└── tests/
```

---

## General design principles

This repository uses:

- **Nextflow** for orchestration
- **Python** for parsing and sequence grouping logic
- **target-based naming** instead of virus-specific hardcoding

A `target` can be:

- a segment (e.g. `S1`, `M2`, `L1`)
- a gene (e.g. `HA`, `S`, `N`)
- a region (e.g. `RdRp_fragment`)

That makes the same code reusable for orthoreovirus, influenza, coronavirus, paramyxovirus, and other projects.

---

## Requirements

Install these tools in your environment:

- Java
- Nextflow
- Python 3
- BLAST+
- MAFFT

Optional later:

- IQ-TREE
- FastTree
- samtools
- minimap2

---

## Orthoreovirus project preset

The repository includes a starter project here:

```text
projects/orthoreovirus/
```

It contains:

- `samplesheet.csv`
- `refs.csv`
- `data/contigs/`
- `data/refs/`

### samplesheet.csv

This table describes your input sequence files.

### refs.csv

This table links each reference sequence to a target name such as:

- `L1`
- `L2`
- `L3`
- `M1`
- `M2`
- `M3`
- `S1`
- `S2`
- `S3`
- `S4`

---

## Example run

From the repository root:

```bash
nextflow run main.nf \
  --mode contig \
  --project_dir projects/orthoreovirus \
  --outdir results/orthoreovirus \
  -resume
```

---

## Expected outputs

Main outputs are written into the chosen output directory.

Typical files:

- `all_contigs.fasta`
- `all_refs.fasta`
- `blast_hits.tsv`
- `contig_target_assignment.tsv`
- `grouped_fastas/*.fasta`
- `alignments/*.aligned.fasta`
- Nextflow execution report files

---

## Input format expectations

### 1. Contig FASTA headers

Headers should be unique.

Example:

```fasta
>contig_01
ATGCGT...
```

### 2. Reference FASTA headers

Headers should match the `ref_id` values used in `refs.csv`.

Example:

```fasta
>PRV3_S1_ref
ATGCGT...
```

### 3. refs.csv

Example:

```csv
ref_id,virus_name,target_name,target_type,fasta_path
PRV3_S1_ref,Piscine orthoreovirus 3,S1,segment,projects/orthoreovirus/data/refs/PRV3_S1_ref.fasta
PRV3_M2_ref,Piscine orthoreovirus 3,M2,segment,projects/orthoreovirus/data/refs/PRV3_M2_ref.fasta
```

---

## Recommended Git workflow

A simple versioning strategy for manuscript-linked development:

1. `main` branch for stable versions
2. commit every meaningful pipeline change
3. tag manuscript-ready states, for example:

```bash
git tag v1.0-orthoreo-manuscript
```

Suggested commit style:

- `init: create contig workflow`
- `feat: add target assignment from refs metadata`
- `fix: improve grouped fasta generation`
- `docs: add orthoreovirus usage example`

---

## Suggested citation in manuscript methods

You can adapt a sentence like this in your Methods section:

> Viral contigs were processed using a custom reproducible workflow implemented in Nextflow with Python helper scripts for reference-based target assignment, sequence grouping, and segment-wise multiple sequence alignment.

If you publish the repository on GitHub and archive a release, you can also cite the repository version directly.

---

## Future extensions already anticipated by the repository structure

- reverse-complement handling
- overlap-aware contig merging
- ORF quality checks
- selection of shared phylogenetic regions
- automated tree construction
- support for raw FASTQ reads

---

## License

MIT
