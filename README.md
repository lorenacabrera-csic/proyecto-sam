# Analizador de Calidad SAM (MAPQ 60)

## Descripción
Este proyecto es una herramienta de análisis genómico diseñada para procesar archivos de alineamiento en formato **SAM**. El objetivo principal es filtrar y contar las lecturas que poseen una calidad de mapeo (**MAPQ**) de **60**, calculando su porcentaje respecto al total de lecturas alineadas.

Este flujo de trabajo sigue los principios **FAIR-EST**, garantizando la reproducibilidad mediante contenedores o entornos controlados [2].

## Requisitos
Para ejecutar este pipeline, el sistema debe tener instalado:
- **Nextflow**: Orquestador del flujo de trabajo [7].
- **uv**: Gestor de paquetes y entornos de Python [8].
- **Python 3.10+** y la librería `rich` [9].

## Instalación
1. Clona este repositorio:
   `git clone <tu_url_de_github>`
2. Sincroniza el entorno de Python:
   `uv sync`

## Uso
Para ejecutar el análisis sobre un fichero SAM, utiliza el siguiente comando desde la raíz del proyecto:

```bash
nextflow run main.nf --sam <ruta_al_archivo_fichero.sam>

