import os
import streamlit as st
import json
import time
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.chat_history import InMemoryChatMessageHistory
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables.history import RunnableWithMessageHistory

load_dotenv()
ENV_GROQ_API_KEY=os.getenv("GROQ_API_KEY","").strip()

#streamlit page config

st.set_page_config(
    page_title="C-BOT",
    layout='centered'
)
st.title("C-BOT")
st.caption("github: shayan071")

#sidebar
with st.sidebar:
    st.header(":material/settings: Settings")


    api_key_input=st.text_input(
        "Groq API Key (optional)",
        type="password"
    )
    ENV_GROQ_API_KEY= api_key_input.strip() if api_key_input.strip() else ENV_GROQ_API_KEY

    model_name=st.selectbox(
        "Choose a Model",
        [
            "openai/gpt-oss-120b",
            "llama-3.3-70b-versatile",
            "qwen/qwen3-32b"
        ],
        index=1 #second model by default
    )

    temperature=st.slider(
        "Temperature",
        min_value=0.0,
        max_value=1.0,
        value=0.1,
        step=0.1
    )

    tokens=st.slider(
        "Tokens",
        min_value=100,
        max_value=8048,
        value=2024,
        step=64
    )

    system_prompt=st.text_area(
        "System Prompt",
        value="Be clear, and concise.",
        height=100
    )