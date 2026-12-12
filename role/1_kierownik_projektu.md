# Karta roli: kierownik projektu

**Twój plik:** `main.py`, oraz `PLAN.md` i `RAPORT.md`

**Twój cel:** jeden program, który przechodzi od surowych plików do
`wyniki/predykcje.csv`. Odpowiadasz za całość, nie za najtrudniejszy kod.

## Gotowe, gdy

`python main.py` kończy się bez błędu, wypisuje dokładność modelu i punkt
odniesienia, a po dostaniu nowych próbek zapisuje `predykcje.csv`.

## Kolejność pracy

| Kiedy | Co robisz |
| --- | --- |
| Planowanie (15 min) | Prowadzisz rozdanie ról. Wypełniasz z zespołem `PLAN.md`. Sprawdzasz, że u każdego działa `python main.py`. |
| Sprint 1, etap A | Piszesz `ocen_wariant()` i krok 3-4 w `main()`. Pracujesz na danych próbnych (`UZYJ_DANYCH_PROBNYCH = True`). Potrzebujesz do tego `podziel`, `dokladnosc`, `punkt_odniesienia` i `KlasyfikatorCentroidow`, więc pilnujesz, żeby powstały najpierw. |
| Sprint 1, etap B | Gdy inżynier danych odda `wczytaj` i `wyczysc_podstawowo`, piszesz etap B w `przygotuj_dane()` i przełączasz na prawdziwe dane. |
| Sprint 2 | Tabela porównania wariantów, wybór genów od analityka, standaryzacja, krok 5 (predykcje), `RAPORT.md`. |
| Nowe próbki (10 min) | Kopiujesz `nowe_probki.csv` do folderu `dane/`, uruchamiasz `main.py`, oddajesz `predykcje.csv`. |
| Demo | Prowadzisz: każda osoba mówi o swoim module, Ty o całości i wyniku. |

## Od kogo dostajesz, komu oddajesz

- Dostajesz: funkcje od wszystkich czterech ról.
- Oddajesz: działający program i plik predykcji prowadzącemu.

## Jak prowadzić zespół

- Na początku każdego sprintu spotkanie na 3 minuty: co zrobiłem, co robię, co mnie blokuje. Zapisz w `PLAN.md`.
- Uruchamiaj `python sprawdz.py` co kilkanaście minut. Widzisz, kto utknął.
- Jeśli ktoś utknął dłużej niż 10 minut, posadź obok osobę, która skończyła.
- Krok 5 napisz i przetestuj wcześniej. Na finał jest tylko 10 minut.

## Bonus

Regresja: czy z ekspresji któregoś genu da się przewidzieć wiek pacjenta?
Wzór: Skrypt_36 ze slajdów (`np.linalg.lstsq`). Możesz oddać to zadanie
osobie, która skończyła swoją część.

## Gdzie szukać pomocy

Podręcznik: Moduły i import (s. 53), Wyjątki (s. 49), f-stringi (s. 18),
Praca z plikami (s. 48). Slajd „Data Science: etapy”.
