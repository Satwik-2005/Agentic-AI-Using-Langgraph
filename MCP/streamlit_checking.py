import streamlit as st

st.set_page_config(
    page_title="MCP Chatbot",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 LangGraph MCP Chatbot")

st.success("Streamlit is working!")

st.write("If you can see this, the frontend is working.")

user_input = st.chat_input("Ask something...")

if user_input:
    st.write("You entered:", user_input)