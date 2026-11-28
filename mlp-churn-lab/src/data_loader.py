
import pandas as pd


def load_dataset(path):
    """
    Carga el conjunto de datos desde un archivo CSV.

    Args:
        path: Ruta del archivo CSV.

    Returns:
        DataFrame con los datos cargados.
    """
    return pd.read_csv(path)
