# Descripción del Dataset de Transporte

## 1. Propósito

El dataset fue creado para desarrollar un ejercicio de aprendizaje automático no supervisado, utilizando el algoritmo K-Means para identificar agrupaciones de estaciones según sus características de conectividad, demanda estimada y ocupación.

El escenario está basado en la red ficticia de transporte desarrollada previamente en el proyecto AiTransporte.

## 2. Origen de los datos

Se construyó un conjunto de datos sintético debido a que no se dispone de registros reales de pasajeros y ocupación para la red propuesta.

La información se generó mediante Python, utilizando como referencia las ocho estaciones y las diez conexiones de nuestra red ficticia.

Los valores de pasajeros y ocupación son simulados y no representan mediciones reales de Cartagena ni de TransCaribe.

## 3. Estructura del dataset

El conjunto de datos contiene:

- 8 estaciones.
- 7 días de la semana.
- 3 periodos diarios: mañana, tarde y noche.
- 168 observaciones en total.
- 9 variables.

Cada observación representa una estación durante un día y un periodo específico.

## 4. Variables del dataset

| Variable | Descripción |
|---|---|
| estacion_id | Identificador de la estación. |
| estacion | Nombre de la estación. |
| dia | Día de la semana. |
| tipo_dia | Clasificación entre día laborable y fin de semana. |
| periodo | Mañana, tarde o noche. |
| conexiones | Número de conexiones disponibles en la estación. |
| tiempo_promedio_min | Tiempo promedio de las conexiones de la estación, en minutos. |
| pasajeros_estimados | Cantidad simulada de pasajeros. |
| ocupacion_pct | Porcentaje estimado de ocupación respecto a la capacidad de referencia. |

## 5. Método de generación de los datos

Los valores de pasajeros se calcularon tomando como referencia una demanda base para cada estación.

Posteriormente se aplicaron factores de variación según el periodo del día y el tipo de jornada, además de una pequeña variación aleatoria.

La ocupación se calculó mediante la relación entre pasajeros estimados y capacidad de referencia de cada estación:

**Ocupación (%) = (Pasajeros estimados / Capacidad de referencia) × 100**

Las conexiones disponibles y sus tiempos promedio se obtuvieron de la estructura de conexiones definida en AiTransporte.

Se estableció una semilla aleatoria para permitir que la generación de datos sea reproducible.

## 6. Variables utilizadas en K-Means

Para el entrenamiento del modelo se seleccionaron cuatro variables numéricas:

- conexiones.
- tiempo_promedio_min.
- pasajeros_estimados.
- ocupacion_pct.

Las variables categóricas de identificación, día y periodo se conservaron para facilitar la interpretación posterior de los resultados, pero no se utilizaron directamente en el cálculo de las agrupaciones.

Antes del entrenamiento se aplicó estandarización mediante StandardScaler para evitar que las diferencias de escala entre variables dominaran las distancias utilizadas por K-Means.

## 7. Validación de los datos

Se realizaron pruebas para comprobar:

- La existencia de las 168 observaciones esperadas.
- La presencia de las ocho estaciones.
- La cobertura de los siete días y tres periodos.
- La ausencia de valores faltantes.
- La ausencia de registros duplicados por estación, día y periodo.
- El tipo numérico de las variables utilizadas en el modelo.
- La validez positiva de los tiempos y cantidades registradas.

Las pruebas automatizadas se implementaron utilizando la biblioteca unittest de Python.

## 8. Limitaciones

El dataset es una simulación académica y no representa el comportamiento real de una red de transporte público.

Los valores de demanda, capacidad y ocupación se establecieron mediante supuestos para permitir la experimentación con técnicas de aprendizaje no supervisado.

Además, las variables de pasajeros y ocupación presentan una relación matemática, debido a que la segunda se calcula a partir de la primera y de la capacidad de referencia.

Por esta razón, los agrupamientos obtenidos deben interpretarse como resultados del escenario simulado y no como conclusiones sobre el transporte real de Cartagena.

## 9. Archivos relacionados

- `DatasetTransporte.csv`: contiene las observaciones generadas.
- `GetDataset.py`: genera el conjunto de datos sintético.
- `Main.py`: realiza la preparación de variables, el entrenamiento de K-Means y la evaluación de agrupamientos.
- `TestDataset.py`: contiene las pruebas automatizadas del dataset.
- `resultados/`: almacena los resultados y las visualizaciones obtenidas.