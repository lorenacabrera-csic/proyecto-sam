#!/bin/bash -ue
# --project /data/classes/csic_bioinf01/users/bcbinf_cabreral/proyecto-sam le dice a uv que use el entorno de tu carpeta proyecto-sam
# donde acabas de hacer el 'uv add typer rich'
uv run --project /data/classes/csic_bioinf01/users/bcbinf_cabreral/proyecto-sam main.py WT.sam > stats.txt
