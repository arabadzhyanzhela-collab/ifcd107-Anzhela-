# Ficha del proyecto · Equipo 5 Green

## 1\. Equipo y roles iniciales

- **Equipo:** 5 Green (Cristina, Miguel, Fran, Andri, Anzhela).  
- **Roles iniciales:** Scrum Master (Miguel), Responsable técnico (Fran), Responsable de datos (Andri), Responsable de IA responsable (Cristina) y Documentación/entrega (Anzhela), con rotación al cierre de cada sprint (S14 \-\> S15 \-\> S16 \-\> S17).

## 2\. Brief y pregunta de negocio

- **Brief elegido:** Salud de cultivos — Monitoreo de la salud de las plantas de papa o  patata (Solanum tuberosum ) (*«¿Hoja sana o enferma, y cuándo no fiarnos del modelo?»*).  
- **Pregunta de negocio (en una frase):Ayudamos al personal técnico y agricultor de papas canarias a priorizar qué parcelas o plantas revisar o tratar con un modelo que distingue hojas sanas y enfermas e indica cuándo no fiarse de la predicción, evaluado con ROC-AUC, F1_macro y revisión humana en casos dudosos frente a un baseline simple.

## 3\. Cliente y decisión

- **Cliente:** agricultor o responsable técnico del cultivo de la papa o  patata.  
- **Decisión que apoya:** decidir qué zonas del cultivo revisar o proteger y qué fotos enviar a inspección humana cuando haya dudas.  
- **Qué pasa hoy sin el modelo:** la inspección visual manual en parcela exige más tiempo y puede verse afectada por el volumen de plantas o cambios de luz.

## 4\. Datos

- **¿Es legal usarla? (Licencia):** Licencia: CC BY-SA 4.0 Universal (Dominio Público), que permite copiar, modificar y usar los datos sin restricciones. El repositorio de GitHub no incluye un archivo LICENSE estándar en la raíz, por lo que conviene dejar anotado en plan\_datos\_licencias.md que la licencia CC BY-SA 4.0 proviene de la declaración original de los autores y está verificada explícitamente en su distribución oficial de Mendeley Data  
- (*Creative Commons Attribution-ShareAlike 3.0*)&nbsp;  
- **Fuente :** Repositorio oficial publicado en GitHub por Sharada P. Mohanty ([https\://github.com/spMohanty/PlantVillage-Dataset.git](https://github.com/spMohanty/PlantVillage-Dataset.git)), basado en el proyecto abierto PlantVillage (Penn State University y EPFL; publicación de referencia: Hughes & Salathé, 2015, arXiv:1511.08060). Para nuestro proyecto se usa exclusivamente la carpeta de imágenes originales a color (raw/color).  
# Ficha del proyecto · Equipo 5 Green
- **Tamaño y periodo:** Tamaño y periodo: del total de 54.306 imágenes RGB de 14 cultivos en 38 categorías del repositorio, nuestro proyecto utiliza exclusivamente el subconjunto a color (raw/color) de hojas de papa o patata (2.152 imágenes correspondientes a 536 hojas físicas distintas de las clases Potato___healthy, Potato___Early_blight y Potato___Late_blight), reducidas a variable objetivo binaria (hoja_enferma: 0 sana [152 fotos / 36 hojas] / 1 enferma [2.000 fotos / 500 hojas]), junto con descriptores básicos de imagen (brillo, contraste, verdor), trazabilidad (origen), agrupador (clave_hoja) y huella md5. Solo datos reales: no se emplean datos sintéticos.
- **Límites:** `PlantVillage-Dataset` no recoge por sí solo todas las variedades de papa o patata ni las condiciones de niebla, viento o suelo de todas las islas; por eso es clave indicar cuándo no fiarse del modelo.

## 5\. Métrica y baseline

- **Métrica de negocio:** reducción del tiempo de criba visual y menor riesgo de actuar a ciegas en imágenes dudosas de papas canarias.  
- **Partición (fijada antes de evaluar): SEMILLA = 42. Al existir ~4 fotos por cada hoja física (clave_hoja), se aplica partición estratificada y agrupada por hoja (StratifiedGroupKFold) para evitar fuga de datos: 70 % entrenamiento (1.548 imágenes, 385 hojas) · 15 % validación (304 imágenes, 76 hojas) · 15 % test reservado (300 imágenes, 75 hojas) en Sprint 14 (02_baseline.ipynb), y partición 80 % entrenamiento (1.721 imágenes) · 20 % test cerrado (431 imágenes) con validación cruzada agrupada de 5 folds en Sprint 15.
Métricas técnicas: ROC-AUC como métrica principal de selección de modelos en Sprint 15, apoyada por F1_macro, Recall_sana y matriz de confusión para auditar el desequilibrio de clases (92,9 % enfermas vs. 7,1 % sanas).
Umbral de éxito y resultados alcanzados: superar claramente al baseline (ROC-AUC = 0.500), logrando con el candidato elegido (RandomForest_prof6_Agrupado) ROC-AUC = 0.840 ± 0.019 en validación cruzada agrupada y ROC-AUC = 0.815 en test cerrado. Debido al desbalanceo extremo real (solo 7,1 % sanas), el F1_macro con umbral estándar (0.50) se sitúa en ~0.48. En los casos marcados como fiables (probabilidad fuera de [0.35, 0.65], contraste >= 0.10 y 0.20 <= brillo <= 0.85) se busca mantener una tasa de error < 10 %.
Baselines evaluados: DummyClassifier (AUC = 0.500, F1_macro = 0.486), regla de umbral sobre verdor < 0.029 (F1_macro = 0.482) y Regresión Logística inicial (AUC = 0.716).

## 6\. Modelos previstos

Baselines (DummyClassifier y regla de verdor) y modelos tabulares comparados en Sprint 15 sobre brillo, contraste, verdor y origen: LogisticRegression (AUC = 0.716), MLPClassifier (AUC = 0.541), HistGradientBoosting (AUC = 0.814) y RandomForest con profundidad máxima 6 (candidato elegido: RandomForest_prof6_Agrupado, AUC CV = 0.840, AUC Test = 0.815).

## 7\. Demostrador previsto

- **Tecnología:** aplicación sencilla en Python/Colab/interfaz ligera para subir una foto de hoja de papa, ver `sana` o `enferma` y mostrar un aviso claro de «no fiarse / revisar» si la confianza o el contraste son bajos.

## 8\. Riesgos y mitigación

- **No distingue si la imagen no es de patata:** Al ser un clasificador binario (`sana`/`enferma`), responderá igualmente ante otra planta. *Mitigación:* probar con 5–10 imágenes de otras plantas en S16, documentar el comportamiento y mostrar aviso obligatorio en la demo que solo vale para patatas..  
- **Baja calidad visual o niebla/sombra en parcela:** comprobar contraste/confianza y activar `no_fiarse` para revisión humana.  
- **Diferencia entre imágenes de referencia y variedades de papa o  patata:** documentar el límite de dominio y validar con muestras de otras clases de papa o patata.  
- **Desequilibrio entre clases:** Desequilibrio extremo entre clases (92,9 % enfermas vs. 7,1 % sanas): penaliza el F1_macro (~0.48) pese al buen ROC-AUC (0.815). Mitigación: usar partición estratificada agrupada por hoja (clave_hoja), reportar F1_macro y Recall_sana con transparencia y aplicar ajuste de umbral en S16.
  
- **Clasificación preliminar AI Act / RGPD:** sin datos personales de personas; sistema de apoyo con supervisión humana ante dudas y transparencia sobre sus límites.

## 9\. Backlog y objetivos por sprint

- **Sprint 14:** cerrar ficha de patatas, plan de datos y licencias (`PlantVillage-Dataset`), `01_eda.ipynb`, `02_baseline.ipynb`, backlog, plan ético y repositorio.  
- **Sprint 15:** entrenar y comparar al menos 3 modelos (incluida red neuronal) y registrar experimentos.  
- **Sprint 16:** evaluación con gráficos, análisis de cuándo no fiarnos, demostrador y memoria técnica.  
- **Sprint 17:** presentación (≤ 12 diapositivas), ensayo y defensa oral de todo el equipo.

&nbsp;
