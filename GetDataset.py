
import pandas as pd
import random

# Reproducir datos en cada pasada
random.seed(42)

# Estaciones de la red de transporte
estaciones = {
    "E1": {"nombre": "Centro Histórico", "pasajeros": 800, "capacidad": 1000},
    "E2": {"nombre": "Bocagrande", "pasajeros": 720, "capacidad": 950},
    "E3": {"nombre": "Manga", "pasajeros": 430, "capacidad": 700},
    "E4": {"nombre": "Getsemaní", "pasajeros": 380, "capacidad": 650},
    "E5": {"nombre": "Castillo San Felipe", "pasajeros": 700, "capacidad": 950},
    "E6": {"nombre": "Pie de la Popa", "pasajeros": 330, "capacidad": 600},
    "E7": {"nombre": "Crespo", "pasajeros": 640, "capacidad": 900},
    "E8": {"nombre": "Marbella", "pasajeros": 280, "capacidad": 550}
}

# Conexiones de AiTransporte.
conexiones = [
    ("E1", "E2", 5), ("E1", "E4", 7),
    ("E2", "E3", 4), ("E2", "E5", 4),
    ("E3", "E6", 6), ("E4", "E5", 3),
    ("E5", "E6", 5), ("E5", "E7", 5),
    ("E6", "E8", 4), ("E7", "E8", 6)
]

# Calculo de conexiones y tiempo por estación.
conectividad = {codigo: [] for codigo in estaciones}

for origen, destino, tiempo in conexiones:
    conectividad[origen].append(tiempo)
    conectividad[destino].append(tiempo)

# Condiciones para la simulación.
dias = ["Lunes", "Martes", "Miércoles", "Jueves",
        "Viernes", "Sábado", "Domingo"]

periodos = {
    "Mañana": 1.00,
    "Tarde": 1.15,
    "Noche": 0.62
}

factor_dia = {
    "Lunes": 1.00, "Martes": 1.00,
    "Miércoles": 1.00, "Jueves": 1.00,
    "Viernes": 1.10, "Sábado": 0.85,
    "Domingo": 0.70
}

registros = []

# Generar una observación por estación, día y periodo.
for codigo, datos in estaciones.items():
    for dia in dias:
        for periodo, factor_periodo in periodos.items():

            variacion = random.uniform(0.92, 1.08)

            pasajeros = round(
                datos["pasajeros"]
                * factor_periodo
                * factor_dia[dia]
                * variacion
            )

            ocupacion = round(
                pasajeros / datos["capacidad"] * 100, 1
            )

            tiempos = conectividad[codigo]

            registros.append({
                "estacion_id": codigo,
                "estacion": datos["nombre"],
                "dia": dia,
                "tipo_dia": "Fin de semana" if dia in ["Sábado", "Domingo"] else "Laborable",
                "periodo": periodo,
                "conexiones": len(tiempos),
                "tiempo_promedio_min": round(sum(tiempos) / len(tiempos), 2),
                "pasajeros_estimados": pasajeros,
                "ocupacion_pct": ocupacion
            })

# Crear y guardar dataset.
df = pd.DataFrame(registros)
df.to_csv("DatasetTransporte.csv", index=False, encoding="utf-8-sig")

print("Dataset generado correctamente.")
print("Total de observaciones:", len(df))
print("\nPrimeros registros:")
print(df.head())