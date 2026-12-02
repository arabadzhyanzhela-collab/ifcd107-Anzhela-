# Autoevaluación y coevaluación · Sprint 15 · Anzhela

- **Equipo:** 5 Green · **Miembro:** Anzhela · **Proyecto:** Salud de cultivos («Detección de Hojas Enfermas en Cultivos de Papas»)

## 1. Autoevaluación
| Criterio | Mi puntuación (1–4) | Por qué | Qué haría para subir un punto |
|---|---|---|---|
| Corrección técnica | 4 | Ejecuté la verificación de réplica exacta del modelo `RandomForest` de Francis (`n_estimators=200`, `min_samples_leaf=5`), confirmando el mismo valor al cuarto decimal (`0.8320 ± 0.0193`) y detectando la fila duplicada esperada en la auditoría de `registro.csv`. | Añadir una aserción automática (`assert`) que verifique la igualdad entre experimentos replicados. |
| Reproducibilidad | 4 | Verifiqué la huella MD5 del dataset (`dd7ab1f3`), las versiones del entorno (`Python 3.13.18`, `scikit-learn 1.6.1`), el flujo limpio de celdas y la estructura de entrega (`README.md` y `justificacion_candidato.md`). | Incorporar un script o celda de cierre que limpie registros temporales antes de subir a GitHub. |
| Análisis y comunicación al cliente | 4 | Organicé los entregables escritos en lenguaje claro para explicar al equipo y al cliente por qué la reproducibilidad científica garantiza confianza en el modelo seleccionado (`RandomForest_prof6`). | Preparar una diapositiva resumen con los 3 hitos del Sprint 15 para la defensa del proyecto. |
| IA responsable | 4 | Comprobé que no hubiera valores nulos en `registro.csv`, que el modelo con fuga (`LogisticaConFuga`) quedara excluido de la selección y que el uso de IA estuviera declarado. | Verificar que ningún archivo auxiliar temporal o enlace de Drive privado quede expuesto en el repositorio. |

- **Lo que más me costó fue** comprobar la limpieza del registro cuando mi experimento era precisamente una réplica intencionada, **porque** `duplicated(subset=["modelo", "hiperparametros"])` marcaba `1` fila repetida que había que distinguir de un error de ejecución.
- **He usado IA para** dar formato final al `README.md`, a `justificacion_candidato.md` y a las hojas de autoevaluación, **y lo que he comprobado a mano es** que los resultados de Francis y mi réplica son idénticos (`0.8320 ± 0.0193`) y que no falta ningún archivo en la entrega.

## 2. Coevaluación
- **Trabajo revisado:** entrega del Sprint 15 del equipo 5 Green · **Revisado por:** Anzhela
- **Entregables revisados:** `README.md` (✔), `justificacion_candidato.md` (✔), auditoría de nulos y duplicados en `registro.csv` (✔) y autoevaluaciones individuales (✔).
- **Lo que está muy bien:** la cohesión del equipo: cada compañero ejecutó un bloque distinto del cuaderno y todos los resultados quedaron trazados con fecha, semilla y métricas.
- **Lo que yo cambiaría, y por qué:** añadir una nota explícita en la celda de inspección indicando que la fila duplicada detectada corresponde a mi réplica de verificación de reproducibilidad.