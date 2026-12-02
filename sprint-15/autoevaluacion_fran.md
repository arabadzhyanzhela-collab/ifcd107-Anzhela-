# Autoevaluación y coevaluación · Sprint 15 · Francis

- **Equipo:** 5 Green · **Miembro:** Francis · **Proyecto:** Salud de cultivos («Detección de Hojas Enfermas en Cultivos de Papas»)

## 1. Autoevaluación
| Criterio | Mi puntuación (1–4) | Por qué | Qué haría para subir un punto |
|---|---|---|---|
| Corrección técnica | 4 | Configuré y evalué el modelo `RandomForest` (`n_estimators=200`, `min_samples_leaf=5`) en validación cruzada de 5 particiones, subiendo el AUC desde `0.796` hasta `0.832 ± 0.019`. | Probar una búsqueda sistemática combinando `max_features` y pesos de clase. |
| Reproducibilidad | 4 | Ejecuté el experimento usando `SEMILLA = 42`, huella de datos `dd7ab1f3` y registro automático en `registro.csv`, permitiendo que Anzhela lo replicara con resultado idéntico (`0.832 ± 0.019`). | Guardar también los artefactos serializados del pipeline tras cada corrida. |
| Análisis y comunicación al cliente | 4 | Expliqué de forma sencilla cómo limitar el tamaño mínimo de hoja (`min_samples_leaf=5`) reduce el ruido y mejora la fiabilidad del diagnóstico en campo. | Traducir la matriz de confusión del test (`AUC = 0.8150`) a porcentaje de cosecha salvada. |
| IA responsable | 4 | Revisé que se eliminaran columnas reveladoras (`archivo`, `subcarpeta`, `clave_hoja`) y comprobé el efecto de la fuga simulada (`quimico_revelador`, `AUC = 0.965`). | Analizar si existen diferencias de acierto según la variedad o iluminación de la hoja. |

- **Lo que más me costó fue** ajustar `min_samples_leaf=5` sin que el árbol perdiera capacidad de detectar manchas pequeñas en las hojas, **porque** si se restringe demasiado puede producirse subajuste.
- **He usado IA para** estructurar el código de registro de experimentos y revisar la redacción de la justificación técnica, **y lo que he comprobado a mano es** que los valores guardados en `registro.csv` coinciden exactamente con la salida de `cross_val_score`.

## 2. Coevaluación
- **Trabajo revisado:** entrega del Sprint 15 del equipo 5 Green · **Revisado por:** Francis
- **Entregables revisados:** `03_modelos.ipynb` / cuaderno Sprint 15 (✔), `registro.csv` (✔), `justificacion_candidato.md` (✔) y autoevaluaciones del equipo (✔).
- **Lo que está muy bien:** que la exploración de profundidades de Andrii (`RandomForest_prof6`, `AUC = 0.8428`) partió directamente de mi configuración base y logró mejorarla con menos varianza.
- **Lo que yo cambiaría, y por qué:** sustituir el responsable genérico `"Tu_Nombre"` en las celdas iniciales del cuaderno para que todo el historial de `registro.csv` quede atribuido al equipo.