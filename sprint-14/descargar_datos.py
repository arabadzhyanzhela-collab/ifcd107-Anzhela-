#!/usr/bin/env python3
"""Descarga las hojas de patata de PlantVillage y comprueba que son las del plan de datos.

Fuente: https://github.com/spMohanty/PlantVillage-Dataset (carpeta raw/color) · Hughes y Salathé (2015).
Licencia: la del repositorio original (ver su README y LICENSE); citar a los autores. Pendiente de contrastar en el plan de datos.
Uso, desde la raíz del repositorio:   python sprint-14/descargar_datos.py     (unos minutos la primera vez)

Descarga solo las tres carpetas de patata (no el conjunto completo) en datos/PlantVillage-Dataset,
que es donde las busca 01_eda.ipynb. Esa carpeta no se sube a GitHub (añadidla a .gitignore).
"""
import hashlib
import subprocess
import sys
from pathlib import Path

REPO_URL = "https://github.com/spMohanty/PlantVillage-Dataset.git"
DESTINO = Path(__file__).resolve().parent.parent / "datos" / "PlantVillage-Dataset"
CLASES = {                              # carpeta de la clase: imágenes esperadas
    "Potato___healthy": 152,
    "Potato___Early_blight": 1000,
    "Potato___Late_blight": 1000,
}
HUELLA = "e4978e2438a1afdf7cc54f5b079c2a3ad4b3397dc6e93b8da1d9dce60c6362ed"                             # SHA-256 de la lista (clase/archivo/md5): se pega tras la primera ejecución


def ejecutar(*orden):
    subprocess.run(orden, check=True)


def descargar():
    if not (DESTINO / ".git").exists():
        DESTINO.parent.mkdir(parents=True, exist_ok=True)
        print("Descargando", REPO_URL)
        ejecutar("git", "clone", "--depth", "1", "--filter=blob:none", "--sparse", REPO_URL, str(DESTINO))
    ejecutar("git", "-C", str(DESTINO), "sparse-checkout", "set", *[f"raw/color/{c}" for c in CLASES])


def comprobar():
    lineas = []
    for clase, esperadas in CLASES.items():
        archivos = sorted(p for p in (DESTINO / "raw" / "color" / clase).glob("*") if p.suffix.lower() in (".jpg", ".jpeg", ".png"))
        print(f"{clase}: {len(archivos)} imágenes (esperadas {esperadas})")
        if len(archivos) != esperadas:
            sys.exit(f"Faltan o sobran imágenes en {clase}. Los datos no son los del plan de datos.")
        lineas += [f"{clase}/{p.name} {hashlib.md5(p.read_bytes()).hexdigest()}" for p in archivos]
    huella = hashlib.sha256("\n".join(lineas).encode()).hexdigest()
    print(f"Total {len(lineas)} imágenes · huella {huella}")
    if not HUELLA:
        sys.exit("Primera ejecución: copiad la huella de arriba en HUELLA y volved a ejecutar.")
    if huella != HUELLA:
        sys.exit("El contenido de las imágenes no coincide con el del plan de datos (la fuente ha cambiado).")
    print("Datos correctos en", DESTINO)


if __name__ == "__main__":
    descargar()
    comprobar()
