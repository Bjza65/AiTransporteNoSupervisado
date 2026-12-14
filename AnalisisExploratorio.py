from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


BASE_DIR = Path(__file__).resolve().parent
ARCHIVO_DATASET = BASE_DIR / "DatasetTransporte.csv"
CARPETA_RESULTADOS = BASE_DIR / "resultados"
CARPETA_RESULTADOS.mkdir(exist_ok=True)


def cargar_datos():
    """Carga el dataset y comprueba que estén las columnas necesarias."""
    if not ARCHIVO_DATASET.exists():
        raise FileNotFoundError(
            f"No se encontró el dataset: {ARCHIVO_DATASET}"
        )

    datos = pd.read_csv(ARCHIVO_DATASET)

    columnas_requeridas = [
        "estacion", "dia", "periodo", "pasajeros_estimados",
        "ocupacion_pct", "conexiones", "tiempo_promedio_min"
    ]

    faltantes = [
        columna for columna in columnas_requeridas
        if columna not in datos.columns
    ]

    if faltantes:
        raise ValueError(f"Faltan columnas en el dataset: {faltantes}")

    return datos


def mostrar_resumen(datos):
    """Muestra estadísticas generales y promedios por estación y periodo."""
    print("\nRESUMEN DEL DATASET")
    print(f"Observaciones: {len(datos)}")
    print(f"Estaciones: {datos['estacion'].nunique()}")
    print(f"Valores faltantes: {datos.isnull().sum().sum()}")

    print("\nEstadísticas descriptivas:")
    columnas = [
        "conexiones", "tiempo_promedio_min",
        "pasajeros_estimados", "ocupacion_pct"
    ]
    print(datos[columnas].describe().round(2))

    print("\nPromedio de pasajeros por estación:")
    print(
        datos.groupby("estacion")["pasajeros_estimados"]
        .mean().sort_values(ascending=False).round(2)
    )

    print("\nPromedio de pasajeros por periodo:")
    print(
        datos.groupby("periodo")["pasajeros_estimados"]
        .mean().round(2)
    )


def generar_graficos(datos):
    """Guarda gráficos descriptivos en la carpeta resultados."""
    sns.set_theme(style="whitegrid")

    # Promedio de pasajeros por estación.
    plt.figure(figsize=(10, 6))
    orden = (
        datos.groupby("estacion")["pasajeros_estimados"]
        .mean().sort_values(ascending=False).index
    )
    sns.barplot(
        data=datos, x="estacion", y="pasajeros_estimados",
        order=orden, errorbar=None
    )
    plt.title("Promedio de pasajeros por estación")
    plt.xlabel("Estación")
    plt.ylabel("Pasajeros estimados")
    plt.xticks(rotation=35, ha="right")
    plt.tight_layout()
    plt.savefig(CARPETA_RESULTADOS / "AnalisisDemandaEstaciones.png", dpi=150)
    plt.close()

    # Promedio de pasajeros por periodo.
    plt.figure(figsize=(8, 5))
    orden_periodos = ["Mañana", "Tarde", "Noche"]
    sns.barplot(
        data=datos, x="periodo", y="pasajeros_estimados",
        order=orden_periodos, errorbar=None
    )
    plt.title("Promedio de pasajeros por periodo")
    plt.xlabel("Periodo")
    plt.ylabel("Pasajeros estimados")
    plt.tight_layout()
    plt.savefig(CARPETA_RESULTADOS / "AnalisisDemandaPeriodos.png", dpi=150)
    plt.close()

    # Distribución de la ocupación.
    plt.figure(figsize=(8, 5))
    sns.histplot(data=datos, x="ocupacion_pct", bins=15, kde=True)
    plt.title("Distribución de la ocupación estimada")
    plt.xlabel("Ocupación (%)")
    plt.ylabel("Frecuencia")
    plt.tight_layout()
    plt.savefig(CARPETA_RESULTADOS / "DistribucionOcupacion.png", dpi=150)
    plt.close()

    # Promedio de pasajeros por estación y periodo.
    tabla = datos.pivot_table(
        index="estacion", columns="periodo",
        values="pasajeros_estimados", aggfunc="mean"
    )
    tabla = tabla.reindex(columns=orden_periodos)

    plt.figure(figsize=(9, 6))
    sns.heatmap(tabla, annot=True, fmt=".0f", cmap="YlGnBu")
    plt.title("Pasajeros estimados por estación y periodo")
    plt.xlabel("Periodo")
    plt.ylabel("Estación")
    plt.tight_layout()
    plt.savefig(CARPETA_RESULTADOS / "DemandaEstacionPeriodo.png", dpi=150)
    plt.close()

    print("\nGráficos guardados en la carpeta resultados.")


def main():
    datos = cargar_datos()
    mostrar_resumen(datos)
    generar_graficos(datos)


if __name__ == "__main__":
    main()
