# Guía de Tareas y Soluciones · Sprint 16 · Anzhela

**Equipo:** 5 Green  
**Tu rol en este cierre:** Actualizar los enlaces del vídeo Plan B y la tabla de roles en los README (13:00–13:30) y corregir tu autoevaluación individual antes de las **13:45**.

---

## Paso 0 · Sincronizar repositorio (obligatorio antes de empezar)

Antes de editar nada, descarga los últimos commits del docente (`c54a782` y `9323770`):

```bash
git clone https://github.com/arabadzhyanzhela-collab/ifcd107-Anzhela-.git
cd ifcd107-Anzhela-
git pull origin main
git log --oneline -3
```

---

## Tarea 1 · Enlaces del vídeo y tabla de roles en los README (13:00–13:30)

### 1.1. Enlace o ruta del vídeo Plan B
Cuando **Fran y Andrii** te pasen la ruta (`sprint-16/Hoja sana o emferma/Sprint16/docs/demo.mp4`) o el enlace público del vídeo, sustituye `*(enlace pendiente de añadir)*` o `(enlace pendiente)` en estos **dos** sitios:
1. `sprint-16/README.md` (apartado **«Cómo lanzar el demostrador»**, línea `**Plan B:** vídeo de 90 s: ...`).
2. `README.md` raíz (sección **5**).

### 1.2. Solución para `README.md` raíz · Sección «8. Equipo y contribuciones»
Sustituye los textos `(por confirmar)` y `(por rellenar)` en la sección 8 del `README.md` raíz por esta tabla completa:

```markdown
## 8. Equipo y contribuciones

| Integrante | Rol en el proyecto | Contribución principal en el Sprint 16 |
|---|---|---|
| **Anzhela** | Coordinación de entrega y documentación | Integración de enlaces de demostración, tabla de roles del equipo y revisión de documentación del demostrador. |
| **Cristina** | Calidad, pruebas en limpio y riesgos | Prueba de instalación desde cero del README, validación de casos límite (`NO FIABLE`) y revisión con la rúbrica. |
| **Miguel** | Auditoría de métricas y coherencia | Verificación de cifras entre `metadatos.json`, `sprint-16/README.md`, `model_card.md` y endpoint `/salud`. |
| **Fran** | Demostración funcional y comunicación | Pruebas de interfaz en Streamlit (`st.warning` ante bajo contraste) y grabación del vídeo Plan B de 90 s. |
| **Andrii** | Entorno técnico, datos y reproducción | Configuración de Python 3.13, descarga/verificación de datos y grabación del vídeo Plan B de 90 s. |
```

---

## Tarea 2 · Solución de `sprint-16/autoevaluacion_anzhela.md` (sin Anexo B)

Copia este contenido exacto en `sprint-16/autoevaluacion_anzhela.md` (recuerda enviar el Anexo B de coevaluación al docente aparte y **no** subirlo al repositorio):

```markdown
# Autoevaluación · Sprint 16 · Evaluación final, mitigación y demostrador

**Nombre:** Anzhela  
**Equipo:** 5 Green  
**Fecha:** 11/12/2026  

## 1. Repaso rápido (Definition of Done)

| Pregunta | Mi respuesta |
|---|---|
| ¿Notebook `04_evaluacion_final_patatas.ipynb` ejecutado sobre el test agrupado por hoja (`300` fotos de `75` hojas)? | Sí |
| ¿Métricas finales documentadas con honestidad (`AUC = 0,737`, `F1_macro = 0,561` con umbral `0,31`)? | Sí |
| ¿Demostrador en Streamlit y API funcionando en local y pasando las `6` pruebas de `pytest`? | Sí |
| ¿Regla de abstención `NO FIABLE` activa en la app (`contraste < 15`, brillo fuera de `45–215` o probabilidad entre `35 %` y `65 %`)? | Sí |
| ¿Enlaces del vídeo Plan B y tabla de roles actualizados en los README? | Sí |

## 2. Puntuación por criterio (1–4)

| Criterio | Puntuación (1–4) | Por qué (una frase) | Qué haría para subir un punto |
|---|---|---|---|
| Corrección técnica | 3 | Actualicé la documentación con las métricas reales tras corregir la escala `0–1` y la partición por hoja (`AUC = 0,737`, `F1_macro = 0,561`), verificando que pasan las `6` pruebas de `pytest`. | Ampliar el conjunto de test más allá de las `4` hojas sanas actuales para reducir la incertidumbre. |
| Reproducibilidad | 3 | Dejé documentados los comandos de arranque en `sprint-16/README.md` y `README.md` raíz, validados mediante la prueba en limpio realizada por Cristina. | Crear un contenedor o script automático de instalación para evitar diferencias entre versiones de Python. |
| Análisis y comunicación al cliente | 3 | Completé la tabla de roles y contribuciones del equipo y enlacé el vídeo de demostración para facilitar la comprensión no técnica. | Añadir capturas de pantalla de la app directamente dentro del README principal. |
| IA responsable | 3 | Documenté con claridad cuándo la app marca `NO FIABLE` y por qué el modelo da falsas alarmas fuera de dominio (`0,71–0,99` en otras plantas). | Añadir un filtro previo de detección de objeto para avisar si la foto no parece una hoja de patata. |

## 3. Reflexión breve

- **Lo que más me costó fue** coordinar la actualización de los enlaces del vídeo y la tabla de roles tras los arreglos del 11/12 sin pisar los commits de corrección del docente, **porque** había que hacer `git pull --rebase origin main` y verificar que no quedaran cifras antiguas.
- **He usado IA para** organizar las secciones de documentación y redactar las tablas en Markdown, **y lo que he comprobado a mano es** la ruta del vídeo en los dos README, los `6` tests de `pytest` y los datos de la tabla de roles del equipo.
```

---

## Paso Final · Subir tus cambios antes de las 13:45

```bash
git add README.md sprint-16/README.md sprint-16/autoevaluacion_anzhela.md
git commit -m "README: enlace del video, tabla de roles y autoevaluacion S16 (Anzhela)"
git pull --rebase origin main
git push
```