# Visto bueno final · Equipo 5 Green · Sprint 16 · 13/12/2026

**Veredicto: VISTO BUENO.** La entrega `v1.0-entrega` (commit `1b6cc13`) queda aprobada.

## Qué se ha comprobado (clon limpio, Python 3.13)
- Instalación desde cero sin errores; `pytest -q` desde `Sprint16/`: 6 pasan.
- La app (Streamlit) y la API arrancan; el aviso «NO FIABLE» aparece con contraste bajo y la validación de entradas funciona.
- El cuaderno `04_evaluacion_final_patatas.ipynb` se reejecuta entero y reproduce `modelo_patatas.joblib` y `metadatos.json` (AUC 0,737; F1 macro 0,561; umbral 0,31).
- Con 32 fotos reales del test, el modelo ya distingue sanas de enfermas (probabilidad media 0,48 frente a 0,69), aunque con margen estrecho: solo hay 4 hojas sanas en el test.
- Reparto por hoja, model card, README con comandos reales y etiqueta `v1.0-entrega` presentes.

## Para la defensa del 14/12
- Las cifras de S16 (F1 0,56) no son comparables con las de S15 (`Vecinos_15`, F1 0,86): S16 mide la imagen completa y S15 solo la hoja. Decidlo así en voz alta.
- Corregid los «90 s» de vuestras autoevaluaciones: el vídeo plan B dura 34 s.
- Subid antes de las 8:30 del 14/12 lo que `sprint-17/README.md` marca como pendiente (PDF de la presentación, guion y plantilla de storytelling).
- Aviso honesto: el modelo contesta también con otras plantas u objetos (0,71–0,99 de «enferma»); es una ayuda para priorizar, no un diagnóstico.

Informe completo en el repositorio del docente.
