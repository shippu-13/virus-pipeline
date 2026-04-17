// ------------------------------------------------------------
// Read project-specific input locations.
//
// Expected structure inside a project directory:
// - samplesheet.csv
// - refs.csv
// - data/contigs/*.fasta
// - data/refs/*.fasta
// ------------------------------------------------------------

process PREPARE_PROJECT_INPUTS {
    tag "prepare_inputs"

    input:
    val project_dir

    output:
    path 'contigs.list', emit: contigs
    path 'refs.list', emit: refs
    path 'refs.csv', emit: refs_csv

    script:
    """
    ls ${project_dir}/data/contigs/*.fasta > contigs.list
    ls ${project_dir}/data/refs/*.fasta > refs.list
    cp ${project_dir}/refs.csv refs.csv
    """
}
