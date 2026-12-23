import dane, ocena
from model import KlasyfikatorCentroidow

# --- dane ---
surowe = dane.wczytaj("dane/ekspresja.csv", "dane/probki.csv")
czyste, raport = dane.wyczysc(surowe)
geny_testowe = dane.kolumny_genow(czyste)
assert czyste[geny_testowe].isna().sum().sum() == 0, "W czystych danych są braki"
assert set(czyste["diagnoza"]) == {"chora", "kontrola"}, "Złe etykiety diagnozy"
assert czyste["id_probki"].is_unique, "W czystych danych są duplikaty"
print("dane: OK")

# --- podział ---
X_tren, y_tren, X_test, y_test = ocena.podziel(czyste, geny_testowe)
assert len(X_tren) + len(X_test) == len(czyste), "Podział gubi albo dubluje próbki"
assert len(X_tren) == len(y_tren) and len(X_test) == len(y_test), "X i y mają różne długości"
print("podział: OK")

# --- model ---
model = KlasyfikatorCentroidow().fit(X_tren, y_tren)
y_model = model.predict(X_test)
assert len(y_model) == len(y_test), "Model zwrócił złą liczbę diagnoz"
assert set(y_model) <= {"chora", "kontrola"}, "Model zwrócił nieznaną diagnozę"
klasa, odniesienie = ocena.punkt_odniesienia(y_tren, y_test)
assert ocena.dokladnosc(y_test, y_model) > odniesienie, "Model nie bije punktu odniesienia"
print("model: OK")