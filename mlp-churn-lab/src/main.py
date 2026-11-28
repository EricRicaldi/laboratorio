
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder

from src.data_loader import load_dataset
from src.model import build_model
from src.evaluate import evaluate


def main():
    # Cargar el conjunto de datos
    df = load_dataset("data/customer_churn.csv")

    # Convertir TotalCharges a formato numérico
    df["TotalCharges"] = pd.to_numeric(
        df["TotalCharges"], errors="coerce"
    )

    # Eliminar registros con valores faltantes
    df = df.dropna()

    # Eliminar identificador del cliente
    df = df.drop(columns=["customerID"])

    # Codificar variables categóricas
    for column in df.select_dtypes(include=["object"]).columns:
        encoder = LabelEncoder()
        df[column] = encoder.fit_transform(df[column])

    # Separar características y variable objetivo
    x = df.drop(columns=["Churn"])
    y = df["Churn"]

    # Dividir datos para entrenamiento y prueba
    x_train, x_test, y_train, y_test = train_test_split(
        x,
        y,
        test_size=0.30,
        random_state=42,
        stratify=y
    )

    # Construir el modelo MLP
    model = build_model()

    # Entrenar el modelo
    model.fit(x_train, y_train)

    # Evaluar el modelo
    accuracy = evaluate(model, x_test, y_test)

    # Mostrar resultados
    print("ENTRENAMIENTO DEL MODELO MLP")
    print("----------------------------")
    print(f"Registros utilizados: {len(df)}")
    print(f"Datos de entrenamiento: {len(x_train)}")
    print(f"Datos de prueba: {len(x_test)}")
    print(f"Accuracy: {accuracy:.4f}")


if __name__ == "__main__":
    main()
