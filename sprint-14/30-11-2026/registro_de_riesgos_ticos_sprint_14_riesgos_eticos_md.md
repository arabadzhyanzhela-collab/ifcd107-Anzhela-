# Registro de riesgos éticos e IA Responsable · Equipo 5 Green

**Proyecto:** ¿Hoja sana o enferma, y cuándo no fiarnos del modelo? (Hojas de papa · Brief 2\)  
**Responsable de IA Responsable (S14):** Miguel (revisado por Cristina y Anzhela)  
**Última actualización:** 30/11/2026

## 1\. Checklist de IA Responsable (Sprint 14\)

| Dimensión | Estado S14 | Evidencia / Justificación |
| :---- | :---: | :---- |
| **Licencia y origen de datos** | Cumple | Dataset `spMohanty/PlantVillage-Dataset` contrastado con licencia `CC BY-SA 4.0` (`README_HF.md`), citado en ficha y plan de datos. No se redistribuyen imágenes crudas en el repositorio. |
| **Privacidad y RGPD** | Cumple | Sin datos personales ni categorías especiales (solo fotografías de hojas de papa). |
| **Clasificación preliminar AI Act** | Cumple | Riesgo mínimo/limitado: herramienta de apoyo a la decisión agronómica sin efectos jurídicos sobre personas físicas, sujeta a transparencia y supervisión humana. |
| **Sesgos y límites de dominio** | Cumple | Documentado el límite «no es papa canaria» y el fondo uniforme controlado de PlantVillage; planificada prueba fuera de dominio en S16. |
| **Supervisión humana y explicabilidad** | Cumple | Regla explícita `no_fiarse` (incertidumbre, bajo contraste o brillo extremo) para derivar casos dudosos a revisión humana; mapa de calor (`explicacion_modelo.png`) planificado en S15. |

2\. Clasificación regulatoria (RGPD y AI Act)

- **RGPD (Reglamento General de Protección de Datos):** No aplica tratamiento de datos personales (Art. 4.1 RGPD), ya que las imágenes muestran exclusivamente hojas de *Solanum tuberosum* y metadatos técnicos de imagen (`brillo`, `contraste`, `verdor`, `md5`). Si en el demostrador de S16 se subieran fotos propias en campo, se evitará capturar personas o metadatos EXIF de ubicación sin consentimiento.  
- **AI Act (Reglamento Europeo de IA):** El sistema no encaja en prácticas prohibidas (Art. 5\) ni en sistemas de alto riesgo del Anexo III (no afecta a derechos fundamentales, empleo, salud humana o infraestructuras críticas). Se clasifica como **sistema de apoyo agronómico de riesgo mínimo** con obligaciones voluntarias de transparencia (Art. 50/52): informar claramente al usuario de que el modelo solo evalúa hojas de patata, mostrar la confianza y activar el aviso de **«no fiarse / revisar»**.

## 3\. Registro de riesgos específicos del proyecto

| ID | Riesgo | Probabilidad | Impacto | Medida de mitigación | Responsable |
| :---- | :---- | :---: | :---: | :---- | :---- |
| R1 | **Límite «no es papa canaria» / fuera de dominio:** Al ser un clasificador binario (`sana`/`enferma`), responderá igualmente ante hojas de otras plantas (tomate, vid, etc.) o fotos que no son hojas. | Alta | Alto | Mostrar aviso obligatorio en la interfaz indicando que el modelo solo es válido para hojas de patata; realizar prueba con 5–10 imágenes de otras plantas y papa real en `test_real/` durante S16. | Miguel (S14) / Cristina (S16) |
| R2 | **Brecha de dominio laboratorio vs. campo:** *PlantVillage* tiene fondo uniforme y luz controlada, mientras que en parcelas de Canarias hay tierra volcánica, viento, niebla y sombras. | Alta | Alto | Activar filtro automático `no_fiarse` ante brillo extremo (`< 0.20` o `> 0.85`), bajo contraste (`< 0.10`) o probabilidad dudosa (`[0.35, 0.65]`), y comprobar con mapas de calor en S15 que el modelo mira la lesión y no el fondo. | Cristina / Miguel |
| R3 | **Fuga de datos por múltiples fotos de una misma hoja:** Las 2.152 imágenes provienen de 536 hojas distintas (\~4 fotos por hoja); un reparto aleatorio infla artificialmente las métricas. | Media | Alto | Agrupar estrictamente por hoja (`leaf-map.json` / `clave_hoja`) mediante `GroupShuffleSplit` (`70 / 15 / 15`, `SEMILLA = 42`) antes de entrenar cualquier modelo. | Andri / Cristina |
| R4 | **Sesgo por desequilibrio de clases (92,9 % enfermas vs. 7,1 % sanas):** Un modelo trivial puede acertar el 92,9 % prediciendo siempre «enferma» y pasar por alto hojas sanas o viceversa. | Alta | Medio | Usar `F1_macro` como métrica principal (`≥ 0,80`) y desglosar matriz de confusión y errores por clase en validación y test. | Cristina |
| R5 | **Falso negativo en tizón tardío o temprano:** Clasificar una hoja enferma como sana puede retrasar el tratamiento y propagar la plaga en el cultivo. | Media | Alto | Monitorizar específicamente `Recall` en `hoja_enferma` y recomendar inspección humana presencial siempre que salte la alerta `no_fiarse`. | Anzhela / Miguel |

&nbsp;