# Autoevaluación y coevaluación · Sprint 15 · Cristina

- **Equipo:** 5 Green · **Miembro:** Cristina · **Proyecto:** Salud de cultivos («Detección de Hojas Enfermas en Cultivos de Papas»)

## 1. Autoevaluación
| Criterio | Mi puntuación (1–4) | Por qué | Qué haría para subir un punto |
|---|---|---|---|
| Corrección técnica | 4 | Implementé y evalué la red neuronal `MLPClassifier` con arquitectura `(32, 16)` y `early_stopping=True` (`AUC = 0.5406 ± 0.0327`), diagnosticando por qué las redes densas rinden peor que los árboles en datos tabulares pequeños. | Probar una arquitectura más simple `(16,)` sin `early_stopping` interno o con `alpha` más alto. |
| Reproducibilidad | 4 | Ejecuté mi experimento dentro del `Pipeline` común (`StandardScaler` + `OneHotEncoder`) con `SEMILLA = 42`, evitando cualquier fuga en el escalado requerido por la red neuronal. | Registrar el número real de épocas ejecutadas antes de activarse la parada temprana. |
| Análisis y comunicación al cliente | 4 | Expliqué con claridad en la comparativa por qué descartamos la red neuronal (`0.541`) frente a los ensambles de árboles (`0.843`), demostrando que más complejidad no siempre implica mejor resultado. | Acompañar la explicación con una curva de aprendizaje que ilustre la falta de convergencia. |
| IA responsable | 4 | Lideré la revisión de las 5 preguntas de comprobación de fugas y analicé cómo la columna trampa `quimico_revelador` inflaba artificialmente el AUC a `0.965`. | Revisar los falsos negativos de la matriz de confusión en test para evaluar el impacto de no detectar una plaga a tiempo. |

- **Lo que más me costó fue** entender por qué `MLPClassifier` obtenía apenas `0.541` de AUC teniendo las variables escaladas, **porque** `early_stopping=True` reserva un porcentaje adicional para validación interna sobre un dataset ya reducido (1.721 filas).
- **He usado IA para** revisar la sintaxis de `MLPClassifier` y estructurar las respuestas de comprobación de fugas, **y lo que he comprobado a mano es** que el escalado ocurre exclusivamente dentro de `crear_pipeline` en cada *fold*.

## 2. Coevaluación
- **Trabajo revisado:** entrega del Sprint 15 del equipo 5 Green · **Revisado por:** Cristina
- **Entregables revisados:** comprobación de fugas en Paso 3 (✔), simulación `LogisticaConFuga` (✔), comparativa de modelos (✔) y matriz de confusión (✔).
- **Lo que está muy bien:** que no ocultamos el bajo rendimiento de la red neuronal en `registro.csv`, documentándolo como evidencia empírica para justificar el modelo ganador.
- **Lo que yo cambiaría, y por qué:** añadir el desglose numérico exacto de verdaderos/falsos positivos y negativos junto al gráfico de la matriz de confusión en el markdown.