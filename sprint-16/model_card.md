# Model card · Demostrador de hojas de papa · Equipo 5 Green · S16

**Qué hace:** estima la probabilidad de que la hoja de papa de una foto esté enferma (tizón temprano o tardío) a partir de 5 medidas de la imagen: ancho, alto, brillo medio, contraste y verdor (G − R), en escala 0–255. `ancho` y `alto` valen 256 en todas las fotos, así que no aportan.
**Modelo:** `RandomForestClassifier` (200 árboles, profundidad 6, mínimo 5 por hoja, pesos balanceados), semilla 42, dentro de un `Pipeline` con estandarizado. Umbral de decisión 0,31.
**Datos:** PlantVillage-Dataset, carpetas de papa, versión `7f7ecc7`, CC BY-SA 3.0. 2.152 fotos de 536 hojas (2.000 enfermas, 152 sanas). Reparto por hoja en `data/particion_hojas.csv`: entrenamiento 1.852 fotos, test 300 fotos de 75 hojas (16 fotos sanas, 4 hojas).
**Resultados (test):** AUC 0,737 · F1 macro 0,561 · acierta 254 de 284 enfermas y 5 de 16 sanas. Margen muy ancho por las 4 hojas sanas.
**Uso previsto:** ayuda para decidir qué hojas revisar primero. **No es un diagnóstico.**
**No usar para:** otras plantas u otras enfermedades; fotos de campo con fondo complejo; decidir sin mirar la planta.
**Cuándo no fiarse:** contraste < 15, brillo fuera de 45–215, probabilidad entre 35 % y 65 %. Aun así el modelo contesta con otras plantas u objetos (tomatera, vid, platanera, suelo, mano: entre 0,71 y 0,99 de «enferma»), y el aviso no lo detecta.
**Riesgos conocidos:** (1) el fondo de las fotos delata la clase; S14 mitigó midiendo solo la hoja, pero el demostrador no puede recortar la hoja; (2) pocas hojas sanas; (3) fotos de laboratorio, no de campo; (4) con el umbral 0,31 se dan falsas alarmas en 11 de cada 16 fotos sanas del test.
**Historial de errores corregidos:** primera versión con medidas en escala 0–1 en el entrenamiento y 0–255 en la app (daba 0,766 a todo) y test repartido por foto (fuga entre fotos de la misma hoja: AUC 0,837 y F1 0,602 inflados); detectado en la revisión del 11/12/2026 y corregido.
**Uso de IA:** el código y la redacción de S14/S15 de referencia los generó un asistente por encargo del docente; el equipo hizo el demostrador de S16. La revisión del 11/12 y el arreglo se hicieron con ayuda de un asistente de IA y se comprobaron ejecutando las pruebas y la app.
