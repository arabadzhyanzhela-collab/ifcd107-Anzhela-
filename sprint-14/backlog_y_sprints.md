# Backlog, objetivos por sprint y evidencias Scrum

**Proyecto:** ¿Hoja sana o enferma, y cuándo no fiarnos del modelo? (Hojas de papa · Brief 2) · **Product Owner:** el docente · **Scrum Master (rota):** Anzhela (S14) → Cristina (S15) → Andri (S16) → Miguel (S17)

> Requisito R9: tablero, backlog, planning / review / retro de cada sprint. Guardad **capturas o exportación** del tablero (o su enlace en el README) al final de cada sprint; si son ficheros, en una carpeta `scrum/` dentro de ese `sprint-NN/`.

## 1. Formato de historia de usuario
> **Como** [rol] **quiero** [acción / resultado] **para** [beneficio].
> **Criterios de aceptación:** ① … ② … · **Estimación:** S / M / L · **Responsable:** ___ · **Sprint:** 14 / 15 / 16 / 17

## 2. Backlog inicial (10-15 historias)
| ID | Historia | Criterios de aceptación | Tam. | Sprint | Responsable | Estado |
|---|---|---|---|---|---|---|
| H1 | Como cliente quiero una pregunta con métrica para saber si el proyecto vale la pena | ① Ficha aprobada (`go`) en `sprint-14/ficha_proyecto.md` ② Umbral `F1_macro ≥ 0,80` y alcance *PlantVillage* vs. papas canarias claros | S | 14 | Anzhela | Hecho |
| H2 | Como responsable de datos quiero documentar fuente y licencia y automatizar la descarga | ① `plan_datos_licencias.md` con licencia `CC BY-SA 4.0` (`README_HF.md`) ② `descargar_datos.py` con *sparse-checkout* y hash de commit | S | 14 | Andri | Hecho |
| H3 | Como equipo queremos un EDA con fotos reales para conocer los datos y evitar fugas | ① `01_eda.ipynb` con escala `[0, 1]` ② 2.152 imágenes (92,9 % enfermas, 536 hojas), inspección de fondo y `inventario.csv` | M | 14 | Cristina | Hecho |
| H4 | Como equipo queremos un baseline real sin fuga por hoja para poder comparar | ① `02_baseline.ipynb` con `GroupShuffleSplit` (`70/15/15`, `SEMILLA=42`) ② `Dummy F1_macro = 0,482` y regla `no_fiarse` | S | 14 | Cristina | Hecho |
| H5 | Como responsable de IA responsable quiero registrar riesgos éticos, RGPD y AI Act | ① `riesgos_eticos.md` con checklist S14 ② ≥ 5 riesgos específicos incluyendo límite «no es papa canaria» | S | 14 | Miguel | Hecho |
| H6 | Como equipo queremos cerrar la entrega S14 con documentación en raíz y 5 autoevaluaciones | ① `README.md` y `requirements.txt` en raíz ② `backlog_y_sprints.md` y 5 autoevaluaciones con coevaluación en `sprint-14/` | S | 14 | Fran / Anzhela | Hecho |
| H7 | Como equipo queremos ≥ 3 modelos comparados con validación correcta (sin tocar test) | ① `03_modelos.ipynb` con misma partición por hoja ② Registro de tiempos y métricas en `registro.csv` | L | 15 | Andri / Cristina | Pendiente |
| H8 | Como equipo queremos un modelo de red neuronal (CNN y transfer learning) con explicación visual | ① Candidato guardado con `metadatos.json` y `justificacion_candidato.md` ② Mapa de calor `explicacion_modelo.png` (2×3: 3 aciertos, 3 fallos) | L | 15 | Miguel / Fran | Pendiente |
| H9 | Como cliente quiero gráficos claros del error y prueba fuera de PlantVillage | ① `04_evaluacion.ipynb` evaluado una sola vez en test ② Matriz de confusión, análisis por clase y prueba con 5–10 fotos externas (`test_real/`) | M | 16 | Miguel / Andri | Pendiente |
| H10 | Como responsable ético quiero analizar sesgos y cerrar el registro de riesgos | ① Métricas por subgrupo y cierre de `riesgos_eticos.md` ② Clasificación RGPD y AI Act justificada | M | 16 | Anzhela / Miguel | Pendiente |
| H11 | Como usuario quiero probar el modelo en un demostrador con aviso de incertidumbre | ① App en `demostrador/` (`app.py`, `logica.py`, `tests/test_logica.py`) ② Predicción, confianza y aviso «no fiarse / revisar» + vídeo plan B | L | 16 | Fran / Cristina | Pendiente |
| H12 | Como cliente quiero una memoria técnica y model card completas | ① `model_card.md` (≤ 2 págs.) y `memoria_tecnica.pdf` (10–15 págs.) ② Etiqueta `v1.0-entrega` antes del 10/12 14:30 | L | 16 | Cristina / Anzhela | Pendiente |
| H13 | Como equipo queremos una presentación de máx. 12 diapositivas para cliente no técnico | ① `presentacion_defensa.pdf` (≤ 12 diapositivas) ② Ensayo general realizado el 11/12 | M | 17 | Miguel / Fran | Pendiente |
| H14 | Como equipo queremos repartir preguntas de defensa para que todo el equipo intervenga | ① `plantilla_storytelling.md` y `guion_defensa.md` con reparto de voces ② Defensa oral el 14/12 con participación de los 5 integrantes | S | 17 | Todo el equipo | Pendiente |

## 3. Objetivo de cada sprint (Sprint Goal)
| Sprint | Duración | Objetivo (una frase medible) | Hito |
|---|---|---|---|
| 14 | 3 días | Cerrar el plan del proyecto (`F1_macro ≥ 0,80`), contrastar licencia `CC BY-SA 4.0` y obtener el baseline real sin fuga por hoja (`Dummy F1_macro = 0,482`) con los 11 ficheros entregados en GitHub. | día 1 brief y ficha · día 2 go / no-go · cierre lun 30/11 14:00 |
| 15 | 3 días | Entrenar y comparar ≥ 3 modelos de imagen sobre la partición por hoja, seleccionar el candidato en validación (`F1_macro ≥ 0,80`) y generar su mapa de calor `explicacion_modelo.png` (2×3). | último día (jue 3/12): modelo candidato |
| 16 | 3 días | Evaluar el candidato una sola vez en test, validar con fotos fuera de PlantVillage (`test_real/`), desplegar el demostrador con aviso «no fiarse / revisar» y cerrar memoria y model card. | último día (jue 10/12), 14:30: congelación |
| 17 | 2 días | Comunicar los resultados y límites del modelo a un cliente no técnico en ≤ 12 diapositivas con defensa equilibrada entre los 5 integrantes del equipo. | día 1 (vie 11/12) ensayo · día 2 (lun 14/12) defensa |

## 4. Ceremonias (dentro de las horas del sprint)
| Ceremonia | Cuándo | Qué se anota |
|---|---|---|
| Planning | Primeros 30 min | Objetivo del sprint, historias elegidas del backlog con responsable y capacidad del equipo |
| Daily (10 min) | Inicio de cada sesión | ¿Qué hice? ¿Qué haré hoy? ¿Qué me bloquea? (revisión de commits y ramas) |
| Review | Última hora | Qué se enseñó funcionando, feedback del docente/cliente y actualización del estado en el backlog |
| Retrospectiva (15 min) | Tras la review | 1 cosa que seguir haciendo, 1 que cambiar, 1 acción concreta verificable en el próximo sprint |

## 5. Retrospectivas (una fila por sprint)
| Sprint | Qué fue bien | Qué mejorar | **Acción concreta acordada** | ¿Se cumplió la acción del sprint anterior? |
|---|---|---|---|---|
| 14 | La rapidez y reproducibilidad de los cuadernos con las 2.152 fotos reales y la definición clara de la regla de incertidumbre («cuándo no fiarnos del modelo»). | Subir los commits de forma distribuida desde el inicio del sprint y verificar desde el primer día escalas (`[0, 1]`) y licencias en el origen. | Cada integrante subirá al menos un commit con su propia cuenta de GitHub antes del **miércoles 2/12 a las 18:00**, y ninguna pieza se dará por cerrada sin revisión de otro compañero. | — |
| 15 | | | | |
| 16 | | | | |

*La rúbrica premia la **mejora entre retrospectivas**: comprobad en cada retro si cumplisteis la acción anterior.*
