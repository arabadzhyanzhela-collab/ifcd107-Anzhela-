# Autoevaluación · Sprint 16 · Evaluación final, mitigación y demostrador

**Nombre:** Andrii  
**Equipo:** 5 Green  
**Fecha:** 11/12/2026  

## 1. Repaso rápido (Definition of Done)

| Pregunta | Mi respuesta |
|---|---|
| ¿Notebook `04_evaluacion_final_patatas.ipynb` ejecutado sobre el test agrupado por hoja (`300` fotos de `75` hojas)? | Sí |
| ¿Métricas finales documentadas con honestidad (`AUC = 0,737`, `F1_macro = 0,561` con umbral `0,31`)? | Sí |
| ¿Demostrador en Streamlit y API funcionando en local y pasando las `6` pruebas de `pytest`? | Sí |
| ¿Regla de abstención `NO FIABLE` activa en la app (`contraste < 15`, brillo fuera de `45–215` o probabilidad entre `35 %` y `65 %`)? | Sí |
| ¿Vídeo de respaldo (Plan B de 90 s) grabado y verificado sin iniciar sesión? | Sí |

## 2. Puntuación por criterio (1–4)

| Criterio | Puntuación (1–4) | Por qué (una frase) | Qué haría para subir un punto |
|---|---|---|---|
| Corrección técnica | 3 | El modelo de S16 sobre imagen completa alcanza `AUC = 0,737` y `F1_macro = 0,561` en el test por hoja (`300` fotos de `75` hojas), frente al candidato `Vecinos_15` (`F1 = 0,860`) de S15 sobre hoja recortada. | Incorporar recorte automático de la hoja para acercar el rendimiento en foto completa al de S15. |
| Reproducibilidad | 3 | Ejecuté el entorno con Python 3.13, verifiqué los `6` tests en `pytest` y grabé con Fran el vídeo Plan B de 90 segundos. | Unificar las dependencias del proyecto raíz y del demostrador en un solo archivo `requirements.txt`. |
| Análisis y comunicación al cliente | 3 | Documenté en el vídeo de respaldo por qué el modelo es orientativo y solo válido para hojas de patata sueltas. | Incluir ejemplos gráficos de falsas alarmas con otras plantas (tomatera, vid, platanera). |
| IA responsable | 3 | Señalé explícitamente el límite de tener solo `4` hojas sanas (`16` fotos) en el conjunto de test y el uso obligatorio de revisión humana ante `NO FIABLE`. | Recopilar imágenes propias con licencia libre para equilibrar la clase sana. |

## 3. Reflexión breve

- **Lo que más me costó fue** preparar el entorno con Python 3.13 y grabar el vídeo de 90 segundos probando todas las rutas de `descargar_datos.py`, **porque** había que asegurar que el vídeo pesara poco o abriera sin sesión y enseñara todos los casos pedidos.
- **He usado IA para** revisar la redacción del guion del vídeo y comprobar los comandos de terminal, **y lo que he comprobado a mano es** la ejecución de `pytest -q` (`6 passed`), la app en `http://localhost:8501` y la reproducción del vídeo grabado.