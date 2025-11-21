import streamlit as st
from openai import OpenAI

client = OpenAI()

st.title("🤖 Simulation d'entretien")

if "cv_text" not in st.session_state:
    st.warning("Veuillez d’abord importer un CV dans la page 1.")
    st.stop()

if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "system", "content": f"Tu es un recruteur RH. Voici le CV du candidat : {st.session_state['cv_text']} Pose des questions pertinentes basées sur son profil."}
    ]

for msg in st.session_state.messages:
    st.chat_message(msg["role"]).write(msg["content"])

prompt = st.chat_input("Répondre à la question…")

if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})
    st.chat_message("user").write(prompt)

    completion = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=st.session_state.messages
    )

    reply = completion.choices[0].message["content"]
    st.session_state.messages.append({"role": "assistant", "content": reply})
    st.chat_message("assistant").write(reply)
