#!/usr/bin/env python3
"""Descarga las hojas de papa de PlantVillage y comprueba que son las del plan de datos.

Fuente:   https://github.com/spMohanty/PlantVillage-Dataset
          Mohanty, Hughes y Salathé (2016), Frontiers in Plant Science 7:1419.
Licencia: CC BY-SA 3.0 (campo `license: cc-by-sa-3.0` del fichero README_HF.md de la fuente,
          leído el 04/12/2026 en la versión fijada abajo). Obliga a citar a los autores y a
          compartir con la misma licencia lo que se redistribuya.
Uso, desde la raíz del repositorio:   python sprint-14/descargar_datos.py     (1-3 minutos la primera vez)

Descarga solo lo que usa el proyecto (no el conjunto completo, que tiene más de 54.000 fotos de 14 cultivos):
  - raw/color/Potato___*       las 2.152 fotos de hojas de papa
  - raw/segmented/Potato___*   las mismas fotos con el fondo en negro (sirven para separar hoja y fondo)
  - leaf-map.json              qué fotos son de la misma hoja
  - README_HF.md               donde la fuente declara la licencia
Todo queda en data/PlantVillage-Dataset, que está en .gitignore: las fotos no se suben a GitHub.
"""
import hashlib
import subprocess
import sys
from pathlib import Path

REPO_URL = "https://github.com/spMohanty/PlantVillage-Dataset.git"
VERSION = "7f7ecc7e1eaca78107e3affe7cb5abd9427e139a"      # commit de la fuente con el que se hizo el proyecto
DESTINO = Path(__file__).resolve().parent.parent / "data" / "PlantVillage-Dataset"
CLASES = {                              # carpeta de la clase: imágenes esperadas
    "Potato___healthy": 152,
    "Potato___Early_blight": 1000,
    "Potato___Late_blight": 1000,
}
LICENCIA = "cc-by-sa-3.0"
# SHA-256 de la lista «clase/archivo md5» de cada carpeta (la escribe este script la primera vez)
HUELLAS = {
    "color": "e4978e2438a1afdf7cc54f5b079c2a3ad4b3397dc6e93b8da1d9dce60c6362ed",
    "segmented": "6a33feca1d7b15a59ed8eb0ba4a1585d391a523e877001e23fc3295cf8fd41f6",
}


def git(*orden):
    subprocess.run(("git", "-C", str(DESTINO)) + orden, check=True)


def descargar():
    if not (DESTINO / ".git").exists():
        DESTINO.mkdir(parents=True, exist_ok=True)
        print("Descargando de", REPO_URL)
        git("init", "-q")
        git("remote", "add", "origin", REPO_URL)
    rutas = ["/leaf-map.json", "/README_HF.md"]
    rutas += [f"/raw/{tipo}/{clase}/" for tipo in HUELLAS for clase in CLASES]
    git("sparse-checkout", "set", "--no-cone", *rutas)
    git("fetch", "-q", "--depth", "1", "--filter=blob:none", "origin", VERSION)
    git("checkout", "-q", "FETCH_HEAD")


def comprobar():
    licencia = [linea for linea in (DESTINO / "README_HF.md").read_text(encoding="utf-8").splitlines() if linea.startswith("license:")]
    print("Licencia declarada por la fuente:", licencia)
    if licencia != [f"license: {LICENCIA}"]:
        sys.exit("La licencia de la fuente ya no es la del plan de datos: revisadla antes de seguir.")
    for tipo, esperada in HUELLAS.items():
        lineas = []
        for clase, esperadas in CLASES.items():
            archivos = sorted(p for p in (DESTINO / "raw" / tipo / clase).glob("*") if p.suffix.lower() in (".jpg", ".jpeg", ".png"))
            print(f"{tipo}/{clase}: {len(archivos)} imágenes (esperadas {esperadas})")
            if len(archivos) != esperadas:
                sys.exit(f"Faltan o sobran imágenes en {tipo}/{clase}. Los datos no son los del plan de datos.")
            lineas += [f"{clase}/{p.name} {hashlib.md5(p.read_bytes()).hexdigest()}" for p in archivos]
        huella = hashlib.sha256("\n".join(lineas).encode()).hexdigest()
        print(f"{tipo}: {len(lineas)} imágenes · huella {huella}")
        if not esperada:
            sys.exit(f"Primera ejecución: copiad esa huella en HUELLAS['{tipo}'] y volved a ejecutar.")
        if huella != esperada:
            sys.exit(f"El contenido de raw/{tipo} no coincide con el del plan de datos (la fuente ha cambiado).")
    print("Datos correctos en", DESTINO)


if __name__ == "__main__":
    descargar()
    comprobar()
