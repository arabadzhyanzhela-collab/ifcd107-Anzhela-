# Autoevaluación · Sprint 16 · Evaluación final, mitigación y demostrador

**Nombre:** Fran  
**Equipo:** 5 Green  
**Fecha:** 11/12/2026  

## 1. Repaso rápido (Definition of Done)

| Pregunta | Mi respuesta |
|---|---|
| ¿Notebook `04_evaluacion_final_patatas.ipynb` ejecutado sobre el test agrupado por hoja (`300` fotos de `75` hojas)? | Sí |
| ¿Métricas finales documentadas con honestidad (`AUC = 0,737`, `F1_macro = 0,561` con umbral `0,31`)? | Sí |
| ¿Demostrador en Streamlit y API funcionando en local y pasando las `6` pruebas de `pytest`? | Sí |
| ¿Regla de abstención `NO FIABLE` activa en la app mediante `st.warning` (`contraste < 15`, brillo fuera de `45–215` o probabilidad `35 %–65 %`)? | Sí |
| ¿Vídeo de respaldo (Plan B de 90 s) grabado con caso sano, enfermo y `contraste = 5`? | Sí |

## 2. Puntuación por criterio (1–4)

| Criterio | Puntuación (1–4) | Por qué (una frase) | Qué haría para subir un punto |
|---|---|---|---|
| Corrección técnica | 3 | Comprobé en la app corregida que distingue hojas sanas y enfermas (`umbral = 0,31`, `AUC = 0,737`, `F1_macro = 0,561`) y supera las `6` pruebas de `pytest`. | Aumentar la muestra de hojas sanas en test (`16` fotos / `4` hojas actuales) para mejorar la precisión por clase. |
| Reproducibilidad | 3 | Grabé junto a Andrii el vídeo de demostración de 90 segundos siguiendo paso a paso el README en local con Python 3.13. | Añadir pruebas automatizadas de interfaz en Streamlit además de las unitarias en `pytest`. |
| Análisis y comunicación al cliente | 3 | Traduje en el guion del vídeo qué significa el umbral `0,31` (prioriza detectar `254` de `284` hojas enfermas) y cuándo aparece el aviso `st.warning` de `NO FIABLE`. | Mostrar en la interfaz una barra visual que sitúe la probabilidad respecto al umbral de decisión. |
| IA responsable | 3 | Probé el caso de `contraste = 5` para verificar que la app muestra `st.warning` con `NO FIABLE` y pide revisión humana, explicando el límite de `4` hojas sanas en test. | Añadir advertencias específicas cuando el color del fondo se aleja del fondo neutro de PlantVillage. |

## 3. Reflexión breve

- **Lo que más me costó fue** ajustar la grabación del vídeo Plan B a 90 segundos exactos mostrando caso sano, caso enfermo, `contraste = 5` y la limitación de las `4` hojas sanas en test, **porque** había que explicar todo con claridad y sin tecnicismos en muy poco tiempo.
- **He usado IA para** estructurar el guion de 90 segundos del vídeo de respaldo, **y lo que he comprobado a mano es** el funcionamiento real de `app.py` con las fotos de `Potato___healthy` y `Potato___Early_blight` y el aviso `st.warning` de `NO FIABLE`.