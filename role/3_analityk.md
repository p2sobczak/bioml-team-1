# Karta roli: analityk

**Twój plik:** `eksploracja.py`

**Twój cel:** powiedzieć zespołowi, które geny odróżniają chorych od
kontroli, i pokazać to na wykresach. To Ty odpowiadasz na pytanie
laboratorium: „które geny są markerami?”.

## Gotowe, gdy

`python sprawdz.py eksploracja` pokazuje `[ OK ]` przy wszystkich sześciu
elementach, a w folderze `wyniki/` są trzy pliki PNG.

## Kolejność pracy

| Kiedy | Funkcja | Co ma robić |
| --- | --- | --- |
| Sprint 1 | `srednie_w_grupach` | Średnia każdego genu u chorych i w kontroli. |
| Sprint 1 | `wykres_pudelkowy` | Rozkład jednego genu w obu grupach, zapis do PNG. |
| Sprint 2 | `ranking_genow` | Geny od najlepszego markera do najsłabszego. |
| Sprint 2 | `wybierz_geny` | Lista najlepszych genów bez prawie-kopii. |
| Sprint 2 | `wykres_korelacji` | Macierz korelacji z podpisami. |
| Sprint 2 | `wykres_rozrzutu` | Dwa najlepsze geny, kolor według diagnozy. |

Gdy `wybierz_geny` działa, **przekaż listę genów kierownikowi i inżynierowi
modelu**. To zwykle podnosi dokładność modelu.

## Na jakich danych pracujesz

Zaczynasz na `dane/czyste_probka.csv` (40 próbek). Gdy inżynier danych odda
pełną tabelę, powtórz analizę na niej: wnioski z 240 próbek są pewniejsze
niż z 40. Sprawdź, czy ranking się zmienił.

## Pytania, na które masz znać odpowiedź na demie

- Które geny wybraliście i dlaczego właśnie te?
- Które geny wyglądają na bezużyteczne dla diagnozy?
- Co widać na macierzy korelacji poza przekątną?
- Czy na wykresie rozrzutu dwie grupy da się rozdzielić „na oko”?

## Od kogo dostajesz, komu oddajesz

- Dostajesz: czystą tabelę od inżyniera danych.
- Oddajesz: listę `wybrane_geny` (inżynier modelu, kierownik) i trzy wykresy (zespół, demo).

## Bonus

Czy dwa laboratoria mierzą tak samo? Porównaj średnie genów między `Lab1`
i `Lab2` (kolumna `laboratorium` jest w pełnej tabeli).

## Gdzie szukać pomocy

Podręcznik: Pandas (s. 64), Wizualizacja danych (s. 68).
Slajdy: Skrypt_4-8 (`describe`), Skrypt_9 (wykres pudełkowy),
Skrypt_14-15 (korelacja), Skrypt_24-25 (`groupby`, sortowanie).
