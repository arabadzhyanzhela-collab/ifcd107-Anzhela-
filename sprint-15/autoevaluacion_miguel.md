# Autoevaluación y coevaluación · Sprint 15 · Miguel

- **Equipo:** 5 Green · **Miembro:** Miguel · **Proyecto:** Salud de cultivos («Detección de Hojas Enfermas en Cultivos de Papas»)

## 1. Autoevaluación
| Criterio | Mi puntuación (1–4) | Por qué | Qué haría para subir un punto |
|---|---|---|---|
| Corrección técnica | 4 | Ejecuté y evalué el modelo `HistGradientBoosting` por defecto en 5-Fold CV (`AUC = 0.8143 ± 0.0362`) y analicé su solapamiento frente al ganador usando la regla de desviaciones estándar. | Ajustar `learning_rate` y `max_leaf_nodes` para reducir su desviación típica (`± 0.0362`). |
| Reproducibilidad | 4 | Coordiné la integración de todos los experimentos del equipo en un único flujo con `SEMILLA = 42` y verifiqué la generación de `justificacion_candidato.md`. | Automatizar la eliminación de filas duplicadas de prueba en `registro.csv` antes de exportar. |
| Análisis y comunicación al cliente | 4 | Consolidé la tabla comparativa de modelos y la justificación de por qué elegir `RandomForest_prof6` (`AUC = 0.843 ± 0.014` en CV y `0.8150` en test) por estabilidad y menor riesgo de sobreajuste. | Incluir recomendaciones operativas sobre qué umbral usar cuando el agricultor prefiera evitar falsos negativos. |
| IA responsable | 4 | Documenté la auditoría de las 5 preguntas contra fugas de datos y la demostración controlada con `LogisticaConFuga` (`AUC = 0.965`) para validar el sistema de alerta. | Añadir una sección de límites del modelo ante fotografías borrosas o fuera de distribución. |

- **Lo que más me costó fue** decidir entre `HistGradientBoosting` (más rápido, `1.81 s`) y `RandomForest_prof6` (`3.64 s`), **porque** sus intervalos solapaban; lo resolví priorizando la menor varianza (`0.0141` vs `0.0362`) y el control del sobreajuste.
- **He usado IA para** redactar la plantilla de `justificacion_candidato.md` y organizar el `README.md`, **y lo que he comprobado a mano es** que todas las métricas (`0.8428`, `0.8143`, `0.8150`) coinciden con las salidas reales del cuaderno.

## 2. Coevaluación
- **Trabajo revisado:** entrega del Sprint 15 del equipo 5 Green · **Revisado por:** Miguel
- **Entregables revisados:** `README.md` (✔), `justificacion_candidato.md` (✔), `registro.csv` (✔) y celdas de experimentos del cuaderno (✔).
- **Lo que está muy bien:** la disciplina científica del equipo al mantener `X_test` cerrado hasta el Paso 9 y validar la reproducibilidad mediante réplica cruzada.
- **Lo que yo cambiaría, y por qué:** unificar el texto introductorio del Paso 9 (que mencionaba `HistGradientBoosting`) con el código real que evalúa `RandomForest_prof6` en test.