import unittest
from pathlib import Path

import pandas as pd


class TestDatasetTransporte(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        ruta = Path(__file__).resolve().parents[1] / "DatasetTransporte.csv"
        cls.df = pd.read_csv(ruta)

    def test_cantidad_de_observaciones(self):
        self.assertEqual(len(self.df), 168)

    def test_cantidad_de_estaciones(self):
        self.assertEqual(self.df["estacion_id"].nunique(), 8)

    def test_dias_y_periodos(self):
        self.assertEqual(self.df["dia"].nunique(), 7)
        self.assertEqual(self.df["periodo"].nunique(), 3)

    def test_no_hay_valores_faltantes(self):
        self.assertFalse(self.df.isnull().values.any())

    def test_no_hay_registros_duplicados(self):
        combinacion = ["estacion_id", "dia", "periodo"]
        self.assertFalse(self.df.duplicated(subset=combinacion).any())

    def test_variables_numericas(self):
        columnas = [
            "conexiones",
            "tiempo_promedio_min",
            "pasajeros_estimados",
            "ocupacion_pct"
        ]

        for columna in columnas:
            self.assertTrue(
                pd.api.types.is_numeric_dtype(self.df[columna])
            )

    def test_valores_positivos(self):
        self.assertTrue((self.df["conexiones"] > 0).all())
        self.assertTrue((self.df["tiempo_promedio_min"] > 0).all())
        self.assertTrue((self.df["pasajeros_estimados"] > 0).all())
        self.assertTrue((self.df["ocupacion_pct"] > 0).all())


if __name__ == "__main__":
    unittest.main()