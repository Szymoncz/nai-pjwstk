"""Zadanie 1: czy osoba ma cukrzycę? Sieć neuronowa kontra drzewo decyzyjne i SVM.

Problem: klasyfikacja binarna (0 = zdrowy, 1 = cukrzyca) na zbiorze Pima Indians
Diabetes z poprzednich ćwiczeń (768 osób, 8 cech).
Autor: Szymon Czudowski
Użycie: python zad1_cukrzyca.py
Dane: data/pima.csv
      https://raw.githubusercontent.com/jbrownlee/Datasets/master/pima-indians-diabetes.data.csv
Referencje: https://keras.io
"""
import keras
import pandas as pd
from keras import layers
from sklearn.metrics import accuracy_score, classification_report
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC
from sklearn.tree import DecisionTreeClassifier


def load_data():
    """Wczytuje dane i dzieli je na treningowe (80%) i testowe (20%)."""
    data = pd.read_csv("data/pima.csv", header=None)
    X, y = data.iloc[:, :-1].values, data.iloc[:, -1].values
    return train_test_split(X, y, test_size=0.2, stratify=y, random_state=42)


def build_network():
    """Tworzy sieć: 8 wejść -> 16 neuronów -> 8 neuronów -> 1 wyjście."""
    model = keras.Sequential([
        keras.Input(shape=(8,)),
        layers.Dense(16, activation="relu"),
        layers.Dense(8, activation="relu"),
        layers.Dense(1, activation="sigmoid"),  # prawdopodobieństwo cukrzycy
    ])
    model.compile(optimizer="adam", loss="binary_crossentropy", metrics=["accuracy"])
    return model


def main():
    """Uczy trzy modele na tym samym podziale danych i porównuje wyniki."""
    keras.utils.set_random_seed(42)
    X_train, X_test, y_train, y_test = load_data()

    # sieć i SVM potrzebują cech w podobnej skali
    scaler = StandardScaler()
    X_train_s = scaler.fit_transform(X_train)
    X_test_s = scaler.transform(X_test)

    network = build_network()
    network.fit(X_train_s, y_train, epochs=50, batch_size=32, verbose=2)
    probabilities = network.predict(X_test_s, verbose=0)[:, 0]
    network_pred = (probabilities > 0.5).astype(int)

    tree = DecisionTreeClassifier(max_depth=4, random_state=42).fit(X_train, y_train)
    svm = SVC(kernel="rbf").fit(X_train_s, y_train)

    print("\n=== Porównanie (dane testowe) ===")
    for name, pred in [("Sieć neuronowa", network_pred),
                       ("Drzewo decyzyjne", tree.predict(X_test)),
                       ("SVM", svm.predict(X_test_s))]:
        print(f"\n{name}: accuracy = {accuracy_score(y_test, pred):.3f}")
        print(classification_report(y_test, pred, target_names=["zdrowy", "cukrzyca"]))

    print("=== Przykładowe wywołania sieci ===")
    for i in range(5):
        print(f"dane {X_test[i].tolist()} -> {probabilities[i]:.2f} "
              f"(odpowiedź: {network_pred[i]}, prawda: {y_test[i]})")


if __name__ == "__main__":
    main()
