"""SPRAWDZARKA (GOTOWE - nie trzeba tu nic zmieniać).

Pokazuje, które funkcje zespołu już działają, a które są jeszcze do napisania.
Uruchamiajcie ją często:

    python sprawdz.py              - wszystkie role
    python sprawdz.py model        - tylko jedna rola: dane / eksploracja / model / ocena

Znaczenie wyników:
    [ OK ]   funkcja działa zgodnie z opisem
    [ .. ]   funkcja jeszcze nie napisana (zwraca None)
    [ !! ]   funkcja coś zwraca, ale nie to, czego oczekują koledzy - czytaj podpowiedź
"""
import os
import sys

import numpy as np
import pandas as pd


class NieGotowe(Exception):
    """Funkcja jeszcze nie napisana."""


def wymagaj(warunek, podpowiedz):
    if not warunek:
        raise AssertionError(podpowiedz)


def gotowe(wynik):
    if wynik is None:
        raise NieGotowe()
    return wynik


# ---------------------------------------------------------------- dane
def testy_dane():
    import dane

    def t_wczytaj():
        tabela = gotowe(dane.wczytaj("dane/ekspresja.csv", "dane/probki.csv"))
        wymagaj(isinstance(tabela, pd.DataFrame), "wczytaj() ma zwracać DataFrame")
        wymagaj("diagnoza" in tabela.columns and "GenA" in tabela.columns,
                "po połączeniu tabela ma mieć i geny, i kolumnę diagnoza (merge po id_probki)")
        wymagaj(len(tabela) == 246,
                f"po połączeniu powinno być 246 wierszy, jest {len(tabela)} (użyj how='inner')")

    def t_brak_pliku():
        try:
            wynik = dane.wczytaj("dane/nie_ma_takiego_pliku.csv", "dane/probki.csv")
        except dane.BladDanych:
            return
        except FileNotFoundError:
            raise AssertionError("brak pliku ma zgłaszać BladDanych, a nie FileNotFoundError "
                                 "(try / except + raise BladDanych)")
        gotowe(wynik)
        raise AssertionError("dla nieistniejącego pliku funkcja powinna zgłosić BladDanych")

    def surowe():
        return gotowe(dane.wczytaj("dane/ekspresja.csv", "dane/probki.csv"))

    def t_etykiety():
        tabela = gotowe(dane.ujednolic_etykiety(surowe()))
        etykiety = set(tabela["diagnoza"].unique())
        wymagaj(etykiety == {"chora", "kontrola"},
                f"diagnoza ma mieć tylko 'chora' i 'kontrola', a jest: {sorted(etykiety)}")

    def t_podstawowe():
        tabela, raport = gotowe(dane.wyczysc_podstawowo(surowe()))
        wymagaj(isinstance(raport, dict), "druga zwracana rzecz ma być słownikiem-raportem")
        wymagaj(tabela.isna().sum().sum() == 0, "w tabeli zostały brakujące wartości (dropna)")
        wymagaj(tabela["id_probki"].is_unique, "w tabeli zostały duplikaty (drop_duplicates)")
        wymagaj(set(tabela["diagnoza"].unique()) == {"chora", "kontrola"},
                "etykiety diagnozy nie są ujednolicone")

    def t_pelne():
        tabela, raport = gotowe(dane.wyczysc(surowe()))
        wymagaj(isinstance(raport, dict), "druga zwracana rzecz ma być słownikiem-raportem")
        wymagaj(len(tabela) == 240,
                f"pełne czyszczenie ma zostawić 240 próbek, zostało {len(tabela)} "
                "(nie usuwaj wierszy z brakami - uzupełnij je medianą)")
        wymagaj("GenH" not in tabela.columns, "kolumna o stałej wartości (GenH) nie została usunięta")
        geny = dane.kolumny_genow(tabela)
        wymagaj(tabela[geny].isna().sum().sum() == 0, "w genach zostały brakujące wartości (fillna)")
        wymagaj(tabela["GenG"].max() < 1,
                "w GenG zostały wartości 1000 razy za duże (reguła 1,5 x rozstęp kwartylowy)")

    return [("S1", "wczytaj", t_wczytaj),
            ("S1", "wczytaj: brak pliku -> BladDanych", t_brak_pliku),
            ("S1", "ujednolic_etykiety", t_etykiety),
            ("S1", "wyczysc_podstawowo", t_podstawowe),
            ("S2", "wyczysc", t_pelne)]


# --------------------------------------------------------- eksploracja
def testy_eksploracja():
    import eksploracja

    tabela = pd.read_csv("dane/czyste_probka.csv")
    markery = {"GenA", "GenC", "GenD", "GenF", "GenJ"}

    def t_srednie():
        wynik = gotowe(eksploracja.srednie_w_grupach(tabela))
        wymagaj(isinstance(wynik, pd.DataFrame), "ma zwracać DataFrame")
        wymagaj({"chora", "kontrola"} <= set(wynik.columns),
                "kolumny mają się nazywać 'chora' i 'kontrola' (nie zapomnij o .T)")
        wymagaj("GenA" in wynik.index, "wiersze mają być genami (nie zapomnij o .T)")

    def t_ranking():
        wynik = gotowe(eksploracja.ranking_genow(tabela))
        wymagaj("sila" in wynik.columns, "w rankingu brakuje kolumny 'sila'")
        wymagaj(list(wynik["sila"]) == sorted(wynik["sila"], reverse=True),
                "ranking ma być posortowany malejąco po kolumnie 'sila'")
        wymagaj(wynik.index[0] in markery,
                f"na pierwszym miejscu jest {wynik.index[0]} - to nie wygląda na marker, sprawdź wzór")

    def t_wybor():
        wynik = gotowe(eksploracja.wybierz_geny(tabela, ile=4))
        wymagaj(isinstance(wynik, list) and len(wynik) == 4, "ma zwracać listę 4 nazw genów")
        wymagaj(not ({"GenC", "GenD"} <= set(wynik)),
                "wybrano jednocześnie GenC i GenD, a to prawie ten sam gen (sprawdź korelację)")

    def wykres(funkcja, *argumenty):
        def test():
            sciezka = gotowe(funkcja(tabela, *argumenty, "wyniki"))
            wymagaj(isinstance(sciezka, str) and os.path.exists(sciezka),
                    "funkcja ma zapisać plik PNG i zwrócić jego ścieżkę")
        return test

    return [("S1", "srednie_w_grupach", t_srednie),
            ("S1", "wykres_pudelkowy", wykres(eksploracja.wykres_pudelkowy, "GenA")),
            ("S2", "ranking_genow", t_ranking),
            ("S2", "wybierz_geny", t_wybor),
            ("S2", "wykres_korelacji", wykres(eksploracja.wykres_korelacji)),
            ("S2", "wykres_rozrzutu", wykres(eksploracja.wykres_rozrzutu, "GenA", "GenJ"))]


# --------------------------------------------------------------- model
def testy_model():
    import model

    X = np.array([[1.0, 1.0], [1.2, 0.8], [0.8, 1.2], [5.0, 5.0], [4.8, 5.2], [5.2, 4.8]])
    y = np.array(["kontrola", "kontrola", "kontrola", "chora", "chora", "chora"])
    nowe = np.array([[0.9, 1.1], [5.1, 4.9], [1.5, 1.5]])
    oczekiwane = ["kontrola", "chora", "kontrola"]

    def klasyfikator(utworz):
        def test():
            m = utworz()
            gotowe(m.fit(X, y))                       # fit ma zwracać self
            wynik = gotowe(m.predict(nowe))
            wymagaj(isinstance(wynik, np.ndarray), "predict() ma zwracać tablicę NumPy (np.array)")
            wymagaj(list(wynik) == oczekiwane,
                    f"dla próbek testowych oczekiwano {oczekiwane}, a jest {list(wynik)}")
        return test

    def t_centroidy_fit():
        m = model.KlasyfikatorCentroidow()
        gotowe(m.fit(X, y))
        wymagaj(hasattr(m, "centroidy") and hasattr(m, "klasy"),
                "fit() ma zapisać self.klasy i self.centroidy")
        wymagaj(np.asarray(m.centroidy).shape == (2, 2),
                "self.centroidy ma mieć tyle wierszy, ile klas, i tyle kolumn, ile genów")

    def t_standaryzator():
        skaler = model.Standaryzator()
        gotowe(skaler.fit(X))
        Z = gotowe(skaler.transform(X))
        wymagaj(np.allclose(Z.mean(axis=0), 0), "po standaryzacji średnia każdej kolumny ma być 0")
        wymagaj(np.allclose(Z.std(axis=0), 1), "po standaryzacji odchylenie każdej kolumny ma być 1")
        Z2 = skaler.transform(nowe)
        wymagaj(not np.allclose(Z2.mean(axis=0), 0),
                "transform() ma używać średnich zapamiętanych w fit(), a nie liczyć nowych")

    return [("S1", "KlasyfikatorCentroidow.fit", t_centroidy_fit),
            ("S1", "KlasyfikatorCentroidow.predict", klasyfikator(model.KlasyfikatorCentroidow)),
            ("S2", "Standaryzator", t_standaryzator),
            ("S2", "KlasyfikatorKNN", klasyfikator(lambda: model.KlasyfikatorKNN(k=3)))]


# --------------------------------------------------------------- ocena
def testy_ocena():
    import ocena

    tabela = pd.read_csv("dane/czyste_probka.csv")
    geny = [k for k in tabela.columns if k.startswith("Gen")]
    a = np.array(["chora", "chora", "kontrola", "kontrola"])
    b = np.array(["chora", "kontrola", "kontrola", "kontrola"])

    def t_podziel():
        X_tren, y_tren, X_test, y_test = gotowe(ocena.podziel(tabela, geny))
        wymagaj(X_tren.shape == (30, len(geny)) and X_test.shape == (10, len(geny)),
                f"dla 40 próbek oczekiwano 30 treningowych i 10 testowych, "
                f"jest {X_tren.shape} i {X_test.shape}")
        wymagaj(len(y_tren) == 30 and len(y_test) == 10, "y ma mieć tyle elementów, ile X ma wierszy")
        drugi = ocena.podziel(tabela, geny)
        wymagaj(np.array_equal(X_test, drugi[2]),
                "dwa wywołania z tym samym ziarnem dały różne podziały (użyj default_rng(ziarno))")
        trzy = ocena.podziel(tabela, geny[:3])
        wymagaj(trzy[0].shape[1] == 3, "podziel() ma brać tylko kolumny z listy 'geny'")

    def t_dokladnosc():
        wynik = gotowe(ocena.dokladnosc(a, b))
        wymagaj(abs(wynik - 0.75) < 1e-9, f"dla przykładu z opisu oczekiwano 0.75, jest {wynik}")
        wymagaj(ocena.dokladnosc(a, a) == 1.0, "identyczne tablice powinny dać 1.0")

    def t_odniesienie():
        y_tren = np.array(["kontrola"] * 6 + ["chora"] * 4)
        klasa, wynik = gotowe(ocena.punkt_odniesienia(y_tren, a))
        wymagaj(klasa == "kontrola", f"najczęstsza klasa to 'kontrola', a zwrócono '{klasa}'")
        wymagaj(abs(wynik - 0.5) < 1e-9, f"oczekiwano dokładności 0.5, jest {wynik}")

    def t_macierz():
        wynik = gotowe(ocena.macierz_pomylek(a, b))
        wymagaj(isinstance(wynik, pd.DataFrame), "ma zwracać DataFrame (pd.crosstab)")
        wymagaj(int(wynik.to_numpy().sum()) == 4, "suma wszystkich pól ma być równa liczbie próbek")
        wymagaj(int(wynik.loc["chora", "kontrola"]) == 1,
                "wiersze = prawdziwa diagnoza, kolumny = diagnoza modelu (sprawdź kolejność)")

    return [("S1", "podziel", t_podziel),
            ("S1", "dokladnosc", t_dokladnosc),
            ("S1", "punkt_odniesienia", t_odniesienie),
            ("S2", "macierz_pomylek", t_macierz)]


# ---------------------------------------------------------------------
ROLE = [("dane", "INŻYNIER DANYCH (dane.py)", testy_dane),
        ("eksploracja", "ANALITYK (eksploracja.py)", testy_eksploracja),
        ("model", "INŻYNIER MODELU (model.py)", testy_model),
        ("ocena", "EWALUATOR (ocena.py)", testy_ocena)]


def uruchom(test):
    """Zwraca (znaczek, podpowiedź)."""
    try:
        test()
        return "[ OK ]", ""
    except NieGotowe:
        return "[ .. ]", "do napisania"
    except AssertionError as blad:
        return "[ !! ]", str(blad)
    except Exception as blad:                       # każdy inny błąd w kodzie zespołu
        if isinstance(blad, (TypeError, AttributeError)) and "NoneType" in str(blad):
            return "[ .. ]", "do napisania (funkcja albo ta, z której korzysta, zwraca None)"
        return "[ !! ]", f"błąd w kodzie: {type(blad).__name__}: {blad}"


def main():
    wybrana = sys.argv[1] if len(sys.argv) > 1 else None
    if wybrana and wybrana not in [klucz for klucz, _, _ in ROLE]:
        print("Nieznana rola. Do wyboru: dane, eksploracja, model, ocena")
        return

    razem_ok = 0
    razem = 0
    for klucz, tytul, zbuduj_testy in ROLE:
        if wybrana and wybrana != klucz:
            continue
        print(f"\n{tytul}")
        try:
            testy = zbuduj_testy()
        except Exception as blad:
            print(f"  [ !! ] nie da się zaimportować modułu: {type(blad).__name__}: {blad}")
            continue
        for sprint, nazwa, test in testy:
            znaczek, podpowiedz = uruchom(test)
            razem += 1
            razem_ok += znaczek == "[ OK ]"
            linia = f"  {znaczek} {sprint}  {nazwa}"
            if podpowiedz:
                linia += f"\n            -> {podpowiedz}"
            print(linia)

    print(f"\nDziała {razem_ok} z {razem} sprawdzanych elementów.")
    if not wybrana:
        if os.path.exists("wyniki/predykcje.csv"):
            print("Plik wyniki/predykcje.csv istnieje.")
        else:
            print("Pliku wyniki/predykcje.csv jeszcze nie ma (powstaje w main.py, krok 5).")


if __name__ == "__main__":
    main()
