"""ROLA: KIEROWNIK PROJEKTU                                  plik: main.py

Twoje zadanie: spiąć pracę całego zespołu w JEDEN program, który
przechodzi drogę:

    surowe pliki -> czyste dane -> wybór genów -> model -> ocena -> predykcje

Odpowiadasz też za PLAN.md (na starcie), RAPORT.md (na końcu), pilnowanie
czasu i prowadzenie dema.

Co dostajesz:   moduły kolegów: dane.py, eksploracja.py, model.py, ocena.py
                (na początku puste - funkcje zwracają None)
Co oddajesz:    działający  python main.py  oraz plik wyniki/predykcje.csv

Kolejność pracy:
  PLANOWANIE: wypełnij z zespołem PLAN.md.
  SPRINT 1:   ETAP A - potok na danych próbnych (czyste_probka.csv).
              ETAP B - podmiana na prawdziwe dane od inżyniera danych.
              Cel: program wypisuje dokładność modelu i punkt odniesienia.
  SPRINT 2:   tabela porównania wariantów, obsługa błędów, predykcje
              dla nowych próbek, RAPORT.md.

Zasada integratora: uruchamiaj  python main.py  po KAŻDEJ zmianie.
Lepiej mieć słaby program, który działa, niż świetny, który się wywraca.

Gdzie szukać pomocy: podręcznik - Moduły i import (s. 53), Wyjątki (s. 49),
  f-stringi (s. 18), Praca z plikami (s. 48); slajd "Data Science: etapy".
"""
import os

import pandas as pd

import dane
import eksploracja
import ocena
from model import KlasyfikatorCentroidow, KlasyfikatorKNN, Standaryzator

PLIK_EKSPRESJA = "dane/ekspresja.csv"
PLIK_PROBKI = "dane/probki.csv"
PLIK_PROBNY = "dane/czyste_probka.csv"
PLIK_NOWE = "dane/nowe_probki.csv"       # ten plik dostaniecie dopiero na finał
FOLDER_WYNIKOW = "wyniki"

# ETAP A: True  - pracujemy na 40 czystych próbkach próbnych.
# ETAP B: False - przełącz, gdy inżynier danych odda działające wczytaj() i wyczysc...().
UZYJ_DANYCH_PROBNYCH = True


def przygotuj_dane():
    """Zwraca czystą tabelę: próbną (etap A) albo prawdziwą (etap B)."""
    if UZYJ_DANYCH_PROBNYCH:
        return pd.read_csv(PLIK_PROBNY)          # GOTOWE

    # ETAP B. Napisz:
    # KROK 1. W bloku try wczytaj surowe dane:
    #             surowe = dane.wczytaj(PLIK_EKSPRESJA, PLIK_PROBKI)
    #         W except dane.BladDanych as blad: wypisz komunikat i zwróć None.
    #
    # KROK 2. Wyczyść dane. W Sprincie 1:  dane.wyczysc_podstawowo(surowe)
    #                       W Sprincie 2:  dane.wyczysc(surowe)
    #         Obie funkcje zwracają DWIE rzeczy:  tabela, raport = ...
    #
    # KROK 3. Wypisz raport (pętla po raport.items()) i zwróć tabelę.
    pass  # <- usuń tę linię, gdy napiszesz kod


def ocen_wariant(nazwa, tabela, geny, model, standaryzuj=False):
    """Uczy model na części treningowej i liczy dokładność na testowej.

    Zwraca słownik, np.:
        {"wariant": nazwa, "probek": 240, "genow": 4, "dokladnosc": 0.917}
    Z listy takich słowników zrobisz w Sprincie 2 tabelę porównania.
    """
    # KROK 1. Podział danych (funkcja ewaluatora):
    #             X_tren, y_tren, X_test, y_test = ocena.podziel(tabela, geny)
    #
    # KROK 2. (Sprint 2) Jeśli standaryzuj jest True:
    #             skaler = Standaryzator().fit(X_tren)
    #             X_tren = skaler.transform(X_tren)
    #             X_test = skaler.transform(X_test)
    #
    # KROK 3. Uczenie i przewidywanie (klasa inżyniera modelu):
    #             model.fit(X_tren, y_tren)
    #             y_przewidziane = model.predict(X_test)
    #
    # KROK 4. Dokładność:  ocena.dokladnosc(y_test, y_przewidziane)
    #
    # KROK 5. Zwróć słownik jak w opisie powyżej.
    pass  # <- usuń tę linię, gdy napiszesz kod


def main():
    os.makedirs(FOLDER_WYNIKOW, exist_ok=True)

    # ---------- KROK 1: dane (inżynier danych) ----------
    print("=== KROK 1. Dane ===")
    tabela = przygotuj_dane()
    if tabela is None:
        print("Brak danych - sprawdź przygotuj_dane().")
        return
    print(f"Tabela: {tabela.shape[0]} próbek, {tabela.shape[1]} kolumn")

    # ---------- KROK 2: analiza (analityk) ----------
    print("\n=== KROK 2. Analiza i wybór genów ===")
    # SPRINT 1: weź po prostu wszystkie geny:
    geny = dane.kolumny_genow(tabela)
    # SPRINT 2: zastąp linię powyżej wyborem analityka:
    #     print(eksploracja.ranking_genow(tabela))
    #     geny = eksploracja.wybierz_geny(tabela, ile=4)
    # oraz wywołaj trzy funkcje rysujące wykresy (zapisują pliki do FOLDER_WYNIKOW):
    #     eksploracja.wykres_pudelkowy(tabela, geny[0], FOLDER_WYNIKOW)
    #     eksploracja.wykres_korelacji(tabela, FOLDER_WYNIKOW)
    #     eksploracja.wykres_rozrzutu(tabela, geny[0], geny[1], FOLDER_WYNIKOW)
    print("Geny używane przez model:", geny)

    # ---------- KROK 3-4: model i ocena (inżynier modelu + ewaluator) ----------
    print("\n=== KROK 3-4. Model i ocena ===")
    # SPRINT 1. Napisz:
    #   a) punkt odniesienia:
    #          X_tren, y_tren, X_test, y_test = ocena.podziel(tabela, geny)
    #          klasa, wynik = ocena.punkt_odniesienia(y_tren, y_test)
    #          print(f"Punkt odniesienia (zawsze '{klasa}'): {wynik:.3f}")
    #   b) pierwszy model:
    #          wiersz = ocen_wariant("centroidy, wszystkie geny", tabela, geny,
    #                                KlasyfikatorCentroidow())
    #          print(wiersz)
    #
    # SPRINT 2. Zbuduj listę wariantów i porównaj je w jednej tabeli:
    #          wyniki = []
    #          wyniki.append(ocen_wariant("centroidy", tabela, geny, KlasyfikatorCentroidow()))
    #          wyniki.append(ocen_wariant("centroidy + standaryzacja", tabela, geny,
    #                                     KlasyfikatorCentroidow(), standaryzuj=True))
    #          wyniki.append(ocen_wariant("kNN + standaryzacja", tabela, geny,
    #                                     KlasyfikatorKNN(k=5), standaryzuj=True))
    #          tabela_wynikow = pd.DataFrame(wyniki)
    #          print(tabela_wynikow.to_string(index=False))
    #          tabela_wynikow.to_csv(os.path.join(FOLDER_WYNIKOW, "porownanie_modeli.csv"),
    #                                index=False)
    #   Dopisz też macierz pomyłek najlepszego wariantu (ocena.macierz_pomylek).
    print("(do napisania)")

    # ---------- KROK 5: predykcje dla nowych próbek (finał) ----------
    print("\n=== KROK 5. Predykcje dla nowych próbek ===")
    # SPRINT 2. Przygotuj to ZANIM dostaniecie plik - na finał jest 10 minut.
    #
    # KROK 1. Wczytaj nowe próbki w try / except FileNotFoundError.
    #         Gdy pliku jeszcze nie ma, wypisz komunikat i zakończ (return).
    #             nowe = pd.read_csv(PLIK_NOWE)
    #
    # KROK 2. Model finałowy ucz na WSZYSTKICH czystych próbkach (bez podziału):
    #             X = tabela[geny].to_numpy()
    #             y = tabela["diagnoza"].to_numpy()
    #             skaler = Standaryzator().fit(X)
    #             model = KlasyfikatorCentroidow().fit(skaler.transform(X), y)
    #
    # KROK 3. Nowe próbki mają WSZYSTKIE 12 genów. Weź z nich te same geny,
    #         w tej samej kolejności, i przepuść przez TEN SAM skaler:
    #             X_nowe = skaler.transform(nowe[geny].to_numpy())
    #
    # KROK 4. Zapisz wynik - dokładnie dwie kolumny: id_probki, diagnoza:
    #             predykcje = pd.DataFrame({"id_probki": nowe["id_probki"],
    #                                       "diagnoza": model.predict(X_nowe)})
    #             predykcje.to_csv(os.path.join(FOLDER_WYNIKOW, "predykcje.csv"), index=False)
    #
    # KROK 5. Wypisz, ile próbek uznano za chore, a ile za kontrolne
    #         (predykcje["diagnoza"].value_counts()).
    print("(do napisania)")


if __name__ == "__main__":
    main()
