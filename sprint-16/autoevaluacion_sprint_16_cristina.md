# Autoevaluación · Sprint 16 · Evaluación final, mitigación y demostrador

**Nombre:** Cristina  
**Equipo:** 5 Green  
**Fecha:** 11/12/2026  

## 1. Repaso rápido (Definition of Done)

| Pregunta | Mi respuesta |
|---|---|
| ¿Notebook `04_evaluacion_final_patatas.ipynb` ejecutado sobre el test agrupado por hoja (`300` fotos de `75` hojas)? | Sí |
| ¿Métricas finales documentadas con honestidad (`AUC = 0,737`, `F1_macro = 0,561` con umbral `0,31`)? | Sí |
| ¿Demostrador en Streamlit y API funcionando en local y pasando las `6` pruebas de `pytest`? | Sí |
| ¿Regla de abstención `NO FIABLE` activa en la app (`contraste < 15`, brillo fuera de `45–215` o probabilidad entre `35 %` y `65 %`)? | Sí |
| ¿Prueba en limpio del README realizada en carpeta nueva y revisión con la rúbrica anotada? | Sí |

## 2. Puntuación por criterio (1–4)

| Criterio | Puntuación (1–4) | Por qué (una frase) | Qué haría para subir un punto |
|---|---|---|---|
| Corrección técnica | 3 | Se corrigió la escala `0–1` y la partición por hoja (`AUC = 0,737`, `F1_macro = 0,561`), aunque el test solo cuenta con `4` hojas sanas (`16` fotos). | Ampliar el conjunto de evaluación con más hojas sanas independientes en condiciones reales. |
| Reproducibilidad | 3 | Cloné el repositorio en una carpeta nueva siguiendo el README de S16, pasaron las `6` pruebas `pytest` y la app abrió en local. | Automatizar la descarga de datos y pruebas en un único script de verificación. |
| Análisis y comunicación al cliente | 3 | Documenté en el README y en la revisión de la rúbrica las limitaciones de medir la imagen completa y el comportamiento fuera de dominio. | Añadir ejemplos visuales en la documentación de cómo afecta el fondo a la predicción. |
| IA responsable | 3 | Verifiqué que `validar_coherencia` y `mensaje_errores` están documentados en el cuaderno `S16_01` y que la app avisa con `NO FIABLE` en casos dudosos o de baja calidad. | Incorporar un detector previo que rechace imágenes que no contengan una hoja de patata. |

## 3. Reflexión breve

- **Lo que más me costó fue** comprobar desde cero la instalación en carpeta limpia y revisar que no quedaran cifras antiguas de antes de corregir la fuga por foto (`0,837` / `0,602`), **porque** el margen con solo `4` hojas sanas en test es muy estrecho y exige mucha honestidad al evaluar.
- **He usado IA para** redactar la revisión con la rúbrica y comprobar la claridad de los pasos del README, **y lo que he comprobado a mano es** la ejecución de `pytest -q` (`6 passed`) y las pruebas en `app.py` con hoja sana, hoja enferma y contraste `5` (`NO FIABLE`).
- ``markdown
# Autoevaluación · Sprint 16 · Evaluación final, mitigación y demostrador


**Nombre:** Cristina  
**Equipo:** 5 Green  
**Fecha:** 11/12/2026  


## 1. Repaso rápido (Definition of Done)


| Pregunta | Mi respuesta |
|---|---|
| ¿Notebook `04_evaluacion_final_patatas.ipynb` ejecutado sobre el test agrupado por hoja (`300` fotos de `75` hojas)? | Sí |
| ¿Métricas finales documentadas con honestidad (`AUC = 0,737`, `F1_macro = 0,561` con umbral `0,31`)? | Sí |
| ¿Demostrador en Streamlit y API funcionando en local y pasando las `6` pruebas de `pytest`? | Sí |
| ¿Regla de abstención `NO FIABLE` activa en la app (`contraste < 15`, brillo fuera de `45–215` o probabilidad entre `35 %` y `65 %`)? | Sí |
| ¿Prueba en limpio del README realizada en carpeta nueva y revisión con la rúbrica anotada? | Sí |


## 2. Puntuación por criterio (1–4)


| Criterio | Puntuación (1–4) | Por qué (una frase) | Qué haría para subir un punto |
|---|---|---|---|
| Corrección técnica | 3 | Se corrigió la escala `0–1` y la partición por hoja (`AUC = 0,737`, `F1_macro = 0,561`), aunque el test solo cuenta con `4` hojas sanas (`16` fotos). | Ampliar el conjunto de evaluación con más hojas sanas independientes en condiciones reales. |
| Reproducibilidad | 3 | Cloné el repositorio en una carpeta nueva siguiendo el README de S16, pasaron las `6` pruebas `pytest` y la app abrió en local. | Automatizar la descarga de datos y pruebas en un único script de verificación. |
| Análisis y comunicación al cliente | 3 | Documenté en el README y en la revisión de la rúbrica las limitaciones de medir la imagen completa y el comportamiento fuera de dominio. | Añadir ejemplos visuales en la documentación de cómo afecta el fondo a la predicción. |
| IA responsable | 3 | Verifiqué que `validar_coherencia` y `mensaje_errores` están documentados en el cuaderno `S16_01` y que la app avisa con `NO FIABLE` en casos dudosos o de baja calidad. | Incorporar un detector previo que rechace imágenes que no contengan una hoja de patata. |


## 3. Reflexión breve


- **Lo que más me costó fue** comprobar desde cero la instalación en carpeta limpia y revisar que no quedaran cifras antiguas de antes de corregir la fuga por foto (`0,837` / `0,602`), **porque** el margen con solo `4` hojas sanas en test es muy estrecho y exige mucha honestidad al evaluar.
- **He usado IA para** redactar la revisión con la rúbrica y comprobar la claridad de los pasos del README, **y lo que he comprobado a mano es** la ejecución de `pytest -q` (`6 passed`) y las pruebas en `app.py` con hoja sana, hoja enferma y contraste `5` (`NO FIABLE`).
