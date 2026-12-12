"""ROLA: INŻYNIER MODELU                                     plik: model.py

Twoje zadanie: napisać klasyfikator, który na podstawie ekspresji genów
mówi, czy próbka jest 'chora', czy 'kontrola'.

Co dostajesz:   tablice NumPy od ewaluatora:
                  X - wiersz to próbka, kolumna to gen (same liczby)
                  y - etykiety 'chora' / 'kontrola', jedna na próbkę
Co oddajesz:    klasy z metodami fit(X, y) i predict(X)
Kto na to czeka: ewaluator (liczy dokładność) i kierownik (spina całość)

Każdy model działa w dwóch krokach:
    model.fit(X_tren, y_tren)        # uczenie na próbkach ze znaną diagnozą
    model.predict(X_nowe)            # diagnozy dla nowych próbek

Kolejność pracy:
  SPRINT 1:  KlasyfikatorCentroidow
  SPRINT 2:  Standaryzator, potem KlasyfikatorKNN

Jak sprawdzać swoją pracę:
  python model.py      - test na czterech wymyślonych próbkach
  python sprawdz.py    - lista: co już działa, a co jeszcze nie

Gdzie szukać pomocy: podręcznik - Funkcje (s. 38), Programowanie obiektowe
  i dziedziczenie (s. 45), NumPy (s. 61), collections.Counter (s. 54).

ŚCIĄGA Z NUMPY, której potrzebujesz:
    np.unique(y)              -> posortowana tablica różnych etykiet
    X[y == "chora"]           -> tylko wiersze próbek chorych
    X.mean(axis=0)            -> średnia każdej KOLUMNY (czyli każdego genu)
    X.std(axis=0)             -> odchylenie standardowe każdej kolumny
    (A - b) ** 2              -> odejmowanie i potęgowanie element po elemencie
    tablica.sum(axis=1)       -> suma w każdym WIERSZU
    np.sqrt(t)                -> pierwiastek
    np.argmin(t)              -> NUMER najmniejszego elementu
    np.argsort(t)             -> numery elementów od najmniejszego do największego
    np.array(lista)           -> zamiana listy na tablicę
"""
from collections import Counter

import numpy as np


class Klasyfikator:
    """Klasa bazowa (GOTOWE). Mówi, jakie metody musi mieć każdy model."""

    def fit(self, X, y):
        raise NotImplementedError("Klasa pochodna musi mieć metodę fit")

    def predict(self, X):
        raise NotImplementedError("Klasa pochodna musi mieć metodę predict")


# =====================================================================
# SPRINT 1
# =====================================================================

class KlasyfikatorCentroidow(Klasyfikator):
    """Próbka trafia do grupy, której 'przeciętna próbka' (centroid) jest bliżej.

    Pomysł: dla chorych i dla kontroli liczymy średnią ekspresję każdego genu.
    Dostajemy dwa punkty - centroidy. Nową próbkę przypisujemy do bliższego.
    """

    def fit(self, X, y):
        """Zapamiętuje klasy i liczy centroid każdej klasy. Zwraca self."""
        # KROK 1. Zapamiętaj, jakie są klasy:
        #             self.klasy = np.unique(y)        # ['chora', 'kontrola']
        #
        # KROK 2. Dla każdej klasy policz centroid, czyli średni wiersz
        #         próbek tej klasy:  X[y == klasa].mean(axis=0)
        #         Zbierz centroidy w listę (pętla for albo list comprehension)
        #         i zapisz jako tablicę:
        #             self.centroidy = np.array(lista_centroidow)
        #         Kolejność centroidów musi być taka sama jak kolejność self.klasy.
        #
        # KROK 3. Na końcu:  return self
        #         (dzięki temu można pisać model.fit(X, y).predict(...))
        pass  # <- usuń tę linię, gdy napiszesz kod

    def predict(self, X):
        """Zwraca tablicę NumPy z etykietami - jedna na każdy wiersz X."""
        # KROK 1. Przygotuj pustą listę na wyniki:  przewidziane = []
        #
        # KROK 2. Przejdź po próbkach:  for probka in X:
        #
        # KROK 3. W pętli policz odległość próbki od KAŻDEGO centroidu:
        #             odleglosci = np.sqrt(((self.centroidy - probka) ** 2).sum(axis=1))
        #         odleglosci ma tyle elementów, ile jest klas.
        #
        # KROK 4. Numer najbliższego centroidu:  np.argmin(odleglosci)
        #         Etykieta tej klasy:            self.klasy[ten_numer]
        #         Dopisz etykietę do listy przewidziane.
        #
        # KROK 5. Po pętli:  return np.array(przewidziane)
        pass  # <- usuń tę linię, gdy napiszesz kod


# =====================================================================
# SPRINT 2
# =====================================================================

class Standaryzator:
    """Sprowadza każdy gen do średniej 0 i odchylenia 1.

    Po co: GenE ma wartości około 50, a GenG około 0,05. W odległości
    euklidesowej duże liczby zagłuszają małe, choć wcale nie są ważniejsze.

    Użycie:
        skaler = Standaryzator().fit(X_tren)     # liczymy TYLKO na treningu
        X_tren = skaler.transform(X_tren)
        X_test = skaler.transform(X_test)        # te same średnie i odchylenia
    """

    def fit(self, X):
        # KROK 1. Zapamiętaj średnią każdej kolumny:     self.srednia = ...
        # KROK 2. Zapamiętaj odchylenie każdej kolumny:  self.odchylenie = ...
        # KROK 3. return self
        pass  # <- usuń tę linię, gdy napiszesz kod

    def transform(self, X):
        # Jedna linia: od X odejmij średnią i podziel przez odchylenie.
        # UWAGA: jeśli jakiś gen ma odchylenie 0 (stała kolumna), wyjdzie
        # dzielenie przez zero. Porozmawiaj o tym z inżynierem danych.
        pass  # <- usuń tę linię, gdy napiszesz kod


class KlasyfikatorKNN(Klasyfikator):
    """Głosowanie k najbliższych sąsiadów.

    Pomysł: dla nowej próbki szukamy k najbardziej podobnych próbek
    treningowych i sprawdzamy, która diagnoza wśród nich przeważa.
    """

    def __init__(self, k=5):
        # Zapamiętaj k:  self.k = k
        pass  # <- usuń tę linię, gdy napiszesz kod

    def fit(self, X, y):
        # kNN niczego nie liczy z góry. Po prostu zapamiętaj dane treningowe:
        #     self.X = X,  self.y = y    i zwróć self.
        pass  # <- usuń tę linię, gdy napiszesz kod

    def predict(self, X):
        # Schemat taki sam jak w KlasyfikatorCentroidow.predict, ale:
        #
        # KROK 3. Odległość próbki od KAŻDEJ próbki treningowej:
        #             odleglosci = np.sqrt(((self.X - probka) ** 2).sum(axis=1))
        #
        # KROK 4. Numery k najbliższych:   najblizsi = np.argsort(odleglosci)[:self.k]
        #         Ich etykiety:            self.y[najblizsi]
        #         Najczęstsza etykieta:    Counter(etykiety).most_common(1)[0][0]
        pass  # <- usuń tę linię, gdy napiszesz kod


# =====================================================================
# Szybki test własnej pracy:  python model.py     (GOTOWE, nie zmieniaj)
# =====================================================================
if __name__ == "__main__":
    # Cztery wymyślone próbki, dwa geny. Dwie grupy są daleko od siebie.
    X = np.array([[1.0, 1.0], [1.2, 0.8], [5.0, 5.0], [4.8, 5.2]])
    y = np.array(["kontrola", "kontrola", "chora", "chora"])
    nowe = np.array([[0.9, 1.1], [5.1, 4.9]])
    print("Oczekiwany wynik dla nowych próbek: ['kontrola' 'chora']\n")

    for model in [KlasyfikatorCentroidow(), KlasyfikatorKNN(k=1)]:
        nazwa = type(model).__name__
        if model.fit(X, y) is None:
            print(f"{nazwa}: fit() jeszcze nie zwraca self.")
            continue
        print(f"{nazwa}: {model.predict(nowe)}")

    skaler = Standaryzator()
    if skaler.fit(X) is None:
        print("Standaryzator: fit() jeszcze nie zwraca self.")
    else:
        Z = skaler.transform(X)
        print("Standaryzator: średnie po transformacji:", Z.mean(axis=0).round(2),
              " odchylenia:", Z.std(axis=0).round(2), " (oczekiwane: 0 i 1)")
