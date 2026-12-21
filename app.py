# Tworzymy plik app.py zawierający interfejs Streamlit
app_py_content = """
import streamlit as st
import pandas as pd
import magazyn as mg

st.set_page_config(page_title="System Zarządzania Magazynem", layout="centered")

st.title("📦 Magazyn Herbaty - Etap 1")
st.write("Aplikacja demonstracyjna działająca w pamięci RAM (Session State).")

# Inicjalizacja danych w sesji (generowane tylko raz)
if "towary" not in st.session_state:
    st.session_state["towary"] = mg.generuj_towary(seed=42)

# Formularz operacji magazynowych
with st.form("formularz_operacji"):
    st.subheader("Wprowadź operację")
    
    nazwa_towaru = st.text_input("Nazwa towaru:", placeholder="np. Matcha Latte").strip()
    ilosc = st.number_input("Ilość:", min_value=1, step=1, value=1)
    operacja = st.selectbox("Typ operacji:", ["Przyjęcie", "Wydanie"])
    
    zatwierdz = st.form_submit_button("Zatwierdź operację")

# Obsługa wysłania formularza
if zatwierdz:
    if not nazwa_towaru:
        st.error("Błąd: Nazwa towaru nie może być pusta!")
    else:
        try:
            if operacja == "Przyjęcie":
                st.session_state["towary"] = mg.przyjecie(st.session_state["towary"], nazwa_towaru, ilosc)
                st.success(f"Pomyślnie przyjęto {ilosc} szt. towaru '{nazwa_towaru}'!")
            elif operacja == "Wydanie":
                st.session_state["towary"] = mg.wydanie(st.session_state["towary"], nazwa_towaru, ilosc)
                st.success(f"Pomyślnie wydano {ilosc} szt. towaru '{nazwa_towaru}'!")
        except ValueError as e:
            # Wyświetlenie błędu zgłoszonego przez logikę biznesową
            st.error(f"Błąd: {e}")

# Prezentacja aktualnego stanu magazynowego
st.subheader("Aktualna lista towarów")
st.dataframe(st.session_state["towary"], use_container_width=True)

# Wizualizacja dodatkowej funkcji (podsumowanie sumaryczne)
laczna_ilosc = mg.oblicz_calkowity_stan(st.session_state["towary"])
st.metric(label="Łączna liczba jednostek w magazynie", value=laczna_ilosc)
"""
with open("app.py", "w", encoding="utf-8") as f:
    f.write(app_py_content.strip())
print("Utworzono plik app.py")
