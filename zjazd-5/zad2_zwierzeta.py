"""Zadanie 2: rozpoznawanie zwierząt na zdjęciach (CIFAR-10).

Problem: klasyfikacja obrazów 32x32 piksele. Z CIFAR-10 bierzemy tylko
6 klas zwierząt: ptak, kot, jeleń, pies, żaba, koń.
Autor: Szymon Czudowski
Użycie: python zad2_zwierzeta.py
Dane: https://www.cs.toronto.edu/~kriz/cifar.html (Keras pobiera je sam)
Referencje: https://keras.io
"""
import keras
import matplotlib.pyplot as plt
import numpy as np
from keras import layers
from sklearn.metrics import ConfusionMatrixDisplay, classification_report, confusion_matrix

NAMES = ["ptak", "kot", "jeleń", "pies", "żaba", "koń"]


def only_animals(X, y):
    """Zostawia zwierzęta (klasy 2-7), numeruje je od 0 i skaluje piksele do 0-1."""
    y = y.flatten()
    mask = (y >= 2) & (y <= 7)
    return X[mask] / 255.0, y[mask] - 2


def build_network():
    """Tworzy sieć konwolucyjną (CNN), która szuka wzorów na obrazie."""
    model = keras.Sequential([
        keras.Input(shape=(32, 32, 3)),                  # 32x32, 3 kolory
        layers.Conv2D(32, 3, activation="relu"),         # proste wzory: krawędzie
        layers.MaxPooling2D(),                           # zmniejsza obraz 2x
        layers.Conv2D(64, 3, activation="relu"),         # bardziej złożone wzory
        layers.MaxPooling2D(),
        layers.Flatten(),                                # obraz -> lista liczb
        layers.Dense(64, activation="relu"),
        layers.Dense(6, activation="softmax"),           # 6 prawdopodobieństw
    ])
    model.compile(optimizer="adam", loss="sparse_categorical_crossentropy",
                  metrics=["accuracy"])
    return model


def main():
    """Uczy sieć, wypisuje metryki i rysuje macierz pomyłek."""
    keras.utils.set_random_seed(42)
    (X_train, y_train), (X_test, y_test) = keras.datasets.cifar10.load_data()
    X_train, y_train = only_animals(X_train, y_train)
    X_test, y_test = only_animals(X_test, y_test)

    model = build_network()
    model.fit(X_train, y_train, epochs=10, batch_size=64, verbose=2)

    probabilities = model.predict(X_test, verbose=0)
    pred = np.argmax(probabilities, axis=1)
    print(classification_report(y_test, pred, target_names=NAMES))

    matrix = confusion_matrix(y_test, pred)
    print("Macierz pomyłek (wiersz = prawda, kolumna = odpowiedź sieci):")
    print(matrix)
    ConfusionMatrixDisplay(matrix, display_labels=NAMES).plot(cmap="Blues")
    plt.title("Macierz pomyłek - zwierzęta")
    plt.savefig("images/zad2_confusion_matrix.png", dpi=150)

    print("\n=== Przykładowe wywołania ===")
    for i in range(5):
        print(f"zdjęcie {i}: sieć mówi '{NAMES[pred[i]]}' "
              f"({probabilities[i][pred[i]]:.0%}), prawda: '{NAMES[y_test[i]]}'")


if __name__ == "__main__":
    main()
