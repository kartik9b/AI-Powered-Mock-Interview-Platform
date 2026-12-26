# AI-Powered-Mock-Interview-Platform
An Offline-First Approach to Modern Career Preparation
# AI-Powered Mock Interview Platform 🤖

An **offline-first**, full-stack technical interview simulator powered by a localized Large Language Model (**Llama 3 8B via Ollama**). Designed for complete data privacy, zero API costs, and adaptive technical evaluation.

---

## ✨ Features

* **100% Offline & Private:** Runs entirely on local hardware using Ollama—no cloud API keys required and no candidate data leaves your machine.
* **Role-Based Personas:** Dynamically loads role-specific skill sets from `config/interview_config.json` (Data Scientist, Data Analyst, Machine Learning Engineer).
* **Adaptive Difficulty:** Toggle between **Junior**, **Mid-Level**, and **Senior** technical rounds via the sidebar slider.
* **Stateful Conversation History:** Maintains session context across turns so the AI asks relevant follow-up questions.
* **Structured Evaluation & Scoring:** Supports on-demand grading (1–10 scale) with feedback on technical accuracy, clarity, and missing concepts.
* **Live System Health Status:** Real-time sidebar indicator (`Ollama Engine: Connected`) confirming local backend connectivity.

---

## 🏗️ System Architecture

The application uses a decoupled three-tier local architecture:

```text
┌─────────────────────┐      JSON / REST      ┌─────────────────────┐      Local API      ┌─────────────────────┐
│  Streamlit Frontend │  ◄─────────────────►  │   FastAPI Backend   │  ◄───────────────►  │  Ollama (Llama 3)   │
│  (localhost:8501)   │                       │  (localhost:8000)   │                     │  (localhost:11434)  │
└─────────────────────┘                       └─────────────────────┘                     └─────────────────────┘
        UI & State                              Prompting & Config                          Local LLM Inference
