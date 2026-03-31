#!/usr/bin/env python3
import typer
from rich.console import Console
from rich.table import Table

def analyze_sam(file_path: str):
    console = Console()
    total_alineadas = 0
    mapq_60 = 0

    try:
        with open(file_path, "r") as f:
            for line in f:
                # 1. Ignorar cabeceras (empiezan por @)
                if line.startswith("@"):
                    continue
                
                # 2. Contar como lectura alineada (todas las no cabecera)
                total_alineadas += 1
                
                fields = line.split("\t")
                
                # 3. Extraer MAPQ (Columna 5 -> Índice 4)
                if len(fields) > 4:
                    mapq = int(fields[4])
                    # 4. Contar si MAPQ es exactamente 60
                    if mapq == 60:
                        mapq_60 += 1
        
        # 5. Calcular porcentaje
        porcentaje = (mapq_60 / total_alineadas * 100) if total_alineadas > 0 else 0

        # 6. Imprimir resultados con Rich
        table = Table(title=f"Análisis SAM: {file_path.split('/')[-1]}")
        table.add_column("Descripción", style="cyan")
        table.add_column("Resultado", style="magenta")

        table.add_row("Total de lecturas alineadas", f"{total_alineadas}")
        table.add_row("Lecturas con MAPQ = 60", f"{mapq_60}")
        table.add_row("Porcentaje", f"{porcentaje:.1f}%")

        console.print(table)

    except Exception as e:
        console.print(f"[bold red]Error procesando el archivo:[/bold red] {e}")

def main(file_path: str = typer.Argument(..., help="Ruta al fichero SAM")):
    analyze_sam(file_path)

if __name__ == "__main__":
    typer.run(main)

