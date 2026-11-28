
from sklearn.metrics import accuracy_score


def evaluate(model, x_test, y_test):
    """
    Evalúa el modelo utilizando los datos de prueba.

    Args:
        model: Modelo entrenado.
        x_test: Características de prueba.
        y_test: Etiquetas reales.

    Returns:
        Precisión del modelo.
    """
    predictions = model.predict(x_test)
    return accuracy_score(y_test, predictions)
