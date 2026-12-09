# Autoevaluación y coevaluación · Sprint 16 · Fran (Francis)

- **Equipo:** 5 Green · **Miembro:** Fran (Francis) · **Proyecto:** Salud de cultivos («Detección de Hojas Enfermas en Cultivos de Patata»)

## 1. Autoevaluación
| Criterio | Nivel (1–4) | Evidencia concreta y qué falta para el 4 |
|---|---|---|
| Corrección técnica | 4 | Implementé la interfaz web en Streamlit (`app.py`), el plan B con `ipywidgets` en Colab y la API opcional (`api.py`), todos conectados a `logica.py` y verificados sin errores de sintaxis (`py_compile`). |
| Reproducibilidad | 4 | Generé `requirements.txt` con versiones fijas y comprobé que `app.py` carga `modelo_patatas.joblib` y `metadatos.json` sin reentrenar. |
| Análisis y comunicación al cliente | 3 | Diseñé una interfaz limpia con métricas claras y barra de probabilidad, quedando pendiente grabar el vídeo de 90 segundos de respaldo antes de la defensa. |
| IA responsable | 4 | Configuré la interfaz para mostrar una alerta roja (`st.error`) cuando `fiabilidad` indica `NO FIABLE` y una advertencia fija indicando que solo es válido para hojas de patata. |

- **Qué he hecho:** desarrollo del demostrador en Streamlit (`app.py`), formulario alternativo con `ipywidgets` en Colab, comprobación de endpoints de FastAPI y validación de entradas erróneas en interfaz.
- **Qué me ha costado y cómo lo resolví:** lograr que el formulario no se rompiera cuando el usuario dejaba campos vacíos o escribía valores fuera de rango; lo resolví delegando toda la validación a `predecir_hoja` en `logica.py`.
- **Qué haré distinto en el próximo sprint:** grabar el vídeo de demostración de 90 segundos en local y comprobar su reproducción desde otro ordenador.

## 2. Coevaluación
- **Trabajo revisado:** entrega del Sprint 16 del equipo 5 Green · **Revisado por:** Fran (Francis)
- **Evidencia revisada:** `S16_01_demostrador_patatas.ipynb` (✔), `app.py` (✔), `logica.py` (✔) y `tests/test_logica.py` (✔).
- **Lo que está muy bien:** tener tanto Streamlit como el formulario de `ipywidgets` dentro de Colab garantiza que el demostrador funcione en cualquier entorno durante la defensa.
- **Qué cambiaría:** añadir en la cabecera de `app.py` un botón o valores precargados de ejemplo (hoja sana vs. hoja enferma) para agilizar las pruebas en vivo.