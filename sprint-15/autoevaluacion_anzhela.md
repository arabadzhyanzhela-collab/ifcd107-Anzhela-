# Autoevaluación y coevaluación · Sprint 15 · Anzhela

- **Equipo:** 5 Green · **Miembro:** Anzhela · **Proyecto:** Salud de cultivos («Detección de Hojas Enfermas en Cultivos de Papas»)

## 1. Autoevaluación
| Criterio | Nivel (1–4) | Evidencia concreta y qué falta para el 4 |
|---|---|---|
| Corrección técnica | 3 | Repliqué el `RandomForest` (`n_estimators=200`, `min_samples_leaf=5`) obteniendo `0.8320 ± 0.0193` y audité nulos y duplicados en `registro.csv`; no añadí pruebas automatizadas (`assert`) de consistencia entre corridas. |
| Reproducibilidad | 4 | Comprobé la huella MD5 (`dd7ab1f3`), las versiones del entorno, la ejecución de celdas con `SEMILLA = 42` y la réplica idéntica al cuarto decimal respecto a Francis (`0.8320 ± 0.0193`). |
| Análisis y comunicación al cliente | 3 | Organicé el `README.md` y la documentación del sprint para explicar el proceso y el resultado en test (`AUC = 0.8150`), quedando pendiente un resumen ejecutivo visual para la defensa. |
| IA responsable | 4 | Revisé la ausencia de valores nulos en `registro.csv`, la exclusión de `LogisticaConFuga` (`AUC = 0.965`) del candidato final y la declaración del uso de IA y sus comprobaciones manuales. |

- **Qué he hecho:** réplica de reproducibilidad del modelo de Francis, auditoría de nulos y duplicados en `registro.csv` y revisión documental del sprint.
- **Qué me ha costado y cómo lo resolví:** interpretar la marca de duplicado en `registro.csv` al ejecutar mi réplica; comprobé que correspondía a la repetición deliberada de la misma configuración para validar reproducibilidad.
- **Qué haré distinto en el próximo sprint:** añadir `assert` de verificación en las réplicas y dejar `registro.csv` libre de filas de prueba antes de subir.

## 2. Coevaluación
- **Trabajo revisado:** entrega del Sprint 15 del equipo 5 Green · **Revisado por:** Anzhela
- **Evidencia revisada:** `README.md`, auditoría de `registro.csv`, réplica de `RandomForest` y hojas individuales.
- **Lo que está muy bien:** que la réplica reprodujo exactamente el mismo AUC y desviación típica (`0.8320 ± 0.0193`), confirmando la estabilidad del flujo.
- **Qué cambiaría:** documentar explícitamente dentro de la celda de auditoría qué duplicados corresponden a réplicas intencionadas y cuáles a pruebas iniciales.