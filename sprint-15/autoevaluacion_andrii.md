# Autoevaluación y coevaluación · Sprint 15 · Andrii

- **Equipo:** 5 Green · **Miembro:** Andrii · **Proyecto:** Salud de cultivos («Detección de Hojas Enfermas en Cultivos de Papas»)

## 1. Autoevaluación
| Criterio | Nivel (1–4) | Evidencia concreta y qué falta para el 4 |
|---|---|---|
| Corrección técnica | 4 | Evalué `max_depth` en `3`, `6` y `10` sobre `RandomForest` en 5-Fold CV, identificando `RandomForest_prof6` (`AUC = 0.8428 ± 0.0141`) por encima de `prof3` (`0.8322`) y `prof10` (`0.8358`). |
| Reproducibilidad | 3 | Registré las tres profundidades con `SEMILLA = 42` y la misma partición estratificada, aunque la tabla de inspección aún muestra filas iniciales de ejemplo (`"Tu_Nombre"`) y duplicados sin filtrar. |
| Análisis y comunicación al cliente | 4 | Construí la comparativa visual con barras de error mostrando cómo `max_depth=6` equilibra sesgo y varianza (`± 0.0141`) y se mantiene sólido en test (`AUC = 0.8150`). |
| IA responsable | 3 | Mantuve `X_test` sin consultar durante toda la búsqueda de profundidad y la selección del candidato, faltando añadir el coste computacional (`3.64 s`) como criterio explícito de eficiencia. |

- **Qué he hecho:** búsqueda de profundidad (`max_depth=3, 6, 10`), selección de `RandomForest_prof6`, gráfico con barras de error y validación final en test.
- **Qué me ha costado y cómo lo resolví:** explicar el ligero descenso al pasar de `max_depth=6` (`0.8428`) a `max_depth=10` (`0.8358`); lo atribuí a mayor especialización/sobreajuste en los *folds* de entrenamiento.
- **Qué haré distinto en el próximo sprint:** filtrar registros de prueba y comprobar que `registro.csv` no contenga entradas residuales antes de entregar.

## 2. Coevaluación
- **Trabajo revisado:** entrega del Sprint 15 del equipo 5 Green · **Revisado por:** Andrii
- **Evidencia revisada:** experimentos de `max_depth`, gráfico con barras de error, `justificacion_candidato.md` y evaluación en test.
- **Lo que está muy bien:** que todas las variantes se evaluaron con la misma función `experimento`, `StratifiedKFold(n_splits=5)` y `roc_auc`.
- **Qué cambiaría:** depurar las filas con `"Tu_Nombre"` del resumen final de participaciones en `registro.csv`.