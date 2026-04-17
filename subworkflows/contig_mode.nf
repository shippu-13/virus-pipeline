// ------------------------------------------------------------
// subworkflows/contig_mode.nf
//
// This subworkflow describes the current end-to-end logic for
// contig-based viral grouping and alignment.
// ------------------------------------------------------------

include { PREPARE_PROJECT_INPUTS } from '../modules/prepare_project_inputs'
include { CONCAT_FASTAS as CONCAT_CONTIGS } from '../modules/concat_fastas'
include { CONCAT_FASTAS as CONCAT_REFS } from '../modules/concat_fastas'
include { BLAST_REFS } from '../modules/blast_refs'
include { ASSIGN_TARGETS } from '../modules/assign_targets'
include { SPLIT_TARGETS } from '../modules/split_targets'
include { ALIGN_TARGETS } from '../modules/align_targets'

workflow CONTIG_WORKFLOW {
    take:
    project_dir
    outdir

    main:
    prepared     = PREPARE_PROJECT_INPUTS(project_dir)
    all_contigs  = CONCAT_CONTIGS(prepared.contigs)
    all_refs     = CONCAT_REFS(prepared.refs)
    blast_hits   = BLAST_REFS(all_contigs, all_refs)
    assignments  = ASSIGN_TARGETS(blast_hits, prepared.refs_csv)
    grouped      = SPLIT_TARGETS(assignments, all_contigs, all_refs, prepared.refs_csv)
    aligned      = ALIGN_TARGETS(grouped)

    emit:
    aligned
}
