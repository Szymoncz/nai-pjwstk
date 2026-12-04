"""Klasyfikacja drzewem decyzyjnym i SVM na dwóch zbiorach danych.

Opis problemu:
    Zadanie polega na klasyfikacji, czyli przypisaniu obiektu do jednej z klas
    na podstawie jego cech. Program uczy dwa klasyfikatory, drzewo decyzyjne
    i SVM, na dwóch zbiorach: Pima Indians Diabetes (czy pacjentka ma cukrzycę,
    2 klasy) oraz Palmer Penguins (gatunek pingwina, 3 klasy). Dla każdego
    zbioru wypisuje metryki jakości (precision, recall, F1, accuracy), zapisuje
    wykres danych, wywołuje oba modele dla przykładowego rekordu i porównuje
    kernele SVM (linear, poly, rbf, sigmoid) z różnymi parametrami.

Autor: Szymon Czudowski

Instrukcja użycia:
    pip install -r requirements.txt
    python3 proste.py
    Wyniki pojawiają się w konsoli, a wykresy (pima.png, pingwiny.png)
    zapisują się w bieżącym folderze. Wymagane jest połączenie z internetem.

Dane:
    Pima:     https://raw.githubusercontent.com/jbrownlee/Datasets/master/pima-indians-diabetes.data.csv
    Pingwiny: https://raw.githubusercontent.com/mwaskom/seaborn-data/master/penguins.csv

Referencje:
    https://www.researchgate.net/publication/357777690
    https://jns.edu.al/wp-content/uploads/2024/01/M.UlqinakuA.Ktona-FINAL.pdf
    https://scikit-learn.org/stable/modules/svm.html
"""
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.svm import SVC
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.metrics import accuracy_score, classification_report


def evaluate(name, X, y):
    """Uczy drzewo i SVM na danych X, y, wypisuje metryki i zapisuje wykres."""
    # wizualizacja: dwie pierwsze cechy, kolor = klasa
    plt.scatter(X.iloc[:, 0], X.iloc[:, 1], c=pd.factorize(y)[0], s=10)
    plt.xlabel(X.columns[0])
    plt.ylabel(X.columns[1])
    plt.title(name)
    plt.savefig(f"{name}.png")
    plt.close()

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, stratify=y, random_state=42)

    tree = DecisionTreeClassifier(max_depth=4, random_state=42)
    svm = make_pipeline(StandardScaler(), SVC(kernel="rbf"))

    for model_name, model in [("Drzewo", tree), ("SVM", svm)]:
        model.fit(X_train, y_train)
        print(f"\n{name} / {model_name}")
        print(classification_report(y_test, model.predict(X_test)))
        print("Przykład:", X_test.iloc[0].round(2).tolist(), "->", model.predict(X_test.iloc[[0]])[0],
              "(prawda:", y_test.iloc[0], ")")

    print(f"\n{name}: kernele SVM")
    for kernel, params in [("linear", {"C": 1}), ("poly", {"degree": 3}),
                           ("rbf", {"gamma": "scale"}), ("rbf", {"gamma": 10}),
                           ("sigmoid", {})]:
        model = make_pipeline(StandardScaler(), SVC(kernel=kernel, **params))
        model.fit(X_train, y_train)
        print(kernel, params, round(accuracy_score(y_test, model.predict(X_test)), 3))


# Zbiór 1: Pima (bez nagłówka, ostatnia kolumna to klasa)
pima = pd.read_csv("https://raw.githubusercontent.com/jbrownlee/Datasets/master/pima-indians-diabetes.data.csv",
                   header=None)
evaluate("pima", pima.iloc[:, :-1], pima.iloc[:, -1])

# Zbiór 2: pingwiny (bierzemy 4 kolumny liczbowe, usuwamy wiersze z brakami)
cols = ["bill_length_mm", "bill_depth_mm", "flipper_length_mm", "body_mass_g"]
pingwiny = pd.read_csv("https://raw.githubusercontent.com/mwaskom/seaborn-data/master/penguins.csv")
pingwiny = pingwiny.dropna(subset=cols + ["species"])
evaluate("pingwiny", pingwiny[cols], pingwiny["species"])