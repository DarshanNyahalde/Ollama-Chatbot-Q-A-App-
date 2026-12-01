import streamlit as st
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_ollama import ChatOllama
from dotenv import load_dotenv


load_dotenv()



prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful assistant"),
    ("human", "Question : {Question}")
])

def generate_llm(model, temperature, query):
    model = ChatOllama(model=model, temperature=temperature)
    parser = StrOutputParser()
    chain = prompt | model | parser
    result = chain.invoke({'Question': query})
    return result

st.title("Ollama Chatbot (Q & A App)")

query_user = st.text_input("Hey What's your Query ?")

st.sidebar.title("Settings")

temperature = st.sidebar.slider(
    "Temperature:",
    min_value=0.0,
    max_value=2.0,
    value=1.0
)

model_name = st.sidebar.selectbox(
    "Model is :",
    ['llama3.2:latest ', 'gemma3:1b','qwen2.5-coder:1.5b ']
)

response = generate_llm(model_name, temperature, query_user)

if st.button("Answer"):
    if query_user:
        st.write(response)
    else:
        st.warning("Hey Please write some query")
