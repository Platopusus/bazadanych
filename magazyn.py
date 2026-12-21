# Tworzymy plik magazyn.py zawierający logikę magazynową
magazyn_py_content = """
import pandas as pd
import random

def generuj_towary(seed=42):
    \"\"\"
    Generuje początkowy stan magazynu z użyciem generatora pseudolosowego.
    \"\"\"
    # Ustalamy ziarno losowości dla powtarzalności wyników
    rng = random.Random(seed)
    
    # Przykładowe towary dla wariantu: Herbaciarnia / Sklep z herbatą
    nazwy_towarow = [
        "matcha latte", "matcha cherry", "hojicha", "czarna herbata", 
        "matcha podlaska", "zielona herbata", "herbata jaśminowa", "earl grey"
    ]
    
    # Tworzymy listę słowników z losowymi stanami początkowymi (od 5 do 50 sztuk)
    dane = []
    for nazwa in nazwy_towarow:
        liczba = rng.randint(5, 50)
        dane.append({"nazwa": nazwa, "liczba": liczba})
        
    # Zwracamy jako czysty DataFrame o zadanej strukturze
    return pd.DataFrame(dane, columns=["nazwa", "liczba"])

def przyjecie(df, nazwa, n):
    \"\"\"
    Przyjmuje towar do magazynu. Jeśli istnieje - zwiększa liczbę. 
    Jeśli nie istnieje - dodaje nowy wiersz.
    \"\"\"
    # Zawsze pracujemy na kopii obiektu
    nowy_df = df.copy()
    nazwa_lower = nazwa.strip().lower()
    
    # Sprawdzamy czy towar już istnieje w kolumnie 'nazwa'
    maska = nowy_df['nazwa'].str.lower() == nazwa_lower
    
    if maska.any():
        # Zwiększamy stan magazynowy bez przypisań łańcuchowych (używamy .loc)
        indeks = nowy_df[maska].index[0]
        nowy_df.loc[indeks, 'liczba'] += int(n)
    else:
        # Tworzymy nowy wiersz w postaci DataFrame do konkatenacji
        nowy_wiersz = pd.DataFrame([{"nazwa": nazwa.strip(), "liczba": int(n)}])
        nowy_df = pd.concat([nowy_df, nowy_wiersz], ignore_index=True)
        
    return nowy_df

def wydanie(df, nazwa, n):
    \"\"\"
    Wydaje towar z magazynu. Zgłasza ValueError przy błędach.
    \"\"\"
    nowy_df = df.copy()
    nazwa_lower = nazwa.strip().lower()
    
    # Sprawdzamy czy towar istnieje
    maska = nowy_df['nazwa'].str.lower() == nazwa_lower
    
    if not maska.any():
        raise ValueError("Podany towar nie istnieje w magazynie!")
        
    indeks = nowy_df[maska].index[0]
    aktualny_stan = nowy_df.loc[indeks, 'liczba']
    
    if aktualny_stan < n:
        raise ValueError(f"Niewystarczająca ilość towaru! Dostępne: {aktualny_stan}, żądane: {n}")
        
    # Zmniejszamy stan (jeśli wynik wyniesie 0, towar nadal zostaje w tabeli)
    nowy_df.loc[indeks, 'liczba'] -= int(n)
    return nowy_df

def oblicz_calkowity_stan(df):
    \"\"\"
    Dodatkowa funkcja pomocnicza: Sumuje wszystkie jednostki towarów w magazynie.
    \"\"\"
    return int(df['liczba'].sum())
"""
with open("magazyn.py", "w", encoding="utf-8") as f:
    f.write(magazyn_py_content.strip())
print("Utworzono plik magazyn.py")
