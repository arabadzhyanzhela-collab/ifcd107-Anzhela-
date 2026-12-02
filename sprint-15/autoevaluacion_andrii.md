# Autoevaluación y coevaluación · Sprint 15 · Andrii

- **Equipo:** 5 Green · **Miembro:** Andrii · **Proyecto:** Salud de cultivos («Detección de Hojas Enfermas en Cultivos de Papas»)

## 1. Autoevaluación
| Criterio | Mi puntuación (1–4) | Por qué | Qué haría para subir un punto |
|---|---|---|---|
| Corrección técnica | 4 | Realicé la búsqueda de hiperparámetros de profundidad máxima (`max_depth` en `3`, `6` y `10`) sobre `RandomForest`, logrando el mejor modelo del equipo con `RandomForest_prof6` (`AUC = 0.8428 ± 0.0141`) frente a `prof3` (`0.8322`) y `prof10` (`0.8358`). | Explorar valores intermedios (`max_depth` en `5`, `6`, `7`, `8`) y `min_samples_split`. |
| Reproducibilidad | 4 | Registré las tres variantes (`RandomForest_prof3`, `RandomForest_prof6`, `RandomForest_prof10`) de forma sistemática en `registro.csv` con `SEMILLA = 42` y la misma partición estratificada. | Exportar una tabla resumen automática de hiperparámetros desde `registro.csv`. |
| Análisis y comunicación al cliente | 4 | Mostré gráficamente con barras de error cómo `max_depth=6` alcanza el punto óptimo entre subajuste (`prof3`) y sobreajuste (`prof10`), ofreciendo la menor desviación estándar (`± 0.0141`). | Añadir un gráfico específico de AUC frente a `max_depth` para visualizar la curva de sesgo-varianza. |
| IA responsable | 4 | Validé toda la optimización mirando únicamente la validación cruzada sin consultar el conjunto de test (`X_test`), garantizando una evaluación honesta (`AUC = 0.8150` en test). | Documentar el consumo de tiempo de cómputo (`3.64 s`) como criterio de eficiencia energética. |

- **Lo que más me costó fue** interpretar por qué `max_depth=10` bajaba ligeramente (`0.8358`) respecto a `max_depth=6` (`0.8428`), **porque** al permitir árboles más profundos el modelo empieza a memorizar particularidades del conjunto de entrenamiento.
- **He usado IA para** escribir el bucle de experimentación de profundidades y el gráfico horizontal con `xerr` en Matplotlib, **y lo que he comprobado a mano es** que `parecen_iguales` y `idxmax()` seleccionan correctamente `RandomForest_prof6`.

## 2. Coevaluación
- **Trabajo revisado:** entrega del Sprint 15 del equipo 5 Green · **Revisado por:** Andrii
- **Entregables revisados:** experimentos de hiperparámetros (✔), gráfico comparativo con barras de error (✔), `justificacion_candidato.md` (✔) y evaluación final en test (✔).
- **Lo que está muy bien:** la claridad del pipeline modulado (`crear_pipeline` y `experimento`), que permitió comparar 11 ejecuciones legítimas bajo exactamente las mismas condiciones.
- **Lo que yo cambiaría, y por qué:** filtrar las filas iniciales de demostración (`Tu_Nombre`) antes de calcular el conteo de experimentos por compañero en la inspección final.