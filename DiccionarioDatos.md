# Diccionario de datos

## Descripción general


El dataset `DatasetTransporte.csv` contiene 168 observaciones sintéticas. Cada registro representa una estación de la red ficticia de AiTransporte durante un día y un periodo específico. Se consideran ocho estaciones, siete días de la semana y tres periodos diarios (mañana, tarde y noche).

Los datos se generaron con fines académicos. Los pasajeros estimados y la ocupación no son mediciones reales de Cartagena ni de TransCaribe.

## Diccionario de variables

| Variable | Tipo de dato | Unidad o valores | Descripción | Uso en K-Means |
|---|---|---|---|---|
| `estacion_id` | Categórica nominal | E1 a E8 | Código único de cada estación. | No se utiliza directamente. |
| `estacion` | Categórica nominal | Nombre de estación | Nombre asociado al identificador de la estación. | No se utiliza directamente. |
| `dia` | Categórica nominal | Lunes a domingo | Día de la semana de la observación. | No se utiliza directamente. |
| `tipo_dia` | Categórica nominal | Laborable / Fin de semana | Identifica si la observación corresponde a un día laborable o de fin de semana. | No se utiliza directamente. |
| `periodo` | Categórica | Mañana / Tarde / Noche | Franja del día a la que corresponde la observación. | No se utiliza directamente. |
| `conexiones` | Cuantitativa discreta | Número de conexiones | Cantidad de conexiones de la red asociadas a la estación. | Sí. |
| `tiempo_promedio_min` | Cuantitativa continua | Minutos | Promedio de los tiempos de las conexiones asociadas a la estación. | Sí. |
| `pasajeros_estimados` | Cuantitativa discreta | Pasajeros estimados | Cantidad simulada de pasajeros para la estación, día y periodo. | Sí. |
| `ocupacion_pct` | Cuantitativa continua | Porcentaje | Ocupación estimada calculada respecto a una capacidad de referencia de la estación. | Sí. |

## Procedencia y generación

- `estacion_id` y `estacion` se basan en las ocho estaciones ficticias definidas en el proyecto AiTransporte.
- `conexiones` y `tiempo_promedio_min` se derivan de las diez conexiones bidireccionales de la red ficticia y de sus tiempos registrados.
- `dia`, `tipo_dia` y `periodo` se establecen mediante el calendario y las franjas horarias definidas para la simulación.
- `pasajeros_estimados` se genera a partir de una demanda base por estación, ajustada mediante factores del periodo, del tipo de día y una variación aleatoria reproducible.
- `ocupacion_pct` se calcula a partir de los pasajeros estimados y de una capacidad de referencia asignada a cada estación.

## Consideraciones para el análisis

Las cuatro variables numéricas utilizadas por K-Means son `conexiones`, `tiempo_promedio_min`, `pasajeros_estimados` y `ocupacion_pct`. Antes del entrenamiento se estandarizan para reducir el efecto de las diferencias de escala.

Las columnas de identificación y contexto se conservan para describir e interpretar posteriormente las observaciones, pero no participan directamente en el cálculo de distancias del modelo.

La ocupación está relacionada matemáticamente con la cantidad de pasajeros, porque se calcula a partir de ella y de la capacidad de referencia. Por tanto, ambas variables no representan fuentes independientes de información.

## Limitaciones

El dataset es sintético y depende de los supuestos definidos en `GetDataset.py`. Permite practicar la preparación de datos y el agrupamiento no supervisado, pero no permite afirmar cómo se comporta el transporte público real de Cartagena.
