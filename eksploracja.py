"""ROLA: ANALITYK                                            plik: eksploracja.py

Twoje zadanie: zrozumieć dane i powiedzieć zespołowi, które geny naprawdę
odróżniają chorych od kontroli. Pokazujesz to liczbami i wykresami.

Co dostajesz:   czystą tabelę od inżyniera danych
                (na start: dane/czyste_probka.csv - 40 czystych próbek)
Co oddajesz:    ranking genów, listę wybrane_geny, trzy wykresy PNG
Kto na to czeka: inżynier modelu i kierownik (lista genów do modelu),
                cały zespół (wykresy na demo)

Kolejność pracy:
  SPRINT 1:  srednie_w_grupach -> wykres_pudelkowy
  SPRINT 2:  ranking_genow -> wybierz_geny -> wykres_korelacji -> wykres_rozrzutu

Jak sprawdzać swoją pracę:
  python eksploracja.py   - podgląd na pliku próbnym, wykresy w folderze wyniki/
  python sprawdz.py       - lista: co już działa, a co jeszcze nie

Gdzie szukać pomocy: podręcznik - Pandas (s. 64), Wizualizacja danych (s. 68);
  slajdy - Skrypt_4-8 (describe), 9 (pudełkowy), 14-15 (korelacja),
  24-25 (groupby, sortowanie).

ZACZNIJ OD OBEJRZENIA DANYCH. Wpisz w konsoli Pythona:
    import pandas as pd
    tabela = pd.read_csv("dane/czyste_probka.csv")
    print(tabela.head())
    print(tabela.describe().round(2))
    print(tabela["diagnoza"].value_counts())
"""
import os

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns


def kolumny_genow(tabela):
    """GOTOWE. Zwraca listę nazw kolumn z genami: ['GenA', 'GenB', ...]."""
    return [kolumna for kolumna in tabela.columns if kolumna.startswith("Gen")]


# =====================================================================
# SPRINT 1
# =====================================================================

def srednie_w_grupach(tabela):
    """Średnia ekspresja każdego genu osobno u chorych i w kontroli.

    Zwraca: DataFrame, w którym WIERSZE to geny, a KOLUMNY to 'chora' i 'kontrola':
                  chora  kontrola
        GenA       6.38      4.90
        GenB       6.47      6.27
        ...
    """
    # KROK 1. Pogrupuj próbki według diagnozy i policz średnie genów:
    #             tabela.groupby("diagnoza")[kolumny_genow(tabela)].mean()
    #         Wynik ma diagnozy w wierszach, a geny w kolumnach.
    #
    # KROK 2. Obróć tabelę (transpozycja), żeby geny były w wierszach:  .T
    #
    # KROK 3. Zwróć wynik.
    #
    # Popatrz na wynik: przy których genach dwie liczby wyraźnie się różnią?
    
    srednie = tabela.groupby("diagnoza")[kolumny_genow(tabela)].mean()
    wynik = srednie.T
    return wynik



def wykres_pudelkowy(tabela, gen, folder="wyniki"):
    """Rozkład ekspresji jednego genu u chorych i w kontroli. Zapisuje PNG.

    Zwraca: ścieżkę zapisanego pliku, np. 'wyniki/pudelkowy_GenA.png'
    """
    os.makedirs(folder, exist_ok=True)          # GOTOWE: tworzy folder, jeśli go nie ma
    sciezka = os.path.join(folder, f"pudelkowy_{gen}.png")

    # KROK 1. Nowy rysunek:           plt.figure(figsize=(6, 4))
    # KROK 2. Wykres pudełkowy:       sns.boxplot(x="diagnoza", y=gen, data=tabela)
    # KROK 3. Tytuł i opisy osi:      plt.title(...), plt.xlabel(...), plt.ylabel(...)
    # KROK 4. Zapis i zamknięcie:     plt.tight_layout()
    #                                 plt.savefig(sciezka, dpi=120)
    #                                 plt.close()
    # KROK 5. return sciezka
    plt.figure(figsize=(6, 4))
    sns.boxplot(x="diagnoza", y=gen, data=tabela)
    plt.title(f"Ekspresja genu {gen}")
    plt.xlabel("Diagnoza")
    plt.ylabel("Poziom ekspresji")
    plt.tight_layout()
    plt.savefig(sciezka, dpi=120)
    plt.close()
    return sciezka


# =====================================================================
# SPRINT 2
# =====================================================================

def ranking_genow(tabela):
    """Porządkuje geny od najlepszego markera do najsłabszego.

    Miara "siły" genu:
        sila = |średnia chorych - średnia kontroli| / odchylenie standardowe genu
    Sama różnica średnich nie wystarczy: różnica 2 przy rozrzucie 1 to dużo,
    a różnica 2 przy rozrzucie 20 to nic.

    Zwraca: DataFrame z kolumnami srednia_chora, srednia_kontrola, sila,
            posortowany malejąco po kolumnie sila (indeks = nazwy genów).
    """
    # KROK 1. srednie = srednie_w_grupach(tabela)
    #
    # KROK 2. Różnica bez znaku:
    #             roznica = (srednie["chora"] - srednie["kontrola"]).abs()
    #
    # KROK 3. Rozrzut każdego genu w całej tabeli:
    #             rozrzut = tabela[kolumny_genow(tabela)].std()
    #
    # KROK 4. Złóż wynik w DataFrame:
    #             ranking = pd.DataFrame({
    #                 "srednia_chora": ...,
    #                 "srednia_kontrola": ...,
    #                 "sila": (roznica / rozrzut).round(2),
    #             })
    #
    # KROK 5. Posortuj:  ranking.sort_values("sila", ascending=False)  i zwróć.
    srednie = srednie_w_grupach(tabela)
    roznica = (srednie["chora"] - srednie["kontrola"]).abs()
    rozrzut = tabela[kolumny_genow(tabela)].std()

    ranking = pd.DataFrame({
        "srednia_chora": srednie["chora"],
        "srednia_kontrola": srednie["kontrola"],
        "sila": (roznica / rozrzut).round(2),
    })

    return ranking.sort_values("sila", ascending=False)


def wybierz_geny(tabela, ile=4, prog_korelacji=0.9):
    """Wybiera 'ile' najlepszych genów z rankingu, pomijając prawie-kopie.

    Jeśli dwa geny są ze sobą bardzo silnie skorelowane, drugi nie wnosi
    nowej informacji. Bierzemy tylko jeden z nich.

    Zwraca: listę nazw, np. ['GenA', 'GenJ', 'GenD', 'GenF']
    """
    # KROK 1. ranking = ranking_genow(tabela)
    #
    # KROK 2. Tabela korelacji między genami (wartości od 0 do 1):
    #             korelacje = tabela[kolumny_genow(tabela)].corr().abs()
    #         Pojedynczą wartość czytasz tak:  korelacje.loc["GenA", "GenB"]
    #
    # KROK 3. wybrane = []
    #         Przejdź po genach w kolejności rankingu:  for gen in ranking.index:
    #           - sprawdź, czy gen jest "kopią" któregoś już wybranego, czyli czy
    #             korelacje.loc[gen, inny] > prog_korelacji dla jakiegoś inny z wybrane
    #             (pętla for albo funkcja any(...))
    #           - jeśli nie jest kopią: wybrane.append(gen)
    #           - jeśli masz już 'ile' genów: break
    #
    # KROK 4. return wybrane
    ranking = ranking_genow(tabela)
    korelacje = tabela[kolumny_genow(tabela)].corr().abs()
    wybrane = []

    for gen in ranking.index:
        if len(wybrane) >= ile:
            break

        if not any(korelacje.loc[gen, inny] > prog_korelacji
                   for inny in wybrane):
            wybrane.append(gen)

    return wybrane


def wykres_korelacji(tabela, folder="wyniki"):
    """Macierz korelacji genów z podpisami osi (wzór: Skrypt_15). Zapisuje PNG.

    Zwraca: ścieżkę zapisanego pliku.
    """
    os.makedirs(folder, exist_ok=True)
    sciezka = os.path.join(folder, "korelacje.png")

    # KROK 1. korelacje = tabela[kolumny_genow(tabela)].corr()
    # KROK 2. fig, ax = plt.subplots(figsize=(7, 6))
    # KROK 3. obraz = ax.matshow(korelacje, cmap="coolwarm", vmin=-1, vmax=1)
    #         fig.colorbar(obraz)
    # KROK 4. Podpisy osi nazwami genów:
    #             pozycje = list(range(len(korelacje.columns)))
    #             ax.set_xticks(pozycje); ax.set_xticklabels(korelacje.columns, rotation=90)
    #             ax.set_yticks(pozycje); ax.set_yticklabels(korelacje.columns)
    # KROK 5. Tytuł, plt.tight_layout(), plt.savefig(sciezka, dpi=120), plt.close()
    # KROK 6. return sciezka
    #
    # Co widać poza przekątną? Powiedz o tym zespołowi.
    korelacje = tabela[kolumny_genow(tabela)].corr()

    fig, ax = plt.subplots(figsize=(7, 6))

    obraz = ax.matshow(korelacje, cmap="coolwarm", vmin=-1, vmax=1)
    fig.colorbar(obraz)

    pozycje = list(range(len(korelacje.columns)))

    ax.set_xticks(pozycje)
    ax.set_xticklabels(korelacje.columns, rotation=90)

    ax.set_yticks(pozycje)
    ax.set_yticklabels(korelacje.columns)

    plt.title("Macierz korelacji genów")
    plt.tight_layout()
    plt.savefig(sciezka, dpi=120)
    plt.close()

    return sciezka


def wykres_rozrzutu(tabela, gen_x, gen_y, folder="wyniki"):
    """Dwa geny na osiach, kolor punktu według diagnozy. Zapisuje PNG.

    To jest obraz tego, co "widzi" model: dwie chmury punktów.
    Zwraca: ścieżkę zapisanego pliku.
    """
    os.makedirs(folder, exist_ok=True)
    sciezka = os.path.join(folder, f"rozrzut_{gen_x}_{gen_y}.png")

    # KROK 1. plt.figure(figsize=(6, 5))
    # KROK 2. sns.scatterplot(x=gen_x, y=gen_y, hue="diagnoza", data=tabela, alpha=0.7)
    # KROK 3. (dla chętnych) dorysuj centroidy obu grup jako duże czarne znaczniki:
    #             centroidy = tabela.groupby("diagnoza")[[gen_x, gen_y]].mean()
    #             plt.scatter(centroidy[gen_x], centroidy[gen_y],
    #                         marker="X", s=250, color="black", label="centroidy")
    # KROK 4. Tytuł, plt.legend(), plt.tight_layout(), plt.savefig(...), plt.close()
    # KROK 5. return sciezka
    plt.figure(figsize=(6, 5))

    sns.scatterplot(x=gen_x, y=gen_y, hue="diagnoza",
                    data=tabela, alpha=0.7)

    centroidy = tabela.groupby("diagnoza")[[gen_x, gen_y]].mean()

    plt.scatter(centroidy[gen_x], centroidy[gen_y],
                marker="x", s=250, color="black",
                label="centroidy")

    plt.title(f"Ekspresja genów {gen_x} i {gen_y}")
    plt.legend()
    plt.tight_layout()
    plt.savefig(sciezka, dpi=120)
    plt.close()

    return sciezka


# BONUS: porównaj laboratoria. Czy średnia ekspresja genów różni się między
# Lab1 i Lab2? (kolumna "laboratorium" jest w pełnej tabeli od inżyniera danych;
# wzór: groupby jak w srednie_w_grupach).


# =====================================================================
# Szybki podgląd własnej pracy:  python eksploracja.py   (GOTOWE, nie zmieniaj)
# =====================================================================
if __name__ == "__main__":
    tabela = pd.read_csv("dane/czyste_probka.csv")
    print("Tabela próbna:", tabela.shape)

    kroki = [
        ("srednie_w_grupach", lambda: srednie_w_grupach(tabela).round(2)),
        ("wykres_pudelkowy", lambda: wykres_pudelkowy(tabela, "GenA")),
        ("ranking_genow", lambda: ranking_genow(tabela)),
        ("wybierz_geny", lambda: wybierz_geny(tabela)),
        ("wykres_korelacji", lambda: wykres_korelacji(tabela)),
        ("wykres_rozrzutu", lambda: wykres_rozrzutu(tabela, "GenA", "GenJ")),
    ]
    for nazwa, krok in kroki:
        try:
            wynik = krok()
        except (AttributeError, TypeError):
            wynik = None      # funkcja (albo ta, z której korzysta) jeszcze nie gotowa
        if wynik is None:
            print(f"\n{nazwa}() - jeszcze nie napisana.")
        else:
            print(f"\n{nazwa}():")
            print(wynik)
