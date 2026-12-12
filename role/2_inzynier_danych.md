# Karta roli: inżynier danych

**Twój plik:** `dane.py`

**Twój cel:** z dwóch surowych plików zrobić jedną czystą tabelę i umieć
powiedzieć, co było nie tak i co z tym zrobiłeś. Od jakości Twojej pracy
zależy wynik całego zespołu: model uczy się na tym, co mu dasz.

## Gotowe, gdy

`python sprawdz.py dane` pokazuje `[ OK ]` przy wszystkich pięciu elementach.

## Kolejność pracy

| Kiedy | Funkcja | Co ma robić |
| --- | --- | --- |
| Sprint 1 | `wczytaj` | Dwa pliki CSV połączone po `id_probki`; brak pliku zgłasza `BladDanych`. |
| Sprint 1 | `ujednolic_etykiety` | W kolumnie `diagnoza` zostają tylko `chora` i `kontrola`. |
| Sprint 1 | `wyczysc_podstawowo` | Etykiety, duplikaty, usunięcie wierszy z brakami. Zwraca tabelę i raport. |
| Sprint 2 | `wyczysc` | Stałe kolumny, wartości odstające, braki uzupełnione medianą. Zostaje 240 próbek. |

Gdy `wyczysc_podstawowo` działa, **od razu powiedz o tym kierownikowi**.
Cały zespół czeka na ten moment, żeby przejść z danych próbnych na prawdziwe.

## Zacznij od śledztwa

Zanim cokolwiek naprawisz, obejrzyj dane. W konsoli Pythona:

```python
import pandas as pd
e = pd.read_csv("dane/ekspresja.csv")
p = pd.read_csv("dane/probki.csv")
print(e.shape, p.shape)                  # czy liczba wierszy się zgadza?
print(e.info())                          # gdzie są braki?
print(e.describe().round(2))             # czy któraś kolumna wygląda dziwnie?
print(e.duplicated().sum())              # ile jest duplikatów?
print(p["diagnoza"].value_counts())      # ile jest zapisów diagnozy?
```

W danych ukryto kilka rodzajów wad. Zapisuj każdą znalezioną: trafi do raportu.

## Od kogo dostajesz, komu oddajesz

- Dostajesz: `dane/ekspresja.csv` i `dane/probki.csv`.
- Oddajesz analitykowi i ewaluatorowi: `DataFrame` z kolumnami `id_probki`,
  geny, `wiek`, `plec`, `diagnoza` oraz słownik-raport.

## Bonus

Na początku `wyczysc` sprawdź, czy tabela ma wymagane kolumny. Jeśli nie,
zgłoś `BladDanych` z czytelnym komunikatem.

## Gdzie szukać pomocy

Podręcznik: Pliki (s. 48), Wyjątki (s. 49), Łańcuchy znaków (s. 18),
Pandas i brakujące dane (s. 64).
Slajdy: Skrypt_1-3 (wczytanie, `info`), Skrypt_20-22 (filtrowanie, usuwanie
kolumn, `nunique`), Skrypt_34 (wartości odstające).
