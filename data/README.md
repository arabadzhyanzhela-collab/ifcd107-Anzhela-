# Datos

Solo datos con licencia y **sin datos personales**.

| Fichero | Qué es | Quién lo genera |
|---|---|---|
| `inventario_papas_pv.csv` | Una fila por foto de hoja de papa de PlantVillage (2.152): clase, hoja a la que pertenece y medidas de color de la foto, de la hoja y del fondo | `sprint-14/01_eda.ipynb` |
| `particion_hojas.csv` | Una fila por hoja (536): en qué trozo está (0 a 6) y si es de entrenamiento, validación o test | `sprint-14/01_eda.ipynb`, la primera vez. Después **no se vuelve a generar**: se lee |
| `PlantVillage-Dataset/` | Las fotos descargadas. **No se suben** (están en `.gitignore`) | `python sprint-14/descargar_datos.py` |

El significado de cada columna está en `sprint-14/plan_datos_licencias.md` (apartado 2).

**No borréis `particion_hojas.csv`.** Con la misma semilla, scikit-learn reparte las hojas distinto de una versión a otra. Ese fichero es lo que garantiza que todo el equipo compara los modelos con las mismas hojas y que el test es siempre el mismo.

## Fuente y licencia
Las dos tablas salen de las fotos de *PlantVillage-Dataset* (https://github.com/spMohanty/PlantVillage-Dataset, versión `7f7ecc7`), de Mohanty, Hughes y Salathé (2016), *Using Deep Learning for Image-Based Plant Disease Detection*, Frontiers in Plant Science, 7:1419. La fuente declara la licencia **CC BY-SA 3.0**, y estas tablas se comparten con esa misma licencia: https://creativecommons.org/licenses/by-sa/3.0/
