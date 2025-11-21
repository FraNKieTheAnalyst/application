import streamlit as st
import PyPDF2

st.title("📄 Upload & Analyse du CV")

uploaded_cv = st.file_uploader("Importer un CV (PDF)", type=["pdf"])

if uploaded_cv:
    st.success("CV importé avec succès !")

    # Extraire texte
    pdf_reader = PyPDF2.PdfReader(uploaded_cv)
    cv_text = ""
    for page in pdf_reader.pages:
        cv_text += page.extract_text()

    st.subheader("Texte extrait :")
    st.text_area("Contenu du CV", cv_text, height=300)

    # Stocker pour les autres pages
    st.session_state["cv_text"] = cv_text
