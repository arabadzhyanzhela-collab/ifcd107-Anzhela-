# Autoevaluación y coevaluación · Sprint 15 · Miguel

- **Equipo:** 5 Green · **Miembro:** Miguel · **Proyecto:** Salud de cultivos («Detección de Hojas Enfermas en Cultivos de Papas»)

## 1. Autoevaluación
| Criterio | Nivel (1–4) | Evidencia concreta y qué falta para el 4 |
|---|---|---|
| Corrección técnica | 3 | Evalué `HistGradientBoosting` en 5-Fold CV (`AUC = 0.8143 ± 0.0362`, `1.81 s`) y analicé el solapamiento de intervalos frente al ganador, pero no realicé ajuste de hiperparámetros (`learning_rate`, `max_leaf_nodes`) para reducir su dispersión. |
| Reproducibilidad | 4 | Coordiné la integración del flujo con `SEMILLA = 42`, comprobé la generación de `justificacion_candidato.md` y verifiqué la coherencia entre métricas de CV (`0.8428`) y test (`0.8150`). |
| Análisis y comunicación al cliente | 3 | Redacté la justificación de seleccionar `RandomForest_prof6` por menor varianza (`± 0.0141`) y estabilidad, aunque aún conviene detallar un umbral operativo claro según el coste de falsos negativos. |
| IA responsable | 4 | Documenté el control antifugas de 5 preguntas, la prueba con `LogisticaConFuga` (`AUC = 0.965`) y la evaluación única en `X_test` solo tras cerrar la selección del modelo. |

- **Qué he hecho:** ejecución de `HistGradientBoosting`, revisión del solapamiento de intervalos, consolidación de `justificacion_candidato.md` y coordinación de la entrega.
- **Qué me ha costado y cómo lo resolví:** decidir entre la rapidez de `HistGradientBoosting` (`1.81 s`) y la mayor estabilidad de `RandomForest_prof6` (`± 0.0141`); prioricé menor dispersión y menor riesgo de sobreajuste.
- **Qué haré distinto en el próximo sprint:** alinear todos los textos descriptivos del cuaderno con el modelo final elegido y depurar duplicados de prueba en `registro.csv`.

## 2. Coevaluación
- **Trabajo revisado:** entrega del Sprint 15 del equipo 5 Green · **Revisado por:** Miguel
- **Evidencia revisada:** `README.md`, `justificacion_candidato.md`, `registro.csv` y celdas de comparación y test.
- **Lo que está muy bien:** la disciplina al no tocar el conjunto de test hasta el Paso 9 y contrastar los resultados con `RandomForest_prof6` (`AUC = 0.8150` en test).
- **Qué cambiaría:** revisar que el texto introductorio de la evaluación en test no cite otro modelo distinto al evaluado en la celda.