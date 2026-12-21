# Tworzymy plik magazyn.py bezpośrednio w środowisku Colab
magazyn_py_content = """
import pandas as pd
import random

def generuj_towary(seed=42):
    \"\"\"
    Generuje początkowy stan magazynu z użyciem generatora pseudolosowego wraz z cenami.
    \"\"\"
    rng = random.Random(seed)
    nazwy_towarow = [
        "matcha latte", "matcha cherry", "hojicha", "czarna herbata",
        "matcha podlaska", "zielona herbata", "herbata jaśminowa", "earl grey"
    ]
    dane = []
    for nazwa in nazwy_towarow:
        liczba = rng.randint(5, 50)
        cena = round(rng.uniform(10.0, 100.0), 2)
        dane.append({"nazwa": nazwa, "liczba": liczba, "cena": cena})
    return pd.DataFrame(dane, columns=["nazwa", "liczba", "cena"])

def przyjecie(df, nazwa, n, cena):
    \"\"\"
    Przyjmuje towar do magazynu. Jeśli istnieje - zwiększa liczbę.
    Jeśli to nowy towar - dopisuje go z podaną ceną.
    \"\"\"
    nowy_df = df.copy()
    nazwa_lower = nazwa.strip().lower()
    maska = nowy_df['nazwa'].str.lower() == nazwa_lower

    if maska.any():
        indeks = nowy_df[maska].index[0]
        nowy_df.loc[indeks, 'liczba'] += int(n)
        nowy_df.loc[indeks, 'cena'] = float(cena)
    else:
        nowy_wiersz = pd.DataFrame([{"nazwa": nazwa.strip(), "liczba": int(n), "cena": float(cena)}])
        nowy_df = pd.concat([nowy_df, nowy_wiersz], ignore_index=True)
    return nowy_df

def wydanie(df, nazwa, n):
    \"\"\"
    Wydaje towar z magazynu. Zgłasza ValueError przy błędach.
    \"\"\"
    nowy_df = df.copy()
    nazwa_lower = nazwa.strip().lower()
    maska = nowy_df['nazwa'].str.lower() == nazwa_lower

    if not maska.any():
        raise ValueError("Podany towar nie istnieje w magazynie!")

    indeks = nowy_df[maska].index[0]
    aktualny_stan = nowy_df.loc[indeks, 'liczba']

    if aktualny_stan < n:
        raise ValueError(f"Niewystarczająca ilość towaru! Dostępne: {aktualny_stan}, żądane: {n}")

    nowy_df.loc[indeks, 'liczba'] -= int(n)
    return nowy_df

def oblicz_calkowity_stan(df):
    \"\"\"Sumuje wszystkie jednostki sztuk towarów w magazynie.\"\"\"
    return int(df['liczba'].sum())

def oblicz_wartosc_magazynu(df):
    \"\"\"Oblicza sumaryczną wartość finansową wszystkich towarów (ilość * cena).\"\"\"
    return float((df['liczba'] * df['cena']).sum())
"""
with open("magazyn.py", "w", encoding="utf-8") as f:
    f.write(magazyn_py_content.strip())
print("Utworzono plik magazyn.py w katalogu po lewej stronie!")
