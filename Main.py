
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score

# Ruta de los datos
BASE_DIR = Path(__file__).resolve().parent
ARCHIVO = BASE_DIR / "DatasetTransporte.csv"
CARPETA_RESULTADOS = BASE_DIR / "resultados"

CARPETA_RESULTADOS.mkdir(exist_ok=True)

# 1. Cargar dataset
df = pd.read_csv(ARCHIVO)

print("Dataset cargado:", df.shape)
print("\nValores faltantes:")
print(df.isnull().sum())

# 2. Seleccionar variables numéricas
caracteristicas = [
    "conexiones",
    "tiempo_promedio_min",
    "pasajeros_estimados",
    "ocupacion_pct"
]

X = df[caracteristicas]

# 3. Variables
escalador = StandardScaler()
X_escalado = escalador.fit_transform(X)

# 4. Evaluar grupos
resultados = []

for k in range(2, 7):
    modelo = KMeans(
        n_clusters=k,
        n_init=10,
        random_state=42
    )

    etiquetas = modelo.fit_predict(X_escalado)

    silueta = silhouette_score(X_escalado, etiquetas)

    resultados.append({
        "k": k,
        "inercia": modelo.inertia_,
        "silueta": silueta
    })

    print(
        f"K={k} | "
        f"Inercia={modelo.inertia_:.2f} | "
        f"Silhouette={silueta:.3f}"
    )

# 5. Seleccionar el modelo
evaluacion = pd.DataFrame(resultados)

mejor_k = int(
    evaluacion.loc[evaluacion["silueta"].idxmax(), "k"]
)

print(f"\nCantidad de grupos seleccionada: {mejor_k}")

# 6. Entrenar el modelo definitivo
modelo_final = KMeans(
    n_clusters=mejor_k,
    n_init=10,
    random_state=42
)

df["grupo"] = modelo_final.fit_predict(X_escalado)

# 7. Resumen de los grupos
resumen = df.groupby("grupo")[caracteristicas].mean().round(2)

print("\nCaracterísticas promedio de cada grupo:")
print(resumen)

print("\nCantidad de observaciones por grupo:")
print(df["grupo"].value_counts().sort_index())

# 8. Guardar resultados
df.to_csv(
    CARPETA_RESULTADOS / "dataset_agrupado.csv",
    index=False,
    encoding="utf-8-sig"
)

evaluacion.to_csv(
    CARPETA_RESULTADOS / "evaluacion_modelos.csv",
    index=False
)

# 9. Ver grupos
plt.figure(figsize=(9, 6))

plt.scatter(
    df["pasajeros_estimados"],
    df["ocupacion_pct"],
    c=df["grupo"],
    cmap="viridis",
    alpha=0.75
)

plt.xlabel("Pasajeros estimados")
plt.ylabel("Ocupación (%)")
plt.title("Agrupamiento de estaciones mediante K-Means")
plt.colorbar(label="Grupo")
plt.tight_layout()

plt.savefig(
    CARPETA_RESULTADOS / "agrupamientos.png",
    dpi=150
)

plt.show()

print("\nProceso finalizado correctamente.")