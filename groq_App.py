import streamlit as st
from dotenv import load_dotenv
import os

from langchain_groq import ChatGroq

load_dotenv()

llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=0.7,
    groq_api_key=os.getenv("GROQ_API_KEY")
)

st.title("LangChain + Groq")

question = st.text_input("Ask a question")

if question:
    response = llm.invoke(question)
    st.write(response.content)