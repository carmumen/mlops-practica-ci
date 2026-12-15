from src.procesar import cargar_y_limpiar


def test_calculo_iva():
    df_limpio = cargar_y_limpiar("data/ventas.csv")
    assert "monto_con_iva" in df_limpio.columns
    assert df_limpio.loc[0, "monto_con_iva"] == 138.57