# Autoevaluación y coevaluación de review · Sprint 14 — Cristina

**Equipo:** 5 Green  
**Rol del sprint:** Responsable técnico  
**Fecha:** 30/11/2026

## 1. Mi trabajo en el Sprint 14
- Desarrollo y ajuste de los cuadernos técnicos (`01_eda.ipynb` y `02_baseline.ipynb`), incorporando las métricas visuales (`brillo`, `contraste`, `verdor`) y la regla de incertidumbre (`no_fiable`).
- Adaptación del baseline a las 2.152 imágenes reales de patata con partición `70 / 15 / 15` agrupada por hoja (`GroupShuffleSplit` y `leaf-map.json`) y `SEMILLA = 42`.
- Verificación de ejecución limpia de principio a fin y registro de dependencias en `requirements.txt`.

## 2. Lo que ha ido bien y qué mejorar
- **A destacar:** la rapidez y reproducibilidad de los cuadernos y la validación temprana de la regla de fiabilidad.
- **A mejorar:** evitar evaluar el baseline con el generador sintético en lugar de las fotos reales y normalizar siempre las escalas (`[0, 1]`) antes de aplicar umbrales.

## 3. Coevaluación de la review del Sprint 14
- **Participación y revisión:** todo el equipo ha revisado los puntos señalados en la guía de seguimiento del S14 y ha coordinado la actualización de código y documentación.
- **Compromiso:** buena colaboración entre la parte técnica, datos, IA responsable y documentación para dejar el repositorio listo para el Sprint 15.