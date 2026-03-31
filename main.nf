#!/usr/bin/env nextflow

nextflow.enable.dsl=2

// Parámetros de entrada
// He puesto la ruta que encontramos en el servidor por defecto
params.sam = "/data/classes/csic_bioinf01/users/andrese/dia9/nf/2-Align/WT.sam"
params.outdir = "results"

process analyze_sam {
    // Esto copiará el resultado final a tu carpeta 'results'
    publishDir params.outdir, mode: 'copy'

    input:
    path sam_file

    output:
    path "stats.txt"

    script:
    """
    # --project ${projectDir} le dice a uv que use el entorno de tu carpeta proyecto-sam
    # donde acabas de hacer el 'uv add typer rich'
    uv run --project ${projectDir} main.py ${sam_file} > stats.txt
    """
}

workflow {
    // Creamos el canal y verificamos que el archivo existe de verdad
    sam_ch = Channel.fromPath(params.sam, checkIfExists: true)

    // Ejecutamos el proceso
    analyze_sam(sam_ch)
}

