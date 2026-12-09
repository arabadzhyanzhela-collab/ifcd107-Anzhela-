# Autoevaluación y coevaluación · Sprint 16 · Miguel

- **Equipo:** 5 Green · **Miembro:** Miguel · **Proyecto:** Salud de cultivos («Detección de Hojas Enfermas en Cultivos de Patata»)

## 1. Autoevaluación
| Criterio | Nivel (1–4) | Evidencia concreta y qué falta para el 4 |
|---|---|---|
| Corrección técnica | 4 | Ejecuté la evaluación única en test con intervalo de confianza al 95 % (2.000 remuestreos bootstrap) y el análisis de errores por subgrupos de iluminación en `04_evaluacion_final_patatas.ipynb`. |
| Reproducibilidad | 4 | Mantuve `X_test` aislado durante la selección de mitigaciones y ajuste de umbral mediante `StratifiedGroupKFold(n_splits=5)` agrupado por `clave_hoja` con `SEMILLA = 42`. |
| Análisis y comunicación al cliente | 3 | Mostré en gráficos con título conclusivo cómo las fotos oscuras y el corte `0.50` afectaban a la detección de hojas sanas, aunque falta cuantificar el ahorro de tiempo en campo. |
| IA responsable | 4 | Ejecuté el experimento de 6 casos fuera de dominio (tomatera, vid, suelo volcánico, platanera, foto desenfocada y mano) demostrando que el modelo predice sin saber decir «no es patata». |

- **Qué he hecho:** evaluación final con intervalos de confianza, análisis por subgrupos de brillo, comparación de las 3 mitigaciones (`class_weight='balanced'`, umbral óptimo y abstención) y pruebas fuera de dominio.
- **Qué me ha costado y cómo lo resolví:** equilibrar la detección de hojas sanas (clase minoritaria, 152 fotos) sin disparar los falsos negativos en hojas enfermas; lo resolví ajustando `class_weight='balanced'` y el umbral exclusivamente en validación cruzada por hoja.
- **Qué haré distinto en el próximo sprint:** resumir la tabla de «antes vs. después» en una diapositiva visual muy directa para el tribunal del Sprint 17.

## 2. Coevaluación
- **Trabajo revisado:** entrega del Sprint 16 del equipo 5 Green · **Revisado por:** Miguel
- **Evidencia revisada:** `04_evaluacion_final_patatas.ipynb` (✔), `S16_01_demostrador_patatas.ipynb` (✔) y hojas individuales del equipo (✔).
- **Lo que está muy bien:** la coherencia metodológica entre la evaluación final (que guarda el modelo mitigado y sus metadatos) y el demostrador que los consume directamente.
- **Qué cambiaría:** guardar también la matriz de confusión antes/después como imagen en `docs/figuras/` para reutilizarla en la presentación final.