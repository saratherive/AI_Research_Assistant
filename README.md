# 🔬 AI Research Assistant

An intelligent **AI-powered research tool** that helps users explore any topic by generating questions, retrieving content, and summarizing insights.

---

## 📸 UI Preview

![AI Research Assistant UI](assets/UI-Preview.png)

---

## 🌟 Overview

AI Research Assistant is built using **LangChain + Groq + Streamlit**, designed to:

* 📌 Take a research topic as input
* ❓ Generate relevant research questions
* 📚 Retrieve detailed content
* 📝 Summarize findings
* 🔑 Extract key insights

It acts like a **mini research analyst**, helping you quickly understand any topic.

---

## ✨ Features

🔹 **Topic Input**
Enter any research topic (e.g., Artificial Intelligence, Climate Change)

🔹 **Research Question Generation**
Creates 5 meaningful questions to guide exploration

🔹 **Content Retrieval**
Generates detailed answers based on the questions

🔹 **Parallel Processing**
Simultaneously generates:

* Summary 📝
* Keywords 🔑

🔹 **Memory Support**
Remembers previous research topics using session memory 🧠

---

## 🧠 Concepts Used

This project demonstrates key LangChain concepts:

* 🔄 **Sequential Chain**
  topic → questions → content

* ⚡ **Parallel Chain (RunnableParallel)**
  summary + keywords

* 🧩 **Prompt Templates**
  Structured prompts for each stage

* 🧠 **Memory (InMemoryChatMessageHistory)**
  Maintains conversation state

---

## 🛠️ Tech Stack

| Tool              | Purpose                 |
| ----------------- | ----------------------- |
| 🐍 Python         | Core programming        |
| ⚡ Streamlit       | UI Interface            |
| 🔗 LangChain      | LLM orchestration       |
| 🚀 Groq (LLaMA 3) | Fast LLM inference      |
| 🔐 dotenv         | Secure API key handling |

---

## 📂 Project Structure

AI-Research-Assistant/
│
├── app.py
├── .env
├── requirements.txt
├── assets/
│   └── screenshot.png
└── README.md

---

## ⚙️ Installation & Setup

### 1️⃣ Clone the repository

git clone https://github.com/your-username/AI-Research-Assistant.git
cd AI-Research-Assistant

---

### 2️⃣ Create virtual environment

python -m venv .venv
source .venv/bin/activate   # Mac/Linux
.venv\Scripts\activate      # Windows

---

### 3️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

**OR (Recommend using `pyproject.toml` with uv):**

```bash
uv pip install -e .
```

---

### 4️⃣ Setup environment variables

Create a `.env` file:

GROQ_API_KEY=your_api_key_here

---

### 5️⃣ Run the app

streamlit run app.py

---

## 🧪 Example Workflow

User enters: **"Artificial Intelligence"**

AI generates:

* ❓ Research Questions
* 📚 Detailed Content
* 📝 Summary
* 🔑 Keywords

---

## 🧩 Code Highlights

### 🔹 Sequential Flow

topic → questions → content

---

### 🔹 Parallel Processing

```python
pipeline = RunnableParallel(
    summary=summary_chain,
    keywords=keyword_chain
)
```

---

### 🔹 Example Prompt

```python
topic_prompt = PromptTemplate.from_template("""
You are a helpful research assistant
Generate 5 research questions for the given topic
{topic}.
""")
```

---

## 🚀 Future Improvements

* 🌐 Integrate real-time web search (SerpAPI, Tavily)
* 📊 Add visualization (mind maps, graphs)
* 💾 Persistent memory (database)
* 📄 Export research as PDF

---

## 🤝 Contributing

Contributions are welcome!

fork → clone → create branch → commit → PR 🚀

---

## 📜 License

This project is open-source under the **MIT License**.

---

## 💡 Inspiration

Built to simplify research and help users quickly gain structured knowledge 📚✨

---

## 👨‍💻 Author

**Sarath Erive** 💼 AI & Data Enthusiast

---

⭐ If you like this project, don’t forget to star the repo!
