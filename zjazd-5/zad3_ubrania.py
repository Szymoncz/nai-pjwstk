"""Zadanie 3: rozpoznawanie ubrań (Fashion-MNIST), mała i duża sieć.

Problem: klasyfikacja obrazów 28x28 pikseli do 10 rodzajów ubrań.
Porównujemy dwa rozmiary sieci.
Autorju: Szymon Czudowski
Użycie: python zad3_ubrania.py
Dane: https://github.com/zalandoresearch/fashion-mnist (Keras pobiera je sam)
Referencje: https://keras.io
"""
import keras
import numpy as np
from keras import layers

NAMES = ["koszulka", "spodnie", "sweter", "sukienka", "płaszcz",
         "sandał", "koszula", "sneaker", "torba", "botek"]


def build_network(hidden_layers):
    """Tworzy sieć o podanych warstwach ukrytych, np. [256, 128]."""
    model = keras.Sequential([keras.Input(shape=(28, 28)), layers.Flatten()])
    for neurons in hidden_layers:
        model.add(layers.Dense(neurons, activation="relu"))
    model.add(layers.Dense(10, activation="softmax"))
    model.compile(optimizer="adam", loss="sparse_categorical_crossentropy",
                  metrics=["accuracy"])
    return model


def main():
    """Uczy obie sieci na tych samych danych i porównuje wyniki."""
    keras.utils.set_random_seed(42)
    (X_train, y_train), (X_test, y_test) = keras.datasets.fashion_mnist.load_data()
    X_train, X_test = X_train / 255.0, X_test / 255.0   # piksele 0-255 -> 0-1

    results = []
    for name, hidden_layers in [("mała", [16]), ("duża", [256, 128])]:
        print(f"\n=== Sieć {name}: {hidden_layers} ===")
        model = build_network(hidden_layers)
        model.fit(X_train, y_train, epochs=10, batch_size=64, verbose=2)
        train_acc = model.evaluate(X_train, y_train, verbose=0)[1]
        test_acc = model.evaluate(X_test, y_test, verbose=0)[1]
        results.append((name, model.count_params(), train_acc, test_acc))

    print("\n=== Porównanie ===")
    for name, params, train_acc, test_acc in results:
        print(f"sieć {name}: parametry={params}, trening={train_acc:.3f}, test={test_acc:.3f}")

    print("\n=== Przykładowe wywołania (duża sieć) ===")
    probabilities = model.predict(X_test[:5], verbose=0)
    for i, row in enumerate(probabilities):
        best = np.argmax(row)
        print(f"obraz {i}: sieć mówi '{NAMES[best]}' ({row[best]:.0%}), "
              f"prawda: '{NAMES[y_test[i]]}'")


if __name__ == "__main__":
    main()
