# Hackathon BioML

## Zlecenie

Jesteście pracownią bioinformatyczną. Laboratorium diagnostyczne przysłało wam
wyniki badania krwi 240 osób: poziom ekspresji 12 genów u każdej z nich oraz
diagnozę (`chora` albo `kontrola`).

**Zadanie:** napisać program, który na podstawie ekspresji genów rozpozna, czy
próbka pochodzi od osoby chorej, i wskazać, które geny są markerami choroby.

**Finał:** pod koniec zajęć dostaniecie 60 nowych próbek bez diagnozy. Wasz
program ma je zdiagnozować i zapisać wynik do pliku `wyniki/predykcje.csv`.
Prowadzący zna prawdziwe diagnozy i ogłosi ranking zespołów.

Dane zbierały dwa laboratoria i są nieporządne. Znalezienie i naprawienie wad
jest częścią zadania.

## Start w 5 minut

```
python -m venv .venv
.venv\Scripts\activate              (macOS / Linux: source .venv/bin/activate)
pip install -r requirements.txt
python main.py
python sprawdz.py
```

`python main.py` powinien wypisać pięć kroków, z których większość jest
jeszcze „do napisania”. `python sprawdz.py` pokaże listę 19 elementów
ze znaczkiem `[ .. ]`. Waszym celem jest zamienić je na `[ OK ]`.

## Co jest w paczce

| Plik | Dla kogo | Co to jest |
| --- | --- | --- |
| `README.md` | wszyscy | ten opis |
| `PLAN.md` | kierownik + zespół | plan pracy do wypełnienia w pierwszych 15 minutach |
| `RAPORT.md` | kierownik + zespół | raport końcowy do wypełnienia |
| `role/` | każdy swoją | karta roli: cel, kolejność pracy, od kogo i komu |
| `dane.py` | inżynier danych | szkielet: wczytanie i czyszczenie |
| `eksploracja.py` | analityk | szkielet: statystyki, wybór genów, wykresy |
| `model.py` | inżynier modelu | szkielet: klasyfikatory |
| `ocena.py` | ewaluator | szkielet: podział danych, dokładność |
| `main.py` | kierownik projektu | szkielet: program spinający całość |
| `sprawdz.py` | wszyscy | gotowa sprawdzarka postępu |
| `dane/ekspresja.csv` | wszyscy | surowe dane: `id_probki` + 12 genów |
| `dane/probki.csv` | wszyscy | surowe dane: `id_probki`, `wiek`, `plec`, `laboratorium`, `diagnoza` |
| `dane/czyste_probka.csv` | wszyscy | 40 już wyczyszczonych próbek, żeby każdy mógł zacząć od razu |

## Jak czytać szkielety

W każdym pliku `.py` funkcje mają już nazwy, parametry i opis tego, co mają
zwracać. **Tych nazw i parametrów nie zmieniajcie** - to umowa między wami.
Dzięki niej kod jednej osoby pasuje do kodu drugiej.

W środku każdej funkcji są komentarze `KROK 1`, `KROK 2`... Piszecie kod pod
komentarzami i na końcu usuwacie linię `pass`.

Każdy plik można uruchomić osobno (`python model.py`), żeby zobaczyć, co
zwracają wasze funkcje, bez czekania na resztę zespołu.

## Pięć ról

| Rola | Plik | Odpowiada za |
| --- | --- | --- |
| Kierownik projektu | `main.py`, `PLAN.md`, `RAPORT.md` | plan, spięcie modułów, predykcje, demo |
| Inżynier danych | `dane.py` | jedną czystą tabelę z dwóch surowych plików |
| Analityk | `eksploracja.py` | wybór genów-markerów i trzy wykresy |
| Inżynier modelu | `model.py` | klasyfikator z metodami `fit` i `predict` |
| Ewaluator | `ocena.py` | uczciwy pomiar jakości modelu |

Zespół 4-osobowy: kierownik jest też ewaluatorem.
Zespół 3-osobowy: dodatkowo inżynier danych jest analitykiem.

## Kto komu co przekazuje

| Od kogo | Do kogo | Co | W jakiej postaci |
| --- | --- | --- | --- |
| Inżynier danych | analityk, ewaluator | czyste dane | `DataFrame`: `id_probki`, geny, `wiek`, `plec`, `diagnoza` (`chora` / `kontrola`) |
| Analityk | inżynier modelu, kierownik | wybrane cechy | lista nazw kolumn, np. `["GenA", "GenF"]` |
| Ewaluator | inżynier modelu | dane do uczenia i testu | cztery tablice NumPy: `X_tren, y_tren, X_test, y_test` |
| Inżynier modelu | ewaluator, kierownik | przewidziane diagnozy | tablica NumPy z napisami `chora` / `kontrola` |

Dopóki inżynier danych nie skończy, wszyscy pracują na `dane/czyste_probka.csv`.

## Przebieg zajęć

| Czas | Blok | Cel |
| --- | --- | --- |
| 0:00-0:15 | Otwarcie | poznać zlecenie i zasady |
| 0:15-0:30 | Planowanie | rozdać role, wypełnić `PLAN.md`, uruchomić `main.py` |
| 0:30-1:15 | Sprint 1 | program wypisuje dokładność modelu i punkt odniesienia |
| 1:15-1:25 | Przerwa | |
| 1:25-2:10 | Sprint 2 | lepsze czyszczenie, wybór genów, standaryzacja, wykresy, raport |
| 2:10-2:20 | Nowe próbki | uruchomić program na `nowe_probki.csv`, oddać `predykcje.csv` |
| 2:20-2:45 | Dema | każda osoba pokazuje swoją część |
| 2:45-3:00 | Wyniki | ranking i podsumowanie |

Na początku każdego sprintu zespół robi krótkie spotkanie. Każdy mówi trzy
zdania: co zrobiłem, co robię teraz, co mnie blokuje.

## Punktacja (40 pkt)

| Za co | Pkt |
| --- | --- |
| `python main.py` przechodzi od surowych plików do `predykcje.csv` bez błędu | 10 |
| Dokładność na nowych próbkach (im wyższa, tym więcej) | 10 |
| Znalezione i obsłużone wady danych | 5 |
| Trzy czytelne wykresy i trafnie wskazane geny-markery | 5 |
| Praca zespołowa: `PLAN.md` na czas, każdy pisał swój moduł, każdy prezentuje | 6 |
| Jakość kodu: funkcje i klasy, opisowe nazwy, `try-except`, `with` | 4 |

## Format pliku na finał

`wyniki/predykcje.csv` ma mieć dokładnie dwie kolumny i 60 wierszy:

```
id_probki,diagnoza
N001,kontrola
N002,chora
...
```
