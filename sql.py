import streamlit as st
import os

# Safely load dotenv if installed
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate

# Page Configuration
st.set_page_config(
    page_title="SQL Injection Prevention Chatbot",
    page_icon="🛡️",
)

# Title
st.title("🛡️ AI SQL Injection Prevention Awareness Bot")

st.write(
    """
    Welcome to the AI SQL Injection Prevention Awareness Bot! 
    This chatbot helps users understand SQL Injection attacks, 
    database security, prevention techniques, secure coding practices,
    and best practices to protect applications from SQL vulnerabilities.
    """
)

st.write(
    "Enter your query below, and the chatbot will provide secure database guidance."
)

# User Question Input
question = st.text_area(
    "Enter your SQL Security Question:",
    placeholder="Example: What is SQL Injection? How can I prevent SQL attacks?",
    height=150
)

# Fetch GROQ_API_KEY from environment or Streamlit Secrets
groq_api_key = os.getenv("GROQ_API_KEY")
if not groq_api_key and "GROQ_API_KEY" in st.secrets:
    groq_api_key = st.secrets["GROQ_API_KEY"]

# Chatbot Response
if st.button("Ask SQL Security AI"):
    if not question.strip():
        st.warning("Please enter a question before submitting.")
    elif not groq_api_key:
        st.error("🔑 GROQ_API_KEY is missing! Please set `GROQ_API_KEY` in Streamlit Cloud Secrets (App Settings > Secrets) or in your `.env` file.")
    else:
        with st.spinner("Analyzing and generating security guidance..."):
            try:
                llm = ChatGroq(
                    model="llama-3.1-8b-instant",
                    temperature=0.0,
                    api_key=groq_api_key,
                )

                prompt = ChatPromptTemplate.from_template(
                    """
                    You are an SQL Security Expert.

                    Your role is to answer only SQL Injection and Database Security related questions.

                    Topics Include:
                    - SQL Injection Attacks
                    - Types of SQL Injection
                    - Authentication Bypass Attacks
                    - Database Security
                    - Secure SQL Queries
                    - Prepared Statements
                    - Parameterized Queries
                    - Input Validation
                    - Stored Procedures Security
                    - ORM Security
                    - Database Access Control
                    - Web Application Security
                    - OWASP SQL Injection Prevention
                    - Secure Coding Practices
                    - Vulnerability Testing
                    - Database Monitoring

                    If the user asks anything outside SQL Injection or Database Security,
                    respond with:

                    "Sorry, I can only answer SQL Injection and Database Security related questions. Please ask a question related to SQL security."

                    User Question:
                    {question}

                    Provide the response with:

                    1. Simple Explanation
                    2. How the Attack Works (Conceptually)
                    3. Prevention Techniques
                    4. Secure Coding Practices
                    5. Best Practices
                    6. Security Precautions

                    Avoid providing harmful attack instructions or malicious SQL payloads.
                    Focus only on awareness, prevention, and defensive security.
                    """
                )

                chain = prompt | llm

                response = chain.invoke(
                    {
                        "question": question
                    }
                )

                st.success(response.content)
            except Exception as e:
                st.error(f"An error occurred: {str(e)}")
