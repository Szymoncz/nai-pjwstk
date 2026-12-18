"""Zadanie 4: sieć neuronowa jako sędzia gry w kółko i krzyżyk.

Problem: na podstawie planszy 3x3 sieć ma powiedzieć, czy wygrał X, wygrał O,
czy nikt. Sieć nie zna zasad gry - uczy się ich tylko z przykładów.
Dane generuje sam program (wszystkie plansze możliwe w grze).
Autor: Szymon Czudowski
Użycie: python zad4_kolko_krzyzyk.py
Dane: data/plansze.csv (tworzone przy uruchomieniu)
Referencje: https://keras.io
"""
import keras
import numpy as np
from keras import layers
from sklearn.metrics import classification_report
from sklearn.model_selection import train_test_split

NAMES = ["nikt", "wygrał X", "wygrał O"]
LINES = [(0, 1, 2), (3, 4, 5), (6, 7, 8), (0, 3, 6), (1, 4, 7), (2, 5, 8),
         (0, 4, 8), (2, 4, 6)]


def winner(board):
    """Zwraca klasę planszy: 0 = nikt, 1 = X, 2 = O. Pole: 1 = X, -1 = O, 0 = puste."""
    for a, b, c in LINES:
        if board[a] != 0 and board[a] == board[b] == board[c]:
            return 1 if board[a] == 1 else 2
    return 0


def generate_boards(board=(0,) * 9, player=1, found=None):
    """Rozgrywa wszystkie możliwe partie i zbiera niepowtarzalne plansze."""
    if found is None:
        found = set()
    found.add(board)
    if winner(board) == 0:
        for i in range(9):
            if board[i] == 0:
                new_board = board[:i] + (player,) + board[i + 1:]
                generate_boards(new_board, -player, found)
    return found


def draw(board):
    """Zamienia planszę na czytelny tekst."""
    signs = {1: "X", -1: "O", 0: "."}
    return "\n".join(" ".join(signs[int(v)] for v in board[i:i + 3]) for i in (0, 3, 6))


def main():
    """Generuje dane, uczy sieć i pokazuje przykłady."""
    keras.utils.set_random_seed(42)
    X = np.array(sorted(generate_boards()))
    y = np.array([winner(board) for board in X])
    np.savetxt("data/plansze.csv", np.column_stack([X, y]), fmt="%d", delimiter=",")
    print(f"Liczba plansz: {len(X)}, w klasach {NAMES}: {np.bincount(y).tolist()}")

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, stratify=y, random_state=42)

    model = keras.Sequential([
        keras.Input(shape=(9,)),                 # 9 pól planszy
        layers.Dense(64, activation="relu"),
        layers.Dense(64, activation="relu"),
        layers.Dense(3, activation="softmax"),   # 3 klasy
    ])
    model.compile(optimizer="adam", loss="sparse_categorical_crossentropy",
                  metrics=["accuracy"])
    model.fit(X_train, y_train, epochs=100, batch_size=32, verbose=2)

    pred = np.argmax(model.predict(X_test, verbose=0), axis=1)
    print(classification_report(y_test, pred, target_names=NAMES))

    print("=== Przykładowe plansze, których sieć nie widziała ===")
    for label in range(3):
        i = np.where(y_test == label)[0][0]
        print(f"\n{draw(X_test[i])}\nsieć: {NAMES[pred[i]]}, prawda: {NAMES[label]}")


if __name__ == "__main__":
    main()
