# Autoevaluación y coevaluación · Sprint 15 · Cristina

- **Equipo:** 5 Green · **Miembro:** Cristina · **Proyecto:** Salud de cultivos («Detección de Hojas Enfermas en Cultivos de Papas»)

## 1. Autoevaluación
| Criterio | Nivel (1–4) | Evidencia concreta y qué falta para el 4 |
|---|---|---|
| Corrección técnica | 3 | Probé `MLPClassifier` (`(32, 16)`, `early_stopping=True`) obteniendo `AUC = 0.5406 ± 0.0327` e identifiqué su bajo ajuste en datos tabulares de este tamaño; queda pendiente probar arquitecturas alternativas o curvas de pérdida. |
| Reproducibilidad | 4 | Integré el escalado (`StandardScaler`) y codificación dentro del `Pipeline` por *fold* con `SEMILLA = 42`, evitando fugas durante el preprocesamiento de la red neuronal. |
| Análisis y comunicación al cliente | 4 | Argumenté de forma clara por qué un modelo más complejo (`MLPClassifier`, `0.541`) no supera a `RandomForest_prof6` (`0.843`) y por qué descartarlo es una decisión técnica acertada. |
| IA responsable | 3 | Participé en la revisión antifugas y el análisis de `LogisticaConFuga` (`quimico_revelador`, `AUC = 0.965`), pero falta cuantificar por separado los falsos negativos en la matriz de confusión final. |

- **Qué he hecho:** experimento con `MLPClassifier`, comprobación del preprocesamiento sin fuga, revisión antifugas y análisis de la simulación con `quimico_revelador`.
- **Qué me ha costado y cómo lo resolví:** entender por qué la red neuronal rendía por debajo de los modelos de árboles; lo relacioné con la partición interna por `early_stopping=True` y el tamaño del dataset (`1.721` filas de entrenamiento).
- **Qué haré distinto en el próximo sprint:** acompañar siempre la evaluación final con el recuento explícito de falsos positivos y falsos negativos.

## 2. Coevaluación
- **Trabajo revisado:** entrega del Sprint 15 del equipo 5 Green · **Revisado por:** Cristina
- **Evidencia revisada:** comprobación antifugas, `LogisticaConFuga`, tabla comparativa y matriz de confusión.
- **Lo que está muy bien:** registrar también los modelos con bajo rendimiento (`MLPClassifier`) en vez de ocultar resultados negativos.
- **Qué cambiaría:** incluir los valores numéricos exactos de cada cuadrante de la matriz de confusión junto a su visualización.