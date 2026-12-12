# Karta roli: ewaluator

**Twój plik:** `ocena.py` (w Sprincie 2 także własny `testy.py`)

**Twój cel:** uczciwie zmierzyć, jak dobry jest model. Jesteś w zespole
osobą, która mówi „sprawdzam”. Bez Twoich liczb nikt nie wie, czy zmiana
w kodzie coś poprawiła, czy popsuła.

## Gotowe, gdy

`python sprawdz.py ocena` pokazuje `[ OK ]` przy wszystkich czterech
elementach, a zespół ma tabelę porównującą warianty.

## Kolejność pracy

| Kiedy | Funkcja | Co ma robić |
| --- | --- | --- |
| Sprint 1 | `podziel` | Losowe 75% próbek do uczenia, 25% do testu, zawsze ten sam podział. |
| Sprint 1 | `dokladnosc` | Odsetek trafnych diagnoz. |
| Sprint 1 | `punkt_odniesienia` | Wynik strategii „zawsze najczęstsza klasa”. |
| Sprint 2 | `macierz_pomylek` | Tabela: prawdziwa diagnoza a diagnoza modelu. |
| Sprint 2 | `testy.py` | Kilka asercji sprawdzających moduły kolegów. |

Gdy `podziel` działa, **od razu powiedz o tym inżynierowi modelu
i kierownikowi**. Dostają od Ciebie dane do uczenia.

## Trzy zasady uczciwego pomiaru

1. Modelu nie sprawdza się na próbkach, na których się uczył.
2. Wszyscy w zespole używają tego samego podziału (to samo ziarno). Inaczej wyników nie da się porównać.
3. Model jest coś wart dopiero wtedy, gdy bije punkt odniesienia.

## Twoja rola w Sprincie 2

- Z kierownikiem układasz tabelę wariantów: które czyszczenie, które geny, który model, jaka dokładność.
- Patrzysz na macierz pomyłek: czy model częściej przeocza chorych, czy niepotrzebnie alarmuje zdrowych?
- Piszesz `testy.py`. Przykład asercji:

```python
import dane
surowe = dane.wczytaj("dane/ekspresja.csv", "dane/probki.csv")
czyste, raport = dane.wyczysc(surowe)
assert czyste.isna().sum().sum() == 0, "W czystych danych są braki!"
assert set(czyste["diagnoza"]) == {"chora", "kontrola"}, "Złe etykiety!"
print("Testy danych przeszły.")
```

## Pytania, na które masz znać odpowiedź na demie

- Jaką dokładność ma model, a jaką punkt odniesienia?
- Zbiór testowy ma kilkadziesiąt próbek. Ile punktów procentowych „waży” jedna próbka?
- Jakie błędy model robi częściej?

## Od kogo dostajesz, komu oddajesz

- Dostajesz: czystą tabelę od inżyniera danych i przewidziane diagnozy od inżyniera modelu.
- Oddajesz: `X_tren, y_tren, X_test, y_test` inżynierowi modelu; dokładność i macierz pomyłek zespołowi.

## Bonus

`walidacja_krzyzowa`: zamiast jednego podziału pięć, każdy kawałek danych
raz jest zbiorem testowym. Wynik to średnia z pięciu pomiarów.

## Gdzie szukać pomocy

Podręcznik: Listy (s. 25), Słowniki (s. 33), `collections.Counter` (s. 54),
NumPy (s. 61), Pandas (s. 64).
