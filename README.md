# 💧 AI Water Tracker App

An AI-powered water intake tracking application built with **Streamlit**, **LangChain**, and **Ollama**.  
The app helps users log their daily water intake and provides friendly, AI-generated hydration feedback.

---

## 🚀 Features

- Log daily water intake (in ml)
- View water intake history with charts
- AI-powered hydration feedback using a local LLM (Ollama)
- Simple and interactive Streamlit UI
- Local SQLite database for storage

---

## 🛠 Tech Stack

- **Python**
- **Streamlit** – UI
- **LangChain** – LLM orchestration
- **Ollama** – Local LLM (Llama 3.2)
- **SQLite** – Database
- **Pandas** – Data handling

---

## 📂 Project Structure

water_tracker_app/
│
├── dashboard.py # Streamlit app
├── src/
│ ├── agent.py # AI logic using LangChain + Ollama
│ ├── database.py # Database operations
│ └── logger.py # Logging configuration
│
├── README.md
├── .gitignore
└── requirements.txt
---

## ▶️ How to Run the App

### 1️⃣ Clone the repository
```bash
git clone https://github.com/<your-username>/<repo-name>.git
cd water_tracker_app

pip install -r requirements.txt

ollama run llama3.2:1b

streamlit run dashboard.py
