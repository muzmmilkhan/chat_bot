import os

import streamlit as st
from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage
from dotenv import load_dotenv

load_dotenv()
llm = ChatOpenAI(model="gpt-4", base_url="https://api.euron.one/api/v1/euri", api_key=os.getenv("EURI_API_KEY"))

st.title("Chat Bot")
user_input = st.text_input("You: ")
if user_input:
    response = llm.invoke([
        SystemMessage("You are a helpful assistant."),
        HumanMessage(user_input),
    ])
    st.write(f"Bot: {response.content}")
