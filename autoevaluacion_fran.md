# Autoevaluación y coevaluación · Sprint 15 · Francis

- **Equipo:** 5 Green · **Miembro:** Francis · **Proyecto:** Salud de cultivos («Detección de Hojas Enfermas en Cultivos de Papas»)

## 1. Autoevaluación
| Criterio | Nivel (1–4) | Evidencia concreta y qué falta para el 4 |
|---|---|---|
| Corrección técnica | 3 | Configuré y evalué `RandomForest` (`n_estimators=200`, `min_samples_leaf=5`) en 5-Fold CV subiendo de `0.796` a `0.832 ± 0.019` de AUC; no llegué a probar barridos sistemáticos de `max_features` ni pesos de clase. |
| Reproducibilidad | 4 | Ejecuté con `SEMILLA = 42`, huella MD5 `dd7ab1f3` y registro en `registro.csv`, logrando réplica exacta (`0.832 ± 0.019`) en la ejecución de Anzhela. |
| Análisis y comunicación al cliente | 3 | Expliqué el efecto de `min_samples_leaf=5` para reducir ruido, pero aún falta traducir la matriz de confusión final (`AUC = 0.8150` en test) a impacto práctico en campo/cosecha. |
| IA responsable | 3 | Verifiqué la exclusión de identificadores (`archivo`, `subcarpeta`, `clave_hoja`) y revisé la fuga simulada (`quimico_revelador`, `AUC = 0.965`), sin auditar aún posibles sesgos por subgrupo de hoja o iluminación. |

- **Qué he hecho:** configuración y evaluación de `RandomForest` (`n_estimators=200`, `min_samples_leaf=5`), registro en `registro.csv` y base para la exploración de profundidades.
- **Qué me ha costado y cómo lo resolví:** equilibrar `min_samples_leaf=5` sin perder sensibilidad ante manchas pequeñas; lo contrasté comparando las métricas de CV frente al modelo base.
- **Qué haré distinto en el próximo sprint:** limpiar los registros de prueba (`"Tu_Nombre"`) y documentar el impacto en errores de campo antes del cierre.

## 2. Coevaluación
- **Trabajo revisado:** entrega del Sprint 15 del equipo 5 Green · **Revisado por:** Francis
- **Evidencia revisada:** cuaderno del Sprint 15, `registro.csv`, `justificacion_candidato.md` y hojas individuales.
- **Lo que está muy bien:** que la experimentación con profundidades (`RandomForest_prof6`, `AUC = 0.8428 ± 0.0141`) partió de la configuración base y mantuvo `X_test` reservado hasta el final.
- **Qué cambiaría:** revisar y limpiar las filas de ejemplo o duplicadas en `registro.csv` antes de dar por cerrada la entrega.