# Equipo 5 Green · IFCD107 — ¿Hoja sana o enferma, y cuándo no fiarnos del modelo?

Proyecto del brief **Salud de cultivos (hojas de papa / patata)** basado en el conjunto público *PlantVillage-Dataset* (`https://github.com/spMohanty/PlantVillage-Dataset.git`), con enfoque en la detección de hoja sana vs. enferma y en activar un aviso de **«no fiarse / revisar»** ante incertidumbre o limitaciones de dominio.

## Equipo y roles (Sprint 14)
- **Scrum Master:** Anzhela
- **Responsable técnico:** Cristina
- **Responsable de datos:** Andri
- **Responsable de IA responsable:** Miguel
- **Documentación y entrega:** Fran

## Cómo reproducirlo en 5 pasos
1. Clonar este repositorio del equipo (`5-Green`) y situarse en la raíz del proyecto.
2. Instalar dependencias: `pip install -r requirements.txt`.
3. Descargar las carpetas de patata de *PlantVillage-Dataset*: `python sprint-14/descargar_datos.py` (o ejecutar la celda inicial de `sprint-14/01_eda.ipynb`).
4. Ejecutar `sprint-14/01_eda.ipynb` de arriba abajo (`SEMILLA = 42`) para generar `datos/inventario_papas_pv.csv` con escala `[0, 1]` y revisar calidad, fondo y fugas.
5. Ejecutar `sprint-14/02_baseline.ipynb` de arriba abajo (`SEMILLA = 42`) con partición `70 / 15 / 15` agrupada por hoja (`GroupShuffleSplit`) y regla de fiabilidad.

## Estado actual (Sprint 14)
- **Hecho:** descarga selectiva de las **2.152 imágenes** de patata (1.000 *Early_blight*, 1.000 *Late_blight*, 152 *healthy*; **92,9 % enfermas**, **536 hojas distintas**), EDA con escala `[0, 1]`, baseline con fotos reales y partición por hoja (`Dummy F1_macro = 0,482`), ficha unificada (`F1_macro ≥ 0,80`), plan de datos/licencias (`CC BY-SA 3.0` según `README_HF.md`), registro de riesgos éticos, backlog y las 5 autoevaluaciones en `sprint-14/`.
- **Pendiente para S15–S17:** entrenamiento y comparación de ≥ 3 modelos y mapa de calor `explicacion_modelo.png` (S15), evaluación final en test una sola vez, prueba fuera de PlantVillage, demostrador y memoria técnica (S16), y defensa final (S17).

## Uso de IA
Se ha utilizado asistencia de IA para redactar borradores, estructurar documentación y apoyar en código, revisando y verificando manualmente todas las salidas, cifras, escalas, licencias y decisiones del equipo.