"""ROLA: INŻYNIER DANYCH                                     plik: dane.py

Twoje zadanie: z dwóch surowych plików zrobić jedną czystą tabelę
i powiedzieć zespołowi, co zostało usunięte lub poprawione.

Co dostajesz:   dane/ekspresja.csv  (id_probki + 12 genów, dane z wadami)
                dane/probki.csv     (id_probki, wiek, plec, laboratorium, diagnoza)
Co oddajesz:    czystą tabelę (DataFrame) + słownik-raport
Kto na to czeka: analityk i ewaluator (do tego czasu pracują na czyste_probka.csv)

Kolejność pracy:
  SPRINT 1:  wczytaj -> ujednolic_etykiety -> wyczysc_podstawowo
  SPRINT 2:  wyczysc (pełne czyszczenie)

Jak sprawdzać swoją pracę:
  python dane.py       - szybki podgląd tego, co zwracają Twoje funkcje
  python sprawdz.py    - lista: co już działa, a co jeszcze nie

Gdzie szukać pomocy: podręcznik - Pliki (s. 48), Wyjątki (s. 49),
  Łańcuchy znaków (s. 18), Pandas (s. 64); slajdy - Skrypt_1-3, 20-22, 34.
"""
import pandas as pd


class BladDanych(Exception):
    """Własny wyjątek (GOTOWE). Zgłaszaj go, gdy z plikami jest coś nie tak:
    raise BladDanych("opis problemu")
    """


def kolumny_genow(tabela):
    """GOTOWE - przykład stylu. Zwraca listę nazw kolumn z genami: ['GenA', 'GenB', ...].

    Używaj tej funkcji wszędzie, gdzie potrzebujesz "wszystkich genów".
    """
    return [kolumna for kolumna in tabela.columns if kolumna.startswith("Gen")]


# =====================================================================
# SPRINT 1
# =====================================================================

def wczytaj(sciezka_ekspresja, sciezka_probki):
    """Wczytuje oba pliki CSV i łączy je w jedną tabelę po kolumnie id_probki.

    Zwraca: DataFrame, w którym każdy wiersz to próbka: geny + wiek, plec,
            laboratorium, diagnoza.
    Gdy pliku nie ma: zgłasza BladDanych.
    """
    # KROK 1. W bloku try wczytaj oba pliki:
    #             ekspresja = pd.read_csv(sciezka_ekspresja)
    #             probki = ...
    #
    # KROK 2. W bloku except FileNotFoundError zgłoś własny wyjątek:
    #             raise BladDanych("Nie znaleziono pliku ...")
    #
    # KROK 3. Połącz obie tabele metodą merge:
    #             ekspresja.merge(probki, on="id_probki", how="inner")
    #         how="inner" zostawia tylko próbki obecne w OBU plikach.
    #         Pytanie kontrolne: ile próbek przy tym znika i dlaczego?
    #
    # KROK 4. Zwróć połączoną tabelę (return).
    try:
        ekspresja = pd.read_csv(sciezka_ekspresja)
        probki = pd.read_csv(sciezka_probki)
    except FileNotFoundError:
        raise BladDanych(f"Nie znaleziono pliku: {sciezka_ekspresja} lub {sciezka_probki}")
    return ekspresja.merge(probki, on="id_probki", how="inner")


def ujednolic_etykiety(tabela):
    """Sprowadza kolumnę diagnoza do dokładnie dwóch wartości: 'chora' i 'kontrola'.

    Zwraca: kopię tabeli z poprawioną kolumną diagnoza.
    """
    # NAJPIERW ZOBACZ PROBLEM. Wpisz w konsoli Pythona:
    #     surowe = wczytaj("dane/ekspresja.csv", "dane/probki.csv")
    #     print(surowe["diagnoza"].value_counts())
    # Ile różnych zapisów widzisz? Powinny być tylko dwa.
    #
    # KROK 1. Zrób kopię, żeby nie zmieniać oryginału:  tabela = tabela.copy()
    #
    # KROK 2. Usuń spacje na końcach i zamień na małe litery:
    #             tabela["diagnoza"].str.strip().str.lower()
    #
    # KROK 3. Po kroku 2 zostaje jeszcze jeden nietypowy zapis (jaki?).
    #         Zamień go metodą .replace({"stara_wartosc": "nowa_wartosc"})
    #
    # KROK 4. Wpisz wynik z powrotem do tabela["diagnoza"] i zwróć tabelę.
    tabela = tabela.copy()
    tabela["diagnoza"] = tabela["diagnoza"].str.strip().str.lower()
    # Po strip + lower zostaje jeszcze skrót "k" (20 wierszy) - to "kontrola".
    tabela["diagnoza"] = tabela["diagnoza"].replace({"k": "kontrola"})
    return tabela


def wyczysc_podstawowo(tabela):
    """Najprostsze czyszczenie: etykiety, duplikaty, wiersze z brakami.

    Zwraca DWIE rzeczy:  (czysta_tabela, raport)
    raport to słownik, np.:
        {"wierszy_na_wejsciu": 246, "usuniete_duplikaty": ...,
         "usuniete_wiersze_z_brakami": ..., "wierszy_na_wyjsciu": ...}
    """
    # KROK 1. Zacznij raport:  raport = {"wierszy_na_wejsciu": len(tabela)}
    #
    # KROK 2. Popraw etykiety swoją funkcją ujednolic_etykiety(tabela).
    #
    # KROK 3. Usuń duplikaty i policz, ile ich było:
    #             przed = len(tabela)
    #             tabela = tabela.drop_duplicates()
    #             raport["usuniete_duplikaty"] = przed - len(tabela)
    #
    # KROK 4. Tak samo usuń wiersze z brakującymi wartościami: tabela.dropna()
    #         i zapisz liczbę do raport["usuniete_wiersze_z_brakami"].
    #
    # KROK 5. Dopisz raport["wierszy_na_wyjsciu"] i zwróć obie rzeczy:
    #             return tabela.reset_index(drop=True), raport
    #
    # Zastanów się: jaki procent próbek właśnie wyrzuciłeś? To argument
    # za pełnym czyszczeniem w Sprincie 2.
    raport = {"wierszy_na_wejsciu": len(tabela)}
    tabela = ujednolic_etykiety(tabela)

    przed = len(tabela)
    tabela = tabela.drop_duplicates()
    raport["usuniete_duplikaty"] = przed - len(tabela)

    przed = len(tabela)
    tabela = tabela.dropna()
    raport["usuniete_wiersze_z_brakami"] = przed - len(tabela)

    raport["wierszy_na_wyjsciu"] = len(tabela)
    return tabela.reset_index(drop=True), raport


# =====================================================================
# SPRINT 2
# =====================================================================

def wyczysc(tabela, krotnosc=1.5):
    """Pełne czyszczenie: niczego nie wyrzucamy bez potrzeby.

    Kolejność ma znaczenie:
      etykiety -> duplikaty -> stałe kolumny -> wartości odstające -> braki

    Zwraca DWIE rzeczy: (czysta_tabela, raport). Raport ma dodatkowo klucze:
      "usuniete_stale_kolumny" (lista nazw), "wartosci_odstajace" (liczba),
      "uzupelnione_braki" (liczba).
    Po tej funkcji tabela ma mieć WSZYSTKIE 240 próbek i ani jednego braku.
    """
    # KROK 1-2. Etykiety i duplikaty: dokładnie jak w wyczysc_podstawowo.
    #
    # KROK 3. Stałe kolumny. Gen, który u wszystkich ma tę samą wartość,
    #         niczego nie mówi. Znajdź takie geny:
    #             stale = [gen for gen in kolumny_genow(tabela)
    #                      if tabela[gen].nunique() == 1]
    #         i usuń je:  tabela = tabela.drop(columns=stale)        (Skrypt_22)
    #
    # KROK 4. Wartości odstające. Dla KAŻDEGO genu (pętla for) policz:     (Skrypt_34)
    #             q1 = tabela[gen].quantile(0.25)
    #             q3 = tabela[gen].quantile(0.75)
    #             rozstep = q3 - q1
    #             dolna = q1 - krotnosc * rozstep
    #             gorna = q3 + krotnosc * rozstep
    #         Wartości poniżej dolna lub powyżej gorna są podejrzane:
    #             odstajace = (tabela[gen] < dolna) | (tabela[gen] > gorna)
    #         Nie usuwaj całych wierszy. Zamień same podejrzane wartości na brak:
    #             tabela[gen] = tabela[gen].mask(odstajace)
    #         Zliczaj je w raport["wartosci_odstajace"] (odstajace.sum()).
    #
    # KROK 5. Braki. Zamiast wyrzucać wiersze, wstaw medianę danego genu:
    #             geny = kolumny_genow(tabela)
    #             tabela[geny] = tabela[geny].fillna(tabela[geny].median())
    #         Przed uzupełnieniem policz braki: tabela[geny].isna().sum().sum()
    #
    # KROK 6. Uzupełnij raport i zwróć (tabela.reset_index(drop=True), raport).
    #
    # BONUS: sprawdź na początku, czy tabela ma kolumnę "diagnoza";
    #        jeśli nie - raise BladDanych(...).
    if "diagnoza" not in tabela.columns:
        raise BladDanych("Brak kolumny diagnoza w tabeli")

    raport = {"wierszy_na_wejsciu": len(tabela)}
    tabela = ujednolic_etykiety(tabela)

    przed = len(tabela)
    tabela = tabela.drop_duplicates()
    raport["usuniete_duplikaty"] = przed - len(tabela)

    stale = [gen for gen in kolumny_genow(tabela) if tabela[gen].nunique() == 1]
    tabela = tabela.drop(columns=stale)
    raport["usuniete_stale_kolumny"] = stale

    odstajace_razem = 0
    for gen in kolumny_genow(tabela):
        q1 = tabela[gen].quantile(0.25)
        q3 = tabela[gen].quantile(0.75)
        rozstep = q3 - q1
        dolna = q1 - krotnosc * rozstep
        gorna = q3 + krotnosc * rozstep
        odstajace = (tabela[gen] < dolna) | (tabela[gen] > gorna)
        odstajace_razem += int(odstajace.sum())
        tabela[gen] = tabela[gen].mask(odstajace)
    raport["wartosci_odstajace"] = odstajace_razem

    geny = kolumny_genow(tabela)
    raport["uzupelnione_braki"] = int(tabela[geny].isna().sum().sum())
    tabela[geny] = tabela[geny].fillna(tabela[geny].median())

    raport["wierszy_na_wyjsciu"] = len(tabela)
    return tabela.reset_index(drop=True), raport


# =====================================================================
# Szybki podgląd własnej pracy:  python dane.py     (GOTOWE, nie zmieniaj)
# =====================================================================
if __name__ == "__main__":
    surowe = wczytaj("dane/ekspresja.csv", "dane/probki.csv")
    if surowe is None:
        print("wczytaj() jeszcze nic nie zwraca - zacznij od tej funkcji.")
    else:
        print("Surowe dane (wiersze, kolumny):", surowe.shape)
        print(surowe["diagnoza"].value_counts())
        for nazwa, funkcja in [("wyczysc_podstawowo", wyczysc_podstawowo),
                               ("wyczysc", wyczysc)]:
            wynik = funkcja(surowe)
            if wynik is None:
                print(f"\n{nazwa}() - jeszcze nie napisana.")
            else:
                czyste, raport = wynik
                print(f"\n{nazwa}(): tabela {czyste.shape}")
                for klucz, wartosc in raport.items():
                    print(f"   {klucz}: {wartosc}")