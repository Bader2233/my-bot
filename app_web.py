import streamlit as st
from gemini_core import ask

st.set_page_config(page_title="Bado Chat", page_icon="🤖", layout="centered")

st.title("🤖 Bado Chatbot")
st.caption("Powered by Bado team via session cookie")

# Historique dans la session
if "messages" not in st.session_state:
    st.session_state.messages = []

# Affichage des messages
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# Input utilisateur
if prompt := st.chat_input("Écris ton message..."):
    # Affiche le message user
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Appel Gemini
    with st.chat_message("Bado assistant"):
        with st.spinner("Bado réfléchit..."):
            response = ask(prompt)
        st.markdown(response)

    st.session_state.messages.append({"role": "assistant", "content": response})
