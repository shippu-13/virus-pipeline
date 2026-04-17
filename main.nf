// ------------------------------------------------------------
// main.nf
// Main workflow entry point.
//
// The workflow is intentionally simple right now:
// - only contig mode is implemented
// - the structure already supports extension later
// ------------------------------------------------------------

nextflow.enable.dsl=2

include { CONTIG_WORKFLOW } from './subworkflows/contig_mode'

params.mode        = params.mode ?: 'contig'
params.project_dir = params.project_dir ?: 'projects/orthoreovirus'
params.outdir      = params.outdir ?: 'results'

workflow {
    if (params.mode == 'contig') {
        CONTIG_WORKFLOW(params.project_dir, params.outdir)
    }
    else {
        error "Unsupported mode: ${params.mode}. Currently implemented: contig"
    }
}
