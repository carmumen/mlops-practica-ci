import pandas as pd


def cargar_y_limpiar(ruta_csv: str) -> pd.DataFrame:
    df = pd.read_csv(ruta_csv)
    df = df.dropna(subset=["id", "monto", "categoria"])
    df["monto_con_iva"] = (df["monto"] * 1.15).round(2)
    return df