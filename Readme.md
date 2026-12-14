
# AiTransporte - Aprendizaje No Supervisado

## 1. Descripción del proyecto

Proyecto académico de inteligencia artificial que aplica técnicas de aprendizaje no supervisado para identificar agrupaciones de observaciones relacionadas con una red ficticia de transporte público inspirada en Cartagena, Colombia.

Se utiliza el algoritmo K-Means para encontrar patrones según las características de conectividad, demanda estimada y ocupación de las estaciones.

## 2. Objetivo

Desarrollar un modelo de aprendizaje automático no supervisado que permita identificar grupos de observaciones similares dentro de un conjunto de datos de transporte.

## 3. Dataset

Se construyó un conjunto de datos sintético basado en la red ficticia del proyecto AiTransporte.

Características:

- 8 estaciones.
- 10 conexiones bidireccionales.
- 3 servicios de transporte.
- 7 días de la semana.
- 3 periodos diarios.
- 168 observaciones.
- 9 variables.

Los datos de pasajeros y ocupación son simulados y no representan mediciones reales de Cartagena ni de TransCaribe.

## 4. Tecnologías utilizadas

- Python
- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- Seaborn

## 5. Estructura del proyecto

```text
AiTransporteNoSupervisado/
│
├── resultados/
│   ├── agrupamientos.png
│   ├── dataset_agrupado.csv
│   ├── evaluacion_modelos.csv
│   ├── AnalisisDemandaEstaciones.png
│   ├── AnalisisDemandaPeriodos.png
│   ├── DistribucionOcupacion.png
│   └── DemandaEstacionPeriodo.png
│
├── tests/
│   └── TestDataset.py
│
├── venv/
│
├── DatasetTransporte.csv
├── GetDataset.py
├── Main.py
├── AnalisisExploratorio.py
├── DescripcionDataset.md
├── DiccionarioDatos.md
├── PruebasModelo.md
├── README.md
├── requirements.txt
└── .gitignore
```

La carpeta `venv/` corresponde al entorno virtual local y está excluida del repositorio mediante `.gitignore`.

## 6. Instalación y ejecución

### Crear el entorno virtual

```bash
python -m venv venv
```

### Activar en Windows

```powershell
.\venv\Scripts\Activate
```

### Instalar dependencias

```bash
pip install -r requirements.txt
```

### Generar el dataset

```bash
python GetDataset.py
```

### Ejecutar el análisis exploratorio

```bash
python AnalisisExploratorio.py
```

### Ejecutar el modelo K-Means

```bash
python Main.py
```

### Ejecutar las pruebas automatizadas

```bash
python -m unittest discover -s tests -v
```

## 7. Metodología

El desarrollo comprende las siguientes etapas:

1. Generación de un dataset sintético.
2. Exploración y validación de los datos.
3. Selección de variables numéricas.
4. Estandarización mediante StandardScaler.
5. Entrenamiento del modelo K-Means.
6. Evaluación mediante inercia y coeficiente Silhouette.
7. Interpretación y visualización de los agrupamientos.

Se evaluaron diferentes cantidades de grupos, desde K=2 hasta K=6. La configuración seleccionada fue K=6, con un coeficiente Silhouette de 0.459.

## 8. Análisis exploratorio

Se desarrolló un módulo complementario para examinar las características del dataset antes del entrenamiento.

Este análisis presenta estadísticas descriptivas y cuatro visualizaciones:

- Promedio de pasajeros por estación.
- Promedio de pasajeros por periodo.
- Distribución de la ocupación.
- Demanda por estación y periodo.

Los resultados gráficos se almacenan en la carpeta `resultados/`.

## 9. Resultados

El modelo identificó seis agrupaciones a partir de las cuatro variables numéricas seleccionadas:

- Número de conexiones.
- Tiempo promedio de conexión.
- Pasajeros estimados.
- Porcentaje de ocupación.

Se generaron archivos con las observaciones agrupadas, la evaluación de diferentes configuraciones y las visualizaciones correspondientes.

## 10. Pruebas

Se implementaron siete pruebas automatizadas con unittest para verificar la estructura, integridad y consistencia del dataset.

Las siete pruebas finalizaron correctamente.

También se verificó la ejecución del modelo y del análisis exploratorio después de integrar los aportes de los integrantes del equipo.

Los resultados detallados se encuentran en `PruebasModelo.md`.

## 11. Documentación

- `DescripcionDataset.md`: explica el origen, generación y limitaciones de los datos.
- `DiccionarioDatos.md`: describe las variables del dataset.
- `PruebasModelo.md`: documenta las validaciones y resultados.
- `AnalisisExploratorio.py`: realiza el análisis descriptivo y genera visualizaciones.
- `GetDataset.py`: genera el dataset sintético.
- `Main.py`: implementa el proceso de agrupamiento K-Means.

## 12. Limitaciones

El dataset es sintético y fue construido con fines académicos.

Los resultados permiten demostrar la aplicación del aprendizaje no supervisado, pero no representan conclusiones sobre el comportamiento real del transporte público de Cartagena.

La selección de seis grupos corresponde al mayor Silhouette obtenido entre las configuraciones evaluadas y no demuestra que sea la única agrupación posible o la estructura real de la red.

## 13. Equipo de trabajo

Proyecto desarrollado colaborativamente por un equipo de tres estudiantes para la asignatura de Inteligencia Artificial.

El historial del repositorio Git registra los aportes realizados por los integrantes mediante ramas, commits y Pull Requests.
