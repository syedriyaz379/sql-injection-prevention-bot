# 🛡️ AI SQL Injection Prevention Awareness Bot

An interactive AI chatbot built with **Streamlit**, **LangChain**, and **Groq (llama-3.1-8b-instant)** designed to provide awareness, best practices, and secure coding techniques against SQL Injection vulnerabilities.

---

## 🛠️ Project Structure
```text
sql/
├── app.py              # Main Streamlit Application
├── requirements.txt    # Python dependencies
├── .env                # API Keys and Environment configuration
├── .gitignore          # Files excluded from version control
└── README.md           # Project Documentation
```

---

## ⚙️ Setup & Local Execution

1. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Set Environment Variables**:
   Create a `.env` file in the root directory:
   ```env
   GROQ_API_KEY=your_groq_api_key_here
   ```

3. **Run Application**:
   ```bash
   streamlit run app.py
   ```

---

## ☁️ Deployment on Streamlit Community Cloud

1. Push this folder to a GitHub repository.
2. Visit [Streamlit Community Cloud](https://share.streamlit.io/).
3. Connect your GitHub repository and set `app.py` as the entrypoint file.
4. Add your `GROQ_API_KEY` under **App Settings > Secrets**:
   ```toml
   GROQ_API_KEY = "your_groq_api_key_here"
   ```
