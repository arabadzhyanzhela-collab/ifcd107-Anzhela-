# Plan ético y registro de riesgos · Equipo 5 Green

**Proyecto:** ¿Hoja de papa sana o enferma, y cuándo no fiarnos del modelo? · **Responsable de IA responsable:** Cristina (rol de la ficha; por confirmar por el equipo) · **Versión vigente:** S15 (04/12/2026)

> Este documento actualiza el checklist de IA responsable del Sprint 1 para el proyecto final (requisito R6). Se rellenó en el Sprint 14, se revisa aquí al cierre del Sprint 15 y se cierra al final del Sprint 16 con evidencias. Cada respuesta se apoya en algo que se puede comprobar en el repositorio.

## Parte A · Checklist ético (versión proyecto final)
Estado: **✔** cumplido con evidencia · **◐** parcial · **✘** no cumplido · **n/a** no aplica. La columna S1 queda sin rellenar: el equipo debe copiar aquí sus respuestas del Sprint 1.

### A1. Propósito y proporcionalidad
| Pregunta | S1 | S14 | S15 | S16 | Evidencia |
|---|---|---|---|---|---|
| ¿Qué problema resolvemos y para quién? ¿Es necesario usar IA o basta una regla simple? | | ✔ | ✔ | | Ficha (2 y 3). La regla del verdor es el baseline (F1 macro 0,74); el candidato la mejora en 14,6 puntos |
| ¿Qué pasa si el modelo falla? ¿Quién sale perjudicado? | | ✔ | ✔ | | Dar por sana una hoja enferma retrasa el tratamiento (R-05); dar por enferma una sana hace perder una visita (R-04) |
| ¿Hay usos indebidos previsibles? ¿Qué **no** debe hacerse con el resultado? | | ◐ | ◐ | | No sirve para decidir un tratamiento sin que alguien mire la planta, ni para otras plantas (R-03). Pasa a la *model card* en el S16 |

### A2. Datos y privacidad (RGPD / LOPDGDD)
| Pregunta | S1 | S14 | S15 | S16 | Evidencia |
|---|---|---|---|---|---|
| ¿Hay **datos personales**? | | ✔ | ✔ | | No: fotos de hojas, sin personas, lugar ni fecha. Plan de datos (6) |
| ¿Base legal y finalidad claras? ¿Se informa a las personas? | | n/a | n/a | | No hay datos personales |
| ¿Datos sensibles? | | n/a | n/a | | No |
| ¿Se pueden reidentificar personas? | | n/a | n/a | | No |
| ¿Licencia de los datos compatible con el uso? ¿Se ha citado la fuente? | | ✔ | ✔ | | CC BY-SA 3.0, leída en la fuente por `descargar_datos.py`. Cita en el plan de datos (7). Las 5 fotos de internet sin licencia se retiraron (R-08) |
| ¿Se guardan datos de usuarios en el demostrador? | | n/a | n/a | | Se decide en el S16: la app no debe guardar las fotos que se suban |

### A3. Sesgo y equidad
| Pregunta | S1 | S14 | S15 | S16 | Evidencia |
|---|---|---|---|---|---|
| ¿Quién falta o está infrarrepresentado en los datos? | | ✔ | ✔ | | EDA (10): faltan el campo, las variedades canarias y otras enfermedades; solo 36 hojas sanas |
| ¿Hay variables proxy de atributos protegidos? | | n/a | n/a | | No hay personas. Sí hay un atajo parecido: el fondo de la foto delata la clase (R-01) |
| ¿Se ha medido el rendimiento **por subgrupos**? | | ◐ | ✔ | | `03_modelos.ipynb` (9): en validación reconoce el 73 % de las fotos sanas, el 99 % del tizón temprano y el 99 % del tardío |
| ¿Se han aplicado y evaluado medidas de mitigación? | | ◐ | ◐ | | Solo medidas de la hoja (evaluado, R-01). Dar más peso a las sanas (probado en 6 modelos del registro). Falta ajustar el corte en el S16 |

### A4. Transparencia y explicabilidad
| Pregunta | S1 | S14 | S15 | S16 | Evidencia |
|---|---|---|---|---|---|
| ¿El usuario sabe que interactúa con un sistema de IA? | | n/a | n/a | | Se cumple en el demostrador (S16) |
| ¿Se explica qué variables pesan y con qué límites? | | ✘ | ✔ | | `explicacion_modelo.png` y justificación (5): pesa sobre todo el verdor de la hoja |
| ¿Se muestra la **incertidumbre**? | | ◐ | ◐ | | Regla de «no fiarse» medida en validación; todavía no protege bien a las hojas sanas (R-07) |
| ¿Existe *model card*? | | ✘ | ✘ | | Sprint 16 |

### A5. Supervisión humana y robustez
| Pregunta | S1 | S14 | S15 | S16 | Evidencia |
|---|---|---|---|---|---|
| ¿Hay una persona que revisa las decisiones importantes y puede corregir? | | ✔ | ✔ | | El resultado es orientativo: decide quien cultiva o el técnico. Ficha (3) |
| ¿Qué ocurre con entradas fuera de distribución? | | ✘ | ✘ | | Sin medir: contesta «sana» o «enferma» a cualquier foto (R-02, R-03). Prueba en el S16 |
| ¿Se ha probado con datos reales distintos a los de entrenamiento? | | ✘ | ◐ | | Test de PlantVillage con hojas no vistas (una vez). Con fotos propias, pendiente (H9) |
| ¿Hay riesgo de sobreconfianza del usuario? ¿Cómo se avisa? | | ◐ | ◐ | | Aviso «no fiarse, revisar» y probabilidad visible; cortes por ajustar (R-07) |

### A6. Impacto y sostenibilidad
| Pregunta | S1 | S14 | S15 | S16 | Evidencia |
|---|---|---|---|---|---|
| ¿Impacto social, laboral o ambiental? | | ✔ | ✔ | | No sustituye a nadie: ordena qué revisar. Todo el Sprint 15 se ejecuta en un minuto en un portátil |
| ¿Se ha elegido el modelo más simple que cumple el objetivo? | | n/a | ✔ | | Regla de elección de `03_modelos.ipynb` (5): entre los empatados, el más simple (vecinos) |

## Parte B · Clasificación normativa preliminar
| Cuestión | Respuesta y justificación |
|---|---|
| ¿Trata datos personales? ¿De qué tipo? | No. Fotos de hojas de papa y medidas de color |
| Base legal / finalidad (si aplica) | No aplica |
| ¿Necesitaría una evaluación de impacto (EIPD)? | No: sin datos personales no hay tratamiento que evaluar. Si el demostrador guardara fotos con personas o ubicación, habría que revisarlo |
| **Nivel de riesgo AI Act** | **Mínimo.** Apoya una decisión agrícola sobre plantas; no decide sobre personas ni está en los usos de alto riesgo. A comprobar con el docente antes de cerrar en el S16 |
| Obligaciones que se derivan | Ninguna obligatoria. Por buena práctica: decir que la respuesta la da un modelo, enseñar la probabilidad y el aviso de «no fiarse», y documentar límites en la *model card* |
| ¿El sistema toma o apoya **decisiones sobre personas**? | No |

## Parte C · Registro de riesgos
**Probabilidad (P)** e **impacto (I)** de 1 (bajo) a 3 (alto). **Nivel = P × I:** 1-2 bajo · 3-4 medio · 6-9 alto. Los responsables van por rol hasta que el equipo confirme los nombres.

| ID | Riesgo (qué puede ir mal y a quién afecta) | Tipo | P | I | Nivel | Medida de mitigación | Responsable | Estado | **Cómo se evaluó la mitigación** |
|---|---|---|---|---|---|---|---|---|---|
| R-01 | **El fondo delata la clase.** En PlantVillage cada tanda de fotos tiene su mesa y su luz. Un modelo puede acertar sin mirar la hoja y fallar con cualquier otra foto | datos / modelo | 3 | 3 | 9 alto | Los modelos usan solo medidas de la hoja. Prueba fija con un modelo que solo ve el fondo (H3, H7) | Técnico | Mitigado en parte | `Bosque_solo_fondo` saca F1 macro 0,84 (AUC 0,94) sin ver la hoja: el atajo existe. El candidato no usa el fondo, y el tamaño de la hoja no delata nada (0,50). Queda un resto: la luz de cada tanda también cambia el brillo de la hoja |
| R-02 | **Laboratorio frente a campo.** Hojas sueltas sobre una mesa; en una finca canaria hay tierra, sombras y otras variedades. El agricultor recibiría respuestas peores de lo que dicen las cifras | datos / uso | 3 | 3 | 9 alto | Aviso en la demo de que solo vale para una hoja sobre fondo liso. Prueba con 5 a 10 fotos propias (H9) | IA responsable | Abierto | Sin evaluar. La prueba del 03/12 con 5 fotos de internet no cuenta: se retiraron por no tener licencia |
| R-03 | **No sabe decir «esto no es papa».** Contesta «sana» o «enferma» a cualquier foto, también con otra planta u otra enfermedad | uso | 3 | 2 | 6 alto | Aviso fijo en la demo. Prueba con fotos de otras plantas (H9) | IA responsable | Abierto | Sin evaluar |
| R-04 | **Muy pocas hojas sanas (36).** El modelo reconoce peor las sanas, y lo que se mide sobre ellas es poco seguro. Una hoja sana dada por enferma es una visita perdida | datos / modelo | 3 | 2 | 6 alto | F1 macro como métrica; acierto en sanas aparte; pruebas dando más peso a las sanas (H7). Conseguir más hojas sanas (H9, H10) | Datos | Abierto | En validación reconoce 75 de cada 100 sanas. En test, 11 de 16 fotos (4 hojas): F1 macro 0,86, pero con un intervalo de 0,49 a 0,98 |
| R-05 | **Hoja enferma dada por sana.** Retrasa el tratamiento y la plaga se extiende | uso | 2 | 3 | 6 alto | Vigilar el acierto en enfermas por separado y por enfermedad (H10). La respuesta es orientativa | Técnico | Mitigado en PlantVillage | Detecta 99 de cada 100 enfermas en validación y 281 de 284 en test. Tizón tardío, el más parecido a una hoja sana: 99 % en validación |
| R-06 | **Separar la hoja del fondo en una foto nueva.** El modelo necesita medidas solo de la hoja. PlantVillage trae el recorte hecho; el demostrador tendrá que hacerlo. Si lo hace mal, las medidas no valen | técnico | 3 | 3 | 9 alto | La app pide fondo liso y separa la hoja por color; antes de usarla se comprueba con fotos de PlantVillage que salen medidas parecidas a las del inventario (H11) | Técnico | Abierto | Sin evaluar: es la primera tarea técnica del Sprint 16 |
| R-07 | **El aviso de «no fiarse» da una confianza falsa.** Quien use la app puede fiarse de todo lo que no lleve aviso | uso | 2 | 2 | 4 medio | Enseñar siempre la probabilidad; ajustar los cortes de la regla con validación (H9) | IA responsable | Abierto | En validación avisa de 18 de los 53 fallos. Entre las fotos fiables falla el 1,9 %, pero entre las **sanas** que da por fiables falla el 23 % |
| R-08 | **Licencias mal atribuidas.** La licencia de PlantVillage estaba escrita de tres formas, ninguna correcta, y se usaron 5 fotos de internet sin licencia | legal | 2 | 2 | 4 medio | Licencia leída en la fuente por el script. Solo fotos propias o con licencia escrita | Datos | Mitigado | `descargar_datos.py` se detiene si la licencia de la fuente cambia. Las 5 fotos y sus resultados ya no están en el repositorio |
| R-09 | **Fuga entre fotos de la misma hoja (S16).** La primera versión del demostrador repartió el test por foto: las 431 fotos de test tenían su hoja en el entrenamiento, y las cifras (AUC 0,837; F1 0,602) salían infladas | modelo | 3 | 3 | 9 alto | Reparto por hoja (`data/particion_hojas.csv`) y comprobación `assert` en cuadernos y script | Técnico | Mitigado | Test por hoja: 300 fotos de 75 hojas, AUC 0,737; F1 macro 0,561 con el umbral 0,31. Detectado en la revisión del 11/12/2026 |
| R-10 | **Medidas en distinta escala entre entrenamiento y demostrador (S16).** El modelo se entrenó con valores 0-1 y la app daba 0-255: respondía 0,766 a cualquier hoja | técnico | 3 | 3 | 9 alto | Medidas en 0-255 al cargar el inventario; pruebas `tests/test_escala.py` que fallan si dos hojas reales opuestas reciben lo mismo | Técnico | Mitigado | Con fotos reales sanas da 0,22-0,25 y enfermas 0,52-0,94 (fotos vistas en entrenamiento; solo prueba que ya distingue) |

## Parte D · Cierre (final del Sprint 16)
- **Riesgos altos mitigados y evidencia:** R-09 (fuga entre fotos) y R-10 (escala) se corrigieron tras la revisión del 11/12/2026, con test por hoja y `tests/test_escala.py`. R-05 sigue mitigado (el demostrador acierta 254 de 284 fotos enfermas del test con el umbral 0,31).
- **Riesgos residuales que se aceptan y se comunican:** R-01 vuelve a estar abierto en parte, porque el demostrador usa medidas de la imagen completa (fondo incluido) al no poder recortar la hoja (R-06 no se cumplió); R-02 y R-03 siguen sin evaluar con fotos propias; con el umbral 0,31 hay 11 falsas alarmas en 16 fotos sanas del test (R-04, solo 4 hojas sanas).
- **Limitaciones y usos no permitidos:** ver `sprint-16/model_card.md`.
- Fecha y firmas del responsable de IA responsable y del equipo: *(pendiente)*
