import pandas as pd

RUTA_DATOS = "data/ventas.csv"


def test_esquema_y_nulos():
    df = pd.read_csv(RUTA_DATOS)
    columnas_esperadas = {"id", "monto", "categoria"}
    assert columnas_esperadas.issubset(df.columns)
    assert not df[["id", "monto", "categoria"]].isna().any().any()


def test_rangos_validos():
    df = pd.read_csv(RUTA_DATOS)
    assert (df["monto"] > 0).all()
    assert (df["monto"] < 100000).all()