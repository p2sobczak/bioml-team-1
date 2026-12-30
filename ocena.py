"""ROLA: EWALUATOR                                           plik: ocena.py

Twoje zadanie: dać zespołowi uczciwą odpowiedź na pytanie "jak dobry jest
nasz model?". Bez Ciebie nikt nie wie, czy zmiana w kodzie coś poprawiła.

Co dostajesz:   czystą tabelę od inżyniera danych
                (na start: dane/czyste_probka.csv - 40 czystych próbek)
Co oddajesz:    podział danych na część treningową i testową,
                dokładność modelu, punkt odniesienia, macierz pomyłek
Kto na to czeka: inżynier modelu (dostaje od Ciebie X i y) i kierownik

Najważniejsza zasada: modelu NIE sprawdza się na próbkach, na których
się uczył. Dlatego część próbek odkładamy na bok jako zbiór testowy.

Kolejność pracy:
  SPRINT 1:  podziel -> dokladnosc -> punkt_odniesienia
  SPRINT 2:  macierz_pomylek, tabela porównania wariantów (z kierownikiem)
  BONUS:     walidacja_krzyzowa

Jak sprawdzać swoją pracę:
  python ocena.py      - podgląd na pliku próbnym
  python sprawdz.py    - lista: co już działa, a co jeszcze nie

Gdzie szukać pomocy: podręcznik - Listy (s. 25), Słowniki (s. 33),
  collections.Counter (s. 54), NumPy (s. 61), Pandas (s. 64).
"""
from collections import Counter

import numpy as np
import pandas as pd


# =====================================================================
# SPRINT 1
# =====================================================================
def podziel(tabela, geny, udzial=0.25, ziarno=12):
    """Losowo dzieli próbki na zbiór treningowy i testowy.

    tabela - czysta tabela z kolumną 'diagnoza'
    geny   - lista nazw kolumn, które mają być cechami, np. ["GenA", "GenF"]

    Zwraca CZTERY tablice NumPy, w tej kolejności:
        X_tren, y_tren, X_test, y_test
    Przykład: dla 40 próbek i udzial_test=0.25 -> 30 treningowych, 10 testowych.

    WAŻNE: to samo ziarno musi dawać za każdym razem ten sam podział.
    Inaczej wyników dwóch osób nie da się porównać.
    """
    # KROK 1. Generator liczb losowych ze stałym ziarnem:
    #             rng = np.random.default_rng(ziarno)
    #
    # KROK 2. Przetasowane numery wierszy:
    #             kolejnosc = rng.permutation(len(tabela))
    #         Dla 5 wierszy to np. [3 0 4 1 2].
    #
    # KROK 3. Ile próbek idzie do testu:
    #             liczba_test = int(len(tabela) * udzial_test)
    #
    # KROK 4. Pierwsze liczba_test numerów to test, reszta to trening
    #         (wycinanie:  kolejnosc[:liczba_test]  i  kolejnosc[liczba_test:]).
    #
    # KROK 5. Zamień tabelę na tablice NumPy:
    #             X = tabela[geny].to_numpy()
    #             y = tabela["diagnoza"].to_numpy()
    #
    # KROK 6. Wybierz wiersze numerami, np. X[indeksy_tren], i zwróć
    #         cztery tablice:  return X_tren, y_tren, X_test, y_test
  
    rng = np.random.default_rng(ziarno)
    kolejnosc = rng.permutation(len(tabela))
    liczba_test = int(len(tabela) * udzial)
    indeksy_test = kolejnosc[:liczba_test]
    indeksy_tren = kolejnosc[liczba_test:]
    X = tabela[geny].to_numpy()
    y = tabela["diagnoza"].to_numpy()

    return X[indeksy_tren], y[indeksy_tren], X[indeksy_test], y[indeksy_test]
      # <- usuń tę linię, gdy napiszesz kod


def dokladnosc(y_prawdziwe, y_przewidziane):
    """Odsetek trafnych diagnoz jako liczba od 0 do 1.

    Przykład: prawdziwe  ['chora', 'chora', 'kontrola', 'kontrola']
              model      ['chora', 'kontrola', 'kontrola', 'kontrola']
              -> 3 trafienia na 4 -> 0.75
    """
    # Wskazówka: (y_prawdziwe == y_przewidziane) daje tablicę True/False.
    # Jej średnia (.mean()) to właśnie odsetek trafień.
    # Zwróć zwykłą liczbę:  float(...)
    return float((y_prawdziwe == y_przewidziane).mean())
      # <- usuń tę linię, gdy napiszesz kod


def punkt_odniesienia(y_tren, y_test):
    """Najprostsza "strategia bez modelu": zawsze odpowiadaj najczęstszą klasą.

    Zwraca DWIE rzeczy: (najczestsza_klasa, dokladnosc_tej_strategii)
    np. ('kontrola', 0.6)

    Model ma sens dopiero wtedy, gdy jest lepszy niż ta liczba.
    """
    # KROK 1. Najczęstsza klasa w zbiorze TRENINGOWYM:
    #             Counter(y_tren).most_common(1)[0][0]
    #
    # KROK 2. "Przewidywania" tej strategii dla zbioru testowego - tablica,
    #         w której ta sama etykieta powtarza się len(y_test) razy:
    #             np.array([najczestsza] * len(y_test))
    #
    # KROK 3. Policz dokładność swoją funkcją dokladnosc(...) i zwróć obie rzeczy.
    najczestsza = Counter(y_tren).most_common(1)[0][0]
    y_przewidziane = np.array([najczestsza] * len(y_test))
    return najczestsza, dokladnosc(y_test, y_przewidziane)
      # <- usuń tę linię, gdy napiszesz kod


# =====================================================================
# SPRINT 2
# =====================================================================

def macierz_pomylek(y_prawdziwe, y_przewidziane):
    """Tabela: wiersze = prawdziwa diagnoza, kolumny = diagnoza modelu.

    Pokazuje, JAKIE błędy robi model: czy częściej przeocza chorych,
    czy częściej straszy zdrowych. W medycynie to nie to samo.

    Zwraca: DataFrame, np.
        przewidziana  chora  kontrola
        prawdziwa
        chora            22         2
        kontrola          3        33
    """
    # Jedna linia z Pandas:
    #     pd.crosstab(pd.Series(y_prawdziwe, name="prawdziwa"),
    #                 pd.Series(y_przewidziane, name="przewidziana"))
    #
    # Wersja "ręczna" dla chętnych: słownik z licznikami par
    # (prawdziwa, przewidziana) zbudowany w pętli po zip(...).
    return pd.crosstab(
        pd.Series(np.asarray(y_prawdziwe), name="prawdziwa"),
        pd.Series(np.asarray(y_przewidziane), name="przewidziana"))

    # <- usuń tę linię, gdy napiszesz kod


# W Sprincie 2 ustal z kierownikiem tabelę porównania wariantów:
# te same dane testowe, różne modele / zestawy genów / czyszczenie.
# Zadanie dla Ciebie: napisz też testy.py - kilka asercji (assert), które
# sprawdzają moduły kolegów, np.:
#     czyste, raport = dane.wyczysc(surowe)
#     assert czyste.isna().sum().sum() == 0, "W czystych danych są braki!"


# =====================================================================
# BONUS
# =====================================================================

def walidacja_krzyzowa(tabela, geny, zbuduj_i_ocen, czesci=5, ziarno=12):
    """Dzieli dane na 'czesci' kawałków; każdy kawałek raz jest zbiorem testowym.

    zbuduj_i_ocen - funkcja (X_tren, y_tren, X_test, y_test) -> dokładność
    Zwraca: średnią dokładność ze wszystkich prób.

    Po co: przy małych danych jeden podział to loteria. Pięć podziałów
    daje spokojniejszą ocenę.
    """
    # Wskazówki: rng.permutation jak w podziel();
    #            np.array_split(kolejnosc, czesci) -> lista kawałków;
    #            np.concatenate([...]) skleja pozostałe kawałki w trening.
    rng = np.random.default_rng(ziarno)
    kolejnosc = rng.permutation(len(tabela))
    kawalki = np.array_split(kolejnosc, czesci)
    X = tabela[geny].to_numpy()
    y = tabela["diagnoza"].to_numpy()

    wyniki = []
    for numer in range(czesci):
        indeksy_test = kawalki[numer]
        indeksy_tren = np.concatenate([kawalki[i] for i in range(czesci) if i != numer])
        wyniki.append(zbuduj_i_ocen(X[indeksy_tren], y[indeksy_tren],
                                    X[indeksy_test], y[indeksy_test]))
    return float(np.mean(wyniki))
     # <- usuń tę linię, gdy napiszesz kod


# =====================================================================
# Szybki podgląd własnej pracy:  python ocena.py     (GOTOWE, nie zmieniaj)
# =====================================================================
if __name__ == "__main__":
    tabela = pd.read_csv("dane/czyste_probka.csv")
    geny = [kolumna for kolumna in tabela.columns if kolumna.startswith("Gen")]

    wynik = podziel(tabela, geny)
    if wynik is None:
        print("podziel() jeszcze nic nie zwraca - zacznij od tej funkcji.")
    else:
        X_tren, y_tren, X_test, y_test = wynik
        print("Trening:", X_tren.shape, "  Test:", X_test.shape,
              "  (oczekiwane: (30, 11) i (10, 11))")
        print("dokladnosc() na przykładzie z opisu:",
              dokladnosc(np.array(["chora", "chora", "kontrola", "kontrola"]),
                         np.array(["chora", "kontrola", "kontrola", "kontrola"])),
              " (oczekiwane: 0.75)")
        print("punkt_odniesienia():", punkt_odniesienia(y_tren, y_test))
