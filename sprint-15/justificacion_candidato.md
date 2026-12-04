# Justificación del candidato · ¿Hoja de papa sana o enferma? · Equipo 5 Green

**Responsable:** versión de referencia del docente, hecha con IA (el equipo debe revisarla y firmarla) · **Fecha:** 04/12/2026 · **Partición:** por hoja, guardada en `data/particion_hojas.csv` (6 pliegues de validación y un test apartado) · **Métrica:** F1 macro, de 0 a 1 (más es mejor) · **Datos:** huella `3ef955b5`

## 1. Tabla comparativa (validación en 6 pliegues por hoja, sin usar el test)
Cada modelo se entrena 6 veces. Cada vez, un trozo de hojas que no ha visto hace de validación. Todos usan las mismas tres medidas de color de la hoja.

| Modelo | F1 macro medio ± desv. | De 100 sanas reconoce | De 100 enfermas detecta | AUC | Tiempo | Explicabilidad | Comentario |
|---|---|---|---|---|---|---|---|
| Baseline: siempre «enferma» | 0,481 ± 0,004 | 0 | 100 | 0,500 | < 1 s | Total | El suelo (fila 1 del registro) |
| Baseline: regla del verdor | 0,742 ± 0,028 | 74 | 92 | 0,940 | 2 s | Total: un corte | El punto de partida que hay que batir |
| Regresión logística | 0,805 ± 0,055 | 57 | 98 | 0,974 | < 1 s | Alta: un peso por medida | Se deja muchas sanas |
| Árbol de 3 preguntas | 0,822 ± 0,081 | 66 | 98 | 0,954 | < 1 s | Alta: se puede dibujar | Muy irregular entre pliegues |
| Bosque aleatorio (más peso a las sanas, hojas de 2) | 0,882 ± 0,033 | 80 | 98 | 0,975 | 3 s | Media | Empata con el candidato |
| Boosting (ritmo lento) | 0,884 ± 0,027 | 75 | 99 | 0,968 | 1 s | Media | Empata con el candidato |
| Red neuronal (MLP, 3 semillas) | 0,892 a 0,901 (± hasta 0,038) | 78 a 82 | 99 | 0,984 | 2 a 3 s | Baja | **La mejor media**, pero empata con el candidato |
| **15 vecinos más cercanos (candidato)** | **0,888 ± 0,038** | **75** | **99** | 0,962 | < 1 s | Alta: se enseñan las 15 hojas más parecidas | **Candidato** |

Ajustes probados solo con validación (todos en `registro.csv`): peso de las sanas en logística, árbol, bosque y boosting; regularización de la logística (C de 0,1 y 10); profundidad y tamaño de hoja del bosque; profundidad y ritmo del boosting; tamaño de la red; 5, 15 y 30 vecinos. El registro tiene 28 filas: 23 legítimas y 5 marcadas «NO CANDIDATO».

## 2. Por qué este modelo, y si la diferencia puede ser ruido
- **La mejor media es la de la red neuronal (0,901 ± 0,029), pero la diferencia con otros ocho modelos es ruido.** Con 6 pliegues y unas 5 hojas sanas por pliegue, las notas se mueven unas 3 centésimas de un pliegue a otro. Todo lo que quede a menos de eso del mejor (0,872 o más) se cuenta como empate: las cuatro redes, vecinos con 5 y con 15, dos boosting y un bosque.
- **Entre los empatados se elige el más simple de explicar.** La regla estaba escrita antes de mirar la tabla (apartado 5 del cuaderno). El más simple es el de vecinos: para cada foto busca las 15 hojas del entrenamiento que más se le parecen y dice lo que diga la mayoría. Con 15 vecinos ordena mejor que con 5 (AUC 0,962 frente a 0,950).
- **Qué se pierde por no elegir la red:** 1,3 centésimas de F1 macro (la red gana en 5 de los 6 pliegues, por poco), algo de finura al ordenar las fotos (AUC 0,984 frente a 0,962) y, según la semilla, entre 3 y 7 hojas sanas reconocidas más de cada 100. Si en el Sprint 16 se necesitan probabilidades más finas para el aviso de «no fiarse», la red es la alternativa.
- **Frente a los modelos simples no es ruido:** el candidato gana a la regla del verdor y a la regresión logística en los 6 pliegues (15 y 8 centésimas de media).

## 3. Coste y beneficio
- **Beneficio:** el F1 macro sube de 0,742 (regla del verdor) a 0,888. La mejora está en las hojas enfermas: la regla deja escapar 8 de cada 100 y el candidato 1 de cada 100. En las sanas no mejora: los dos reconocen unas tres de cada cuatro.
- **Umbral de éxito de la ficha, punto por punto:**
  1. F1 macro por encima de 0,80: **sí** (0,888; ningún pliegue baja de 0,82).
  2. Al menos 15 puntos sobre el baseline: **sí** sobre «siempre enferma» (40,7 puntos); sobre la regla del verdor se queda en **14,6 puntos, a 0,4 del umbral**.
  3. Menos de un 10 % de errores entre los casos fiables: **sí** en total (1,9 %), pero **no para las hojas sanas** (apartado 7).
- **Coste:** entrena en menos de un segundo y el fichero pesa 123 KB (guarda las medidas de las 1.852 fotos de entrenamiento, no las fotos). No necesita equipo especial.
- **El coste que no se ve:** el modelo necesita las medidas **solo de la hoja**. En PlantVillage la hoja ya viene separada del fondo; con una foto nueva habrá que separarla antes (riesgo R-06). Sin eso el modelo no se puede usar.

## 4. Resultado en test, mirado **una sola vez** después de elegir
Test: 300 fotos de 75 hojas que ningún modelo había visto. Solo 16 fotos sanas, de 4 hojas.

| | F1 macro | Sanas reconocidas | Enfermas detectadas | AUC |
|---|---|---|---|---|
| Candidato (15 vecinos) | **0,860** | 11 de 16 | 281 de 284 | 0,919 |
| Baseline (regla del verdor) | 0,714 | 14 de 16 | 256 de 284 | 0,936 |

- El candidato saca 0,860, algo menos que en validación (0,888 ± 0,038) y dentro de lo que se mueve de un pliegue a otro. Sigue por encima de 0,80 y del baseline.
- **El margen es muy grande.** Con solo 4 hojas sanas, el intervalo del 95 % va de 0,49 a 0,98. El test confirma que el modelo detecta las enfermas; **no permite afirmar cuántas sanas reconoce**.
- En este test la regla reconoce más fotos sanas que el candidato (14 frente a 11) y a cambio deja escapar 28 enfermas (el candidato, 3). Tres fotos sanas de diferencia son menos de una hoja: no se puede concluir nada.
- No se ha vuelto a elegir con este resultado.

## 5. Primera explicación (`explicacion_modelo.png`)
Importancia por permutación, calculada en la validación de cada pliegue (el test no se usa). **El modelo se apoya sobre todo en el verdor de la hoja:** si se desordena, el F1 macro cae 0,37. Después va el contraste de la hoja (0,15) y, muy por detrás, el brillo (0,06). Tiene sentido: el tizón vuelve parda la hoja y le hace manchas. El gráfico dice qué medidas usa el modelo, **no** que sean la causa de la enfermedad, y no dice nada de lo que el modelo no ve: si la foto es de otra planta, las medidas se calculan igual.

## 6. Hipótesis de por qué gana, contrastada (extra)
**Hipótesis:** gana a la logística porque la frontera entre sana y enferma no es una línea recta: una hoja sana es verde y además tiene un contraste y un brillo normales. **Contraste** (predicciones de validación, por tipo de hoja):

| Tipo de hoja | Fotos | Acierto de la regla del verdor | Acierto de la logística | Acierto del candidato |
|---|---|---|---|---|
| Sana | 136 | 73 % | 56 % | 74 % |
| Tizón temprano | 860 | 99 % | 99 % | 99 % |
| Tizón tardío | 856 | 85 % | 98 % | 99 % |

**Se confirma a medias.** El candidato reconoce muchas más sanas que la logística (74 % frente a 56 %). Pero no reconoce más sanas que la simple regla del verdor: lo que gana frente a la regla es que deja de confundir el tizón tardío con una hoja sana (del 85 % al 99 %). **El punto débil son las hojas sanas: una de cada cuatro se da por enferma.**

## 7. Lo que no sabemos
- **Cuántas hojas sanas reconoce de verdad.** Solo hay 36 hojas sanas en total y 4 en el test.
- **Si funciona fuera de PlantVillage.** No se ha probado con ninguna foto propia. Las 5 fotos de internet del Sprint 14 se retiraron por no tener licencia.
- **Si la separación de hoja y fondo que haga el demostrador dará medidas parecidas** a las de PlantVillage (R-06).
- **Cuánto queda del atajo del fondo.** Un modelo que solo ve el fondo saca F1 macro 0,84 (`Bosque_solo_fondo`). El candidato no ve el fondo, pero la luz de cada tanda de fotos también cambia el brillo de la hoja.
- **El aviso de «no fiarse» no protege todavía a las hojas sanas.** Marca el 2,5 % de las fotos y avisa de 18 de los 53 fallos. Entre las fotos que da por fiables falla el 1,9 %, pero entre las **sanas** que da por fiables falla el 23 %.

## 8. Uso de la IA
- **Qué se pidió:** en esta versión de referencia, todo: el código de los tres cuadernos y la redacción de los documentos se generaron con un asistente de IA por encargo del docente. Todas las filas del registro lo llevan en `notas`.
- **Qué se revisó:** los tres cuadernos se ejecutaron dos veces desde cero y dieron las mismas cifras; las cifras de este documento son las de la celda «Cifras para la justificación»; la licencia se leyó en la fuente. **Falta la revisión del equipo:** que cada persona ejecute su bloque y sepa explicar cada línea.
- **Qué se cambió y los fallos de la IA que se vieron:**
  - **La red con parada temprana.** La primera red que escribió la IA llevaba `early_stopping=True` y sacaba F1 macro 0,50, como no saber nada. No era que la red no sirviera: la parada temprana aparta un trozo del entrenamiento y, con tan pocas sanas, deja de aprender antes de reconocerlas. Sin ella sube a 0,90. La prueba está en el registro como «NO CANDIDATO».
  - **Una fuga que la IA dio por segura y no apareció.** Se esperaba que validar por foto en vez de por hoja inflara mucho la nota. No: 0,863 por foto frente a 0,865 por hoja. Con solo tres medidas de color el modelo no puede memorizar cada hoja. El reparto por hoja se mantiene porque es el correcto.
  - **«Con la semilla basta».** No: el mismo código reparte las hojas distinto según la versión de scikit-learn. Por eso el reparto está guardado en un fichero.
- **Un límite de la explicación:** la importancia por permutación mide cuánto usa el modelo cada medida, no si esa medida es la causa. Y el verdor y el brillo cambian a la vez con la luz, así que parte del peso de uno puede ser del otro.

---
## Revisión con la rúbrica

**Revisado por:** *(pendiente: una persona del equipo que no haya escrito esta parte)* · **Fecha:** *(pendiente)*

| Criterio | Nivel (1–4) | Prueba: una frase de lo que has comprobado |
|---|---|---|
| Corrección técnica | *(pendiente)* | |
| Reproducibilidad | *(pendiente)* | |
| Análisis y comunicación al cliente | *(pendiente)* | |
| IA responsable | *(pendiente)* | |

**Lo primero que mejoraríamos:** *(pendiente)*

Para quien revise, lo que ya se comprobó al preparar esta versión y lo que falta:
- **Comprobado:** el cuaderno se ejecuta de arriba abajo desde un clon limpio y repite las cifras; el *baseline* es la fila 1 del registro; las 28 filas llevan huella de datos, semilla y tiempo; el test aparece una sola vez, después de elegir.
- **Falta (lo tiene que hacer el equipo):** al menos una fila del registro firmada por cada persona; *commits* de personas distintas; las hojas de autoevaluación, que son las de la entrega anterior y hablan del modelo antiguo.
