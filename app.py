import streamlit as st
from chatbot import FAQChatbot

st.title("🎓 College Admission FAQ Chatbot")
st.write("Ask me anything about admissions, fees, courses, and placements.")

@st.cache_resource
def load_bot():
    return FAQChatbot()
bot = load_bot()

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

if prompt := st.chat_input("Ask your question... e.g. What is the fee structure?"):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.write(prompt)
    answer = bot.get_answer(prompt)
    st.session_state.messages.append({"role": "assistant", "content": answer})
    with st.chat_message("assistant"):
        st.write(answer)