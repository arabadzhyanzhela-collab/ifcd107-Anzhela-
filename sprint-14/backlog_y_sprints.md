# Backlog, objetivos por sprint y evidencias Scrum

**Proyecto:** ¿Hoja de papa sana o enferma, y cuándo no fiarnos del modelo? (Brief 2) · **Product Owner:** el docente · **Scrum Master (rota):** Miguel (S14) → *(S15, S16 y S17: por confirmar por el equipo; la ficha, este backlog y los riesgos daban tres versiones distintas)*

> Requisito R9: tablero, backlog, planning / review / retro de cada sprint. Guardad **capturas o exportación** del tablero (o su enlace en el README) al final de cada sprint; si son ficheros, en una carpeta `scrum/` dentro de ese `sprint-NN/`.

## 1. Formato de historia de usuario
> **Como** [rol] **quiero** [acción / resultado] **para** [beneficio].
> **Criterios de aceptación:** ① … ② … · **Estimación:** S / M / L · **Responsable:** ___ · **Sprint:** 14 / 15 / 16 / 17

## 2. Backlog (14 historias)
Estado a 04/12/2026. Los responsables son los que el equipo tenía apuntados; hay que revisarlos junto con los roles.

| ID | Historia | Criterios de aceptación | Tam. | Sprint | Responsable | Estado |
|---|---|---|---|---|---|---|
| H1 | Como cliente quiero una pregunta con métrica para saber si el proyecto vale la pena | ① Ficha en `sprint-14/ficha_proyecto.md` ② Umbral escrito antes de ver resultados: F1 macro > 0,80, 15 puntos sobre el baseline y < 10 % de errores en los fiables | S | 14 | Anzhela | Hecho |
| H2 | Como responsable de datos quiero documentar fuente y licencia y automatizar la descarga | ① `plan_datos_licencias.md` con la licencia **CC BY-SA 3.0** leída en la fuente ② `descargar_datos.py` con versión fija, huella y comprobación de la licencia | S | 14 | Andrii | Hecho |
| H3 | Como equipo queremos un EDA con las fotos reales para conocer los datos y evitar fugas | ① `01_eda.ipynb` con informe de calidad ② Inventario de 2.152 fotos y 536 hojas en `data/` ③ Hallazgos: fotos repetidas por hoja y fondo que delata la clase | M | 14 | Cristina | Hecho |
| H4 | Como equipo queremos un baseline sin fuga por hoja para poder comparar | ① Reparto por hoja guardado en `data/particion_hojas.csv` ② `02_baseline.ipynb`: siempre «enferma» (F1 macro 0,49) y regla del verdor de la hoja (0,73) en validación ③ Primera regla de «no fiarse» | S | 14 | Cristina | Hecho |
| H5 | Como responsable de IA responsable quiero registrar riesgos éticos, RGPD y AI Act | ① `riesgos_eticos.md` con el checklist del S14 ② Al menos 5 riesgos propios con probabilidad, impacto, medida y responsable | S | 14 | Miguel | Hecho |
| H6 | Como equipo queremos cerrar la entrega del S14 con README, requisitos y autoevaluaciones | ① `README.md` y `requirements.txt` en la raíz ② 5 autoevaluaciones en `sprint-14/` | S | 14 | Fran / Anzhela | Hecho |
| H7 | Como equipo queremos al menos 3 modelos comparados con la misma validación por hoja, sin tocar el test | ① `03_modelos.ipynb` con 6 pliegues por hoja ② `registro.csv` con una fila por prueba y **al menos una de cada persona** ③ Lista de fugas contestada | L | 15 | Andrii / Cristina | Hecho en la versión de referencia; **falta que cada persona repita y firme su bloque** |
| H8 | Como equipo queremos una red neuronal comparada con el resto y una primera explicación del candidato | ① Red `MLPClassifier` con 3 semillas en el registro ② Candidato guardado con `metadatos.json` y `justificacion_candidato.md` ③ `explicacion_modelo.png` con la importancia por permutación | L | 15 | Miguel / Fran | Hecho en la versión de referencia. **Replanificada:** la red de imágenes con mapa de calor no se hizo (36 hojas sanas no dan para entrenarla); se sustituye por la red de tabla y la importancia por permutación |
| H9 | Como cliente quiero gráficos claros del error y una prueba fuera de PlantVillage | ① `04_evaluacion.ipynb` sin volver a elegir modelo ② Matriz de confusión y acierto por enfermedad ③ Prueba con 5 a 10 **fotos propias y con licencia clara** (las de internet se retiraron) | M | 16 | Miguel / Andrii | Pendiente |
| H10 | Como responsable ético quiero analizar sesgos y cerrar el registro de riesgos | ① Acierto por subgrupo (sana, tizón temprano, tizón tardío) ② Columna S16 y parte D de `riesgos_eticos.md` | M | 16 | Anzhela / Miguel | Pendiente |
| H11 | Como usuario quiero probar el modelo en un demostrador con aviso de incertidumbre | ① App con predicción, probabilidad y aviso «no fiarse, revisar» ② **Separa la hoja del fondo** en la foto nueva antes de medir (R-06) ③ Vídeo plan B | L | 16 | Fran / Cristina | Pendiente |
| H12 | Como cliente quiero una memoria técnica y una model card completas | ① `model_card.md` y `memoria_tecnica.pdf` ② Entrega congelada el 10/12 a las 14:30 | L | 16 | Cristina / Anzhela | Pendiente |
| H13 | Como equipo queremos una presentación de 12 diapositivas como máximo para un cliente no técnico | ① `presentacion_defensa.pdf` ② Ensayo general el 11/12 | M | 17 | Miguel / Fran | Pendiente |
| H14 | Como equipo queremos repartir las preguntas de la defensa para que todo el equipo intervenga | ① Guion con reparto de voces ② Defensa el 14/12 con las 5 personas | S | 17 | Todo el equipo | Pendiente |

Riesgos enlazados a historias: R-01 → H3 y H7 · R-02 y R-03 → H9 · R-04 → H7 y H10 · R-06 → H11.

## 3. Objetivo de cada sprint (Sprint Goal)
| Sprint | Duración | Objetivo (una frase medible) | Hito |
|---|---|---|---|
| 14 | 3 días | Cerrar el plan (métrica F1 macro y umbral escritos antes de medir), leer la licencia en la fuente y tener un baseline por hoja reproducible desde el README. | día 1 brief y ficha · día 2 go / no-go · cierre lun 30/11 |
| 15 | 3 días | Comparar al menos 3 familias de modelos y una red neuronal con los mismos 6 pliegues por hoja, elegir el candidato solo con validación (F1 macro > 0,80) y mirarlo en test una sola vez. | último día (jue 3/12): modelo candidato |
| 16 | 3 días | Evaluar el candidato sin volver a elegir, probarlo con fotos propias, montar el demostrador con el aviso «no fiarse» y cerrar memoria y model card. | último día (jue 10/12), 14:30: congelación |
| 17 | 2 días | Contar resultados y límites a un cliente no técnico en 12 diapositivas como máximo, con las 5 personas del equipo. | día 1 (vie 11/12) ensayo · día 2 (lun 14/12) defensa |

## 4. Ceremonias (dentro de las horas del sprint)
| Ceremonia | Cuándo | Qué se anota |
|---|---|---|
| Planning | Primeros 30 min | Objetivo del sprint, historias elegidas con responsable y capacidad del equipo |
| Daily (10 min) | Inicio de cada sesión | ¿Qué hice? ¿Qué haré hoy? ¿Qué me bloquea? |
| Review | Última hora | Qué se enseñó funcionando, comentarios del docente y estado del backlog |
| Retrospectiva (15 min) | Tras la review | 1 cosa que seguir haciendo, 1 que cambiar y 1 acción concreta que se pueda comprobar en el sprint siguiente |

## 5. Retrospectivas (una fila por sprint)
| Sprint | Qué fue bien | Qué mejorar | **Acción concreta acordada** | ¿Se cumplió la acción del sprint anterior? |
|---|---|---|---|---|
| 14 | La rapidez y reproducibilidad de los cuadernos con las 2.152 fotos reales y la definición clara de la regla de incertidumbre («cuándo no fiarnos del modelo»). | Subir los commits de forma distribuida desde el inicio del sprint y verificar desde el primer día escalas (`[0, 1]`) y licencias en el origen. | Cada integrante subirá al menos un commit con su propia cuenta de GitHub antes del **miércoles 2/12 a las 18:00**, y ninguna pieza se dará por cerrada sin revisión de otro compañero. | — |
| 15 | *(pendiente: la escribe el equipo)* | *(pendiente)* | *(pendiente)* | *(pendiente: ¿subió cada persona un commit propio antes del 2/12?)* |
| 16 | | | | |

*La rúbrica premia la **mejora entre retrospectivas**: comprobad en cada retro si cumplisteis la acción anterior.*
