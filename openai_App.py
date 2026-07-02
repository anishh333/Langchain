import streamlit as st
from dotenv import load_dotenv
import os
from langchain_openai import ChatOpenAI

load_dotenv()

st.title("LangChain with OpenAI")

question = st.text_input("Enter your question")

llm = ChatOpenAI(
    model="gpt-4.1-mini",
    temperature=0.7,
)

if question:
    response = llm.invoke(question)
    st.write(response.content)