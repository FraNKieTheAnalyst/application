import streamlit as st

st.title("⚙️ Automatisation de candidature")

platform = st.selectbox("Plateforme :", ["LinkedIn", "Indeed", "WTTJ"])
job_title = st.text_input("Poste recherché")
location = st.text_input("Ville")

if st.button("Lancer l'automatisation 🚀"):
    st.success("Automatisation lancée ! (Intégrer votre script Selenium ici)")
