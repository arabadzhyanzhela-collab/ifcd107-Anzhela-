# Autoevaluación y coevaluación · Sprint 16 · Cristina

- **Equipo:** 5 Green · **Miembro:** Cristina · **Proyecto:** Salud de cultivos («Detección de Hojas Enfermas en Cultivos de Patata»)

## 1. Autoevaluación
| Criterio | Nivel (1–4) | Evidencia concreta y qué falta para el 4 |
|---|---|---|
| Corrección técnica | 4 | Definí las reglas de validación de entradas y coherencia en `logica.py` (`validar_hoja` y `validar_coherencia`) junto con las 4 pruebas automáticas en `tests/test_logica.py`. |
| Reproducibilidad | 3 | Comprobé que los metadatos (`metadatos.json`) guarden las versiones exactas del entorno y `SEMILLA = 42`, quedando pendiente añadir pruebas específicas para `validar_coherencia` en `pytest`. |
| Análisis y comunicación al cliente | 4 | Redacté en lenguaje claro y comprensible los mensajes de error accionables (`mensaje_errores`) y las explicaciones de la Parte B para que cualquier técnico entienda cuándo revisar una hoja. |
| IA responsable | 4 | Implementé la regla explícita de «no fiarse» (`evaluar_fiabilidad`) y el aviso de dominio («válido únicamente para hojas de patata») que viaja en cada respuesta del demostrador. |

- **Qué he hecho:** diseño de las validaciones de entrada, mensajes de error en español, regla de baja fiabilidad (`evaluar_fiabilidad`), pruebas `pytest` y revisión ética de límites de dominio.
- **Qué me ha costado y cómo lo resolví:** traducir criterios técnicos (contraste `< 15`, brillo extremo y probabilidad entre `0.35` y `0.65`) a frases sencillas que un agricultor entienda sin tecnicismos; lo resolví probando los mensajes en el formulario de widgets.
- **Qué haré distinto en el próximo sprint:** preparar ejemplos reales de casos dudosos y claros para enseñarlos en vivo durante la defensa del Sprint 17.

## 2. Coevaluación
- **Trabajo revisado:** entrega del Sprint 16 del equipo 5 Green · **Revisado por:** Cristina
- **Evidencia revisada:** `S16_01_demostrador_patatas.ipynb` (✔), `04_evaluacion_final_patatas.ipynb` (✔), `tests/test_logica.py` (✔) y `README.md` (✔).
- **Lo que está muy bien:** que la lógica de predicción y el aviso de incertidumbre están completamente separados de Streamlit en `logica.py`, lo que permite probarlos automáticamente.
- **Qué cambiaría:** añadir una prueba unitaria extra en `test_logica.py` que compruebe también una imagen con contraste `< 15` para verificar que devuelve `NO FIABLE`.
