# 🎓 Campus Copilot – AI Multi-Agent Student Success Platform

## 📌 Overview

Campus Copilot is an AI-powered multi-agent student assistant that helps students learn, plan, and prepare for their careers. It uses Google Gemini AI to provide intelligent assistance through specialized AI agents.

This project was developed as part of the **Kaggle AI Agents: Intensive Vibe Coding Capstone Project**.

---

## 🚀 Features

* 📚 Learning Agent

  * Explains complex topics in simple language
  * Gives definitions, examples, and summaries

* 📅 Planner Agent

  * Creates personalized study plans
  * Helps organize learning goals

* 📄 Resume Agent

  * Improves resume content
  * Suggests professional wording
  * Provides resume enhancement tips

* 🤖 Multi-Agent Routing

  * Automatically selects the correct AI agent based on the user's request.

* 🌐 Streamlit Web Interface

  * Clean and interactive user interface
  * Easy to use

---

## 🛠 Technologies Used

* Python
* Google Gemini API
* Google ADK
* Streamlit
* Python Dotenv

---
## 🏗️ System Architecture

![Architecture](images/architecture.png)

## workflow

User

↓

Streamlit Web Interface

↓

Coordinator Agent

↓

Learning Agent | Planner Agent | Resume Agent

↓

Google Gemini API

---

## 📦 Installation

```bash
pip install streamlit google-genai google-adk python-dotenv
```

Create a `.env` file

```
GEMINI_API_KEY=YOUR_API_KEY
```

Run

```bash
python -m streamlit run app.py
```

---

## 🎯 Future Improvements

* PDF Notes Summarizer
* Quiz Generator
* Flashcard Generator
* Voice Assistant
* Calendar Integration
* MCP Tool Integration

---

## 👩‍💻 Author

Developed by JOTHI A

B.Sc Artificial Intelligence & Machine Learning

---

## 📜 License

This project is developed for educational purposes.
