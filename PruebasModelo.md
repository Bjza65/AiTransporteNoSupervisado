# Pruebas y resultados del modelo de aprendizaje no supervisado

## 1. Objetivo de las pruebas

Las pruebas se realizaron para verificar la consistencia del conjunto de datos y comprobar el funcionamiento del modelo de agrupamiento K-Means desarrollado para el proyecto.

Se utilizaron pruebas automatizadas con la biblioteca unittest y pruebas funcionales mediante la ejecución del programa principal.

## 2. Pruebas de validación del dataset

Se implementaron siete pruebas automatizadas en el archivo `TestDataset.py`.

| Prueba | Descripción | Resultado |
|---|---|---|
| Cantidad de observaciones | Verifica que existan 168 registros. | Aprobada |
| Cantidad de estaciones | Comprueba que estén registradas las ocho estaciones. | Aprobada |
| Días y periodos | Verifica los siete días y los tres periodos establecidos. | Aprobada |
| Registros duplicados | Comprueba que no existan registros repetidos por estación, día y periodo. | Aprobada |
| Valores faltantes | Verifica que no existan datos nulos o faltantes. | Aprobada |
| Variables numéricas | Comprueba que las cuatro variables utilizadas por K-Means tengan formato numérico. | Aprobada |
| Valores positivos | Verifica que las conexiones, tiempos, pasajeros y ocupación sean mayores que cero. | Aprobada |

**Resultado:** las siete pruebas se ejecutaron correctamente, sin errores.

## 3. Pruebas funcionales del modelo

Se ejecutó el archivo `Main.py` para comprobar las diferentes etapas del proceso:

1. Carga del dataset desde el archivo CSV.
2. Revisión de valores faltantes.
3. Selección de las variables numéricas.
4. Estandarización de las características mediante StandardScaler.
5. Entrenamiento de diferentes modelos K-Means.
6. Evaluación mediante inercia y coeficiente Silhouette.
7. Selección del modelo con mejor coeficiente Silhouette dentro del rango evaluado.
8. Generación de los resultados y la visualización de los agrupamientos.

La ejecución finalizó correctamente y los resultados fueron almacenados en la carpeta `resultados`.

## 4. Evaluación de diferentes cantidades de grupos

Se evaluaron cinco configuraciones de K-Means, utilizando cantidades de grupos entre dos y seis.

| Cantidad de grupos (K) | Inercia | Silhouette |
|---:|---:|---:|
| 2 | 414.19 | 0.429 |
| 3 | 241.54 | 0.456 |
| 4 | 182.07 | 0.433 |
| 5 | 140.39 | 0.417 |
| 6 | 108.95 | 0.459 |

El modelo seleccionó seis grupos porque esta configuración obtuvo el mayor coeficiente Silhouette entre las alternativas evaluadas.

El valor obtenido fue 0.459, lo que indica una separación moderada entre los grupos encontrados.

## 5. Resultados de los agrupamientos

La distribución de las 168 observaciones fue la siguiente:

| Grupo | Observaciones |
|---:|---:|
| 0 | 50 |
| 1 | 24 |
| 2 | 21 |
| 3 | 35 |
| 4 | 18 |
| 5 | 20 |
| **Total** | **168** |

Los resultados muestran diferencias en las características promedio de pasajeros, ocupación y conectividad de los grupos.

Los identificadores de los grupos son asignados por el algoritmo y no representan categorías previamente establecidas.

## 6. Archivos de resultados

Durante la ejecución se generaron los siguientes archivos:

- `resultados/dataset_agrupado.csv`: contiene los registros originales y el grupo asignado por K-Means.
- `resultados/evaluacion_modelos.csv`: contiene los valores de inercia y Silhouette para cada configuración evaluada.
- `resultados/agrupamientos.png`: presenta una visualización de los grupos obtenidos.

## 7. Conclusiones de las pruebas

Las pruebas automatizadas confirmaron que el dataset cumple las condiciones estructurales establecidas para el proyecto.

La ejecución funcional permitió comprobar que el modelo K-Means puede procesar los datos, generar agrupaciones y producir resultados interpretables.

La configuración de seis grupos obtuvo el mayor coeficiente Silhouette entre las alternativas evaluadas.

Finalmente, se debe tener en cuenta que los resultados corresponden a un ejercicio académico realizado con datos sintéticos. Por lo tanto, permiten demostrar el funcionamiento del aprendizaje no supervisado, pero no representan conclusiones sobre el comportamiento real del transporte público de Cartagena.

## 8. Prueba del análisis exploratorio

Se ejecutó el archivo `AnalisisExploratorio.py` para comprobar el funcionamiento del análisis exploratorio de datos.

Durante la ejecución se verificaron las estadísticas descriptivas del dataset y se generaron cuatro visualizaciones:

- `AnalisisDemandaEstaciones.png`: promedio de pasajeros por estación.
- `AnalisisDemandaPeriodos.png`: promedio de pasajeros por periodo del día.
- `DistribucionOcupacion.png`: distribución de los porcentajes de ocupación.
- `DemandaEstacionPeriodo.png`: comportamiento de pasajeros por estación y periodo.

La ejecución finalizó correctamente y los gráficos se almacenaron en la carpeta `resultados/`.

Esta prueba permitió complementar el análisis del modelo K-Means mediante una exploración previa de las características del dataset.

## 9. Resultado de la integración

Después de incorporar los aportes de los integrantes del equipo, se comprobó el funcionamiento del análisis exploratorio y la generación de sus visualizaciones.

Los módulos complementarios permiten documentar las variables del dataset y examinar sus características antes del proceso de agrupamiento.