# Autoevaluación · Sprint 16 · Evaluación final, mitigación y demostrador

**Nombre:** Miguel  
**Equipo:** 5 Green  
**Fecha:** 11/12/2026  

## 1. Repaso rápido (Definition of Done)

| Pregunta | Mi respuesta |
|---|---|
| ¿Notebook `04_evaluacion_final_patatas.ipynb` ejecutado sobre el test agrupado por hoja (`300` fotos de `75` hojas)? | Sí |
| ¿Métricas finales documentadas con honestidad (`AUC = 0,737`, `F1_macro = 0,561` con umbral `0,31`)? | Sí |
| ¿Demostrador en Streamlit y API funcionando en local y pasando las `6` pruebas de `pytest`? | Sí |
| ¿Regla de abstención `NO FIABLE` activa en la app (`contraste < 15`, brillo fuera de `45–215` o probabilidad entre `35 %` y `65 %`)? | Sí |
| ¿Cifras verificadas entre `metadatos.json`, `sprint-16/README.md`, `model_card.md` y la API? | Sí |

## 2. Puntuación por criterio (1–4)

| Criterio | Puntuación (1–4) | Por qué (una frase) | Qué haría para subir un punto |
|---|---|---|---|
| Corrección técnica | 3 | Verifiqué que `auc_test` (`0,737`), `f1_macro_test` (`0,561`) y `umbral_decision` (`0,31`) coinciden en `metadatos.json`, README, `model_card.md` y `/salud`, reconociendo que solo hay `4` hojas sanas en test. | Recoger un conjunto de test con muchas más hojas sanas para estrechar el intervalo de confianza (`0,646–0,869`). |
| Reproducibilidad | 3 | La validación cruzada por hoja y el test final usan `data/particion_hojas.csv` y semilla `42` para evitar cualquier fuga entre fotos de la misma hoja. | Incluir un script que compruebe automáticamente la igualdad de métricas entre `metadatos.json` y los markdown. |
| Análisis y comunicación al cliente | 3 | Explicamos con claridad por qué las cifras de S16 (`F1 = 0,561`) son más bajas que las de S15 (`Vecinos_15`, `F1 = 0,860` sobre hoja recortada). | Añadir una comparativa visual directa entre la predicción con recorte y con imagen completa. |
| IA responsable | 3 | Documentamos los límites del modelo (solo hojas de patata con fondo liso) y el aviso `NO FIABLE` cuando el sistema no debe tomar decisiones solo. | Implementar segmentación automática de fondo antes de extraer las métricas visuales. |

## 3. Reflexión breve

- **Lo que más me costó fue** auditar todos los documentos tras la revisión del 11/12/2026 para eliminar las cifras infladas por la fuga anterior (`0,837` / `0,602`), **porque** hubo que revisar cada tabla y archivo de metadatos uno por uno.
- **He usado IA para** comparar la coherencia de textos entre `model_card.md` y `README.md`, **y lo que he comprobado a mano es** el contenido exacto de `demostrador/modelo/metadatos.json` y la respuesta del endpoint `/salud`.