# Equipo 5 Green · IFCD107 — ¿Hoja sana o enferma, y cuándo no fiarnos del modelo?

Curso IFCD107 Especialista en Inteligencia Artificial · Cliente: TurisData Canarias · Brief 2 «Salud de cultivos» (hojas de papa / patata).

Proyecto basado en el conjunto público *PlantVillage-Dataset* (https://github.com/spMohanty/PlantVillage-Dataset): distinguir hoja sana de enferma y activar un aviso de **«no fiarse / revisar»** ante incertidumbre o límites de dominio.

## Equipo

| Persona | Usuario de GitHub | Rol en el sprint actual |
|---|---|---|
| Anzhela | arabadzhyanzhela-collab | *(por confirmar por el equipo)* |
| Andrii | andriicepia-crypto | *(por confirmar por el equipo)* |
| Cristina | cristinamercury | *(por confirmar por el equipo)* |
| Fran | JFC2025 | *(por confirmar por el equipo)* |
| Miguel | mafg2681 | *(por confirmar por el equipo)* |

> Los roles aparecen con versiones distintas en la ficha, el backlog y los riesgos. El equipo debe fijar una sola y rellenar esta tabla (la rotación está en `sprint-14/backlog_y_sprints.md`).

## Cómo está organizado

- `sprint-NN/`: el entregable de cada sprint (cada carpeta, con su README o sus ficheros).
- `sprint-14/`: `ficha_proyecto.md`, `plan_datos_licencias.md`, `backlog_y_sprints.md`, `riesgos_eticos.md`, `01_eda.ipynb`, `02_baseline.ipynb`, `descargar_datos.py`, `02b_fotos_reales.ipynb` y las autoevaluaciones.
- `sprint-14/test_real/`: fotos propias y `fuentes.csv` (pendiente de rellenar con fotos propias y con licencia clara).
- `sprint-15/`: `03_modelos.ipynb`, `registro.csv`, `justificacion_candidato.md`, `modelo_candidato.joblib`, `metadatos.json`, `explicacion_modelo.png`.
- `data/`, `docs/`, `notebooks/`, `src/`: carpetas compartidas (la memoria técnica irá en `docs/` en el S16).

## Cómo reproducirlo

1. Clonar el repositorio y situarse en la raíz.
2. Instalar dependencias: `pip install -r requirements.txt`.
3. Descargar las carpetas de patata de PlantVillage: `python sprint-14/descargar_datos.py`.
4. Ejecutar `sprint-14/01_eda.ipynb` de arriba abajo (`SEMILLA = 42`): genera el inventario y revisa calidad y fugas.
5. Ejecutar `sprint-14/02_baseline.ipynb` de arriba abajo, con partición 70/15/15 agrupada por hoja.
6. Ejecutar `sprint-15/03_modelos.ipynb` de arriba abajo con el inventario de `sprint-14/`.

Versiones registradas: Python 3.13, numpy 2.4.6, pandas 2.2.3, scikit-learn 1.6.1.

## Estado por sprint

| Sprint | Entregable | Estado |
|---|---|---|
| 14 | Ficha, plan de datos, EDA, baseline, backlog y riesgos | Entregado, con correcciones pendientes |
| 15 | Comparación de modelos, registro y candidato | Entregado, con correcciones pendientes |
| 16 | Evaluación, demostrador, model card y memoria técnica | En curso (congelación 10/12, 14:30) |
| 17 | Presentación y defensa | Pendiente |

## Datos y licencia

PlantVillage-Dataset (Hughes y Salathé; Mohanty et al., 2016). La licencia exacta debe comprobarse en la fuente original y quedar anotada igual en `ficha_proyecto.md` y `plan_datos_licencias.md` (hoy no coinciden). No se suben imágenes crudas ni datos personales.

## Uso de IA

Se ha utilizado asistencia de IA para redactar borradores, estructurar documentación y apoyar en código, revisando las salidas a mano. El detalle de qué se pidió, qué se comprobó y qué se cambió debe completarse por sprint.

## Reglas del equipo

- Todos hacemos *commits*: tiene que aparecer cada integrante en el historial.
- Cada fichero tiene una persona responsable; se edita, no se borra y se vuelve a subir.
- **Nunca** subimos claves, contraseñas ni datos personales.
