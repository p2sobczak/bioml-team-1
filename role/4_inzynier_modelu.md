# Karta roli: inżynier modelu

**Twój plik:** `model.py`

**Twój cel:** klasyfikator, który uczy się na próbkach ze znaną diagnozą
i przewiduje diagnozę dla nowych. Piszesz go ręcznie w NumPy.

## Gotowe, gdy

`python sprawdz.py model` pokazuje `[ OK ]` przy wszystkich czterech elementach.

## Kolejność pracy

| Kiedy | Klasa | Co ma robić |
| --- | --- | --- |
| Sprint 1 | `KlasyfikatorCentroidow` | `fit` liczy „przeciętną próbkę” każdej grupy, `predict` przypisuje próbkę do bliższej. |
| Sprint 2 | `Standaryzator` | Sprowadza każdy gen do średniej 0 i odchylenia 1. |
| Sprint 2 | `KlasyfikatorKNN` | Głosowanie `k` najbliższych sąsiadów. |

Gdy `KlasyfikatorCentroidow` działa, **od razu powiedz o tym kierownikowi
i ewaluatorowi**. Bez Twojej klasy zespół nie ma czego mierzyć.

## Pomysł w jednym obrazku

Narysuj na kartce dwie osie (dwa geny), dwie chmury punktów (chorzy
i kontrola) i postaw krzyżyk w środku każdej chmury. Te krzyżyki to
centroidy. Nowy punkt należy do tej grupy, do której krzyżyka ma bliżej.
Twój kod robi to samo, tylko dla wielu genów naraz.

## Jak pracować, zanim są dane

Nie czekaj na nikogo. `python model.py` testuje Twoje klasy na czterech
wymyślonych próbkach, gdzie poprawna odpowiedź jest oczywista. Dopiero gdy
to działa, kierownik podłącza prawdziwe dane.

## Pytania, na które masz znać odpowiedź na demie

- Co dokładnie zapamiętuje Twój model po `fit`?
- Dlaczego standaryzacja tak mocno zmienia wynik?
- Dlaczego średnią i odchylenie do standaryzacji liczy się tylko na części treningowej?

## Od kogo dostajesz, komu oddajesz

- Dostajesz od ewaluatora: tablice NumPy `X_tren`, `y_tren`, `X_test`.
- Oddajesz ewaluatorowi i kierownikowi: tablicę NumPy z diagnozami.

## Bonus

Porównaj swój model z gotowym z biblioteki `scikit-learn`
(`pip install scikit-learn`, klasa `NearestCentroid` albo `KNeighborsClassifier`).
Czy wyniki są takie same?

## Gdzie szukać pomocy

Podręcznik: Funkcje (s. 38), Programowanie obiektowe i dziedziczenie (s. 45),
NumPy (s. 61), `collections.Counter` (s. 54).
Na górze pliku `model.py` jest ściąga z NumPy.
