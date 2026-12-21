# Tworzymy bezpieczny plik app.py wymuszający przeładowanie modułu magazyn.py
app_py_content = """
import streamlit as st
import pandas as pd
import importlib
import magazyn as mg

# Wymuszenie przeładowania modułu magazyn, aby zapobiec błędom pamięci podręcznej (AttributeError) w Streamlit Cloud
importlib.reload(mg)

st.set_page_config(page_title="System Zarządzania Magazynem", layout="centered")

st.title("📦 Magazyn Herbaty z Wyceną - Etap 1")
st.write("Aplikacja zarządzająca stanem ilościowym i finansowym w pamięci (Session State).")

if "towary" not in st.session_state:
    st.session_state["towary"] = mg.generuj_towary(seed=42)

with st.form("formularz_operacji"):
    st.subheader("Wprowadź operację")
    nazwa_towaru = st.text_input("Nazwa towaru:", placeholder="np. Matcha Latte").strip()
    ilosc = st.number_input("Ilość:", min_value=1, step=1, value=1)
    cena_jednostkowa = st.number_input("Cena jednostkowa (PLN):", min_value=0.01, step=0.5, value=25.00)
    operacja = st.selectbox("Typ operacji:", ["Przyjęcie", "Wydanie"])
    zatwierdz = st.form_submit_button("Zatwierdź operację")

if zatwierdz:
    if not nazwa_towaru:
        st.error("Błąd: Nazwa towaru nie może być pusta!")
    else:
        try:
            if operacja == "Przyjęcie":
                st.session_state["towary"] = mg.przyjecie(
                    st.session_state["towary"], nazwa_towaru, ilosc, cena_jednostkowa
                )
                st.success(f"Pomyślnie przyjęto {ilosc} szt. towaru '{nazwa_towaru}' w cenie {cena_jednostkowa:.2f} zł/szt.!")
            elif operacja == "Wydanie":
                st.session_state["towary"] = mg.wydanie(
                    st.session_state["towary"], nazwa_towaru, ilosc
                )
                st.success(f"Pomyślnie wydano {ilosc} szt. towaru '{nazwa_towaru}'!")
        except ValueError as e:
            st.error(f"Błąd: {e}")

st.subheader("Aktualny stan magazynu")
st.dataframe(st.session_state["towary"], use_container_width=True)

col1, col2 = st.columns(2)
with col1:
    laczna_ilosc = mg.oblicz_calkowity_stan(st.session_state["towary"])
    st.metric(label="Łączna liczba jednostek w magazynie", value=f"{laczna_ilosc} szt.")
with col2:
    calkowita_wartosc = mg.oblicz_wartosc_magazynu(st.session_state["towary"])
    st.metric(label="Całkowita wartość magazynu", value=f"{calkowita_wartosc:,.2f} PLN")
"""
with open("app.py", "w", encoding="utf-8") as f:
    f.write(app_py_content.strip())
print("Zaktualizowano plik app.py o mechanizm reload modułu po lewej stronie!")
