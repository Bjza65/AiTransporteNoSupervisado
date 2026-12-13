
# AiTransporte - Aprendizaje No Supervisado

## 1. Descripción del proyecto

Este proyecto aplica técnicas de aprendizaje automático no supervisado para identificar agrupaciones de observaciones relacionadas con una red ficticia de transporte público inspirada en Cartagena, Colombia.

Se utiliza el algoritmo K-Means para encontrar patrones según las características de conectividad, pasajeros estimados y ocupación de las estaciones.

## 2. Objetivo

Implementar un modelo de aprendizaje no supervisado en Python que permita identificar grupos de observaciones similares dentro de un conjunto de datos de transporte.

## 3. Dataset

Se utiliza un conjunto de datos sintético construido a partir de la red ficticia del proyecto AiTransporte.

Características generales:

- 8 estaciones.
- 10 conexiones.
- 3 servicios de transporte.
- 7 días de la semana.
- 3 periodos diarios.
- 168 observaciones.
- 9 variables.

Los datos de pasajeros y ocupación son simulados y no representan estadísticas reales de Cartagena ni de TransCaribe.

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
├── data/
├── resultados/
├── tests/
│   └── test_dataset.py
│
├── venv/
├── DatasetTransporte.csv
├── DescripcionDataset.md
├── GetDataset.py
├── Main.py
├── README.md
├── requirements.txt
└── .gitignore
```

La carpeta `venv/` es local y está excluida del repositorio mediante `.gitignore`.

## 6. Instalación y ejecución

### Crear entorno virtual

```bash
python -m venv venv
```

### Activar entorno virtual en Windows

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

### Ejecutar el modelo

```bash
python Main.py
```

### Ejecutar las pruebas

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

Se evalúan diferentes cantidades de grupos, entre K=2 y K=6, utilizando el coeficiente Silhouette como criterio de comparación.

## 8. Resultados

El modelo seleccionado permite identificar agrupaciones de observaciones según las características incluidas en el entrenamiento.

Los resultados y gráficos generados se almacenan en la carpeta `resultados/`.

## 9. Limitaciones

El dataset es sintético y fue construido con fines académicos.

Los resultados obtenidos permiten demostrar el funcionamiento de K-Means, pero no deben interpretarse como conclusiones sobre el comportamiento real del transporte público de Cartagena.

## 10. Equipo de trabajo

Proyecto académico desarrollado en equipo para la asignatura de Inteligencia Artificial.
