
# 🚀 Agentic AI Career & Job Analytics

An AI-powered career assistant that analyzes resumes, matches candidate skills with job and internship descriptions, identifies missing skills, and generates personalized learning plans and job application messages.

## 📌 Project Overview

The Agentic AI Career & Job Analytics system helps students and job seekers understand their career opportunities using Artificial Intelligence and Large Language Models (LLMs).

Users can upload their resumes, compare their skills with job requirements, discover skill gaps, generate personalized learning roadmaps, and explore job opportunities.

## ✨ Features

- 📄 Resume Analysis: Upload and analyze PDF resumes.
- 🎯 Job Matching: Compare resume skills with job descriptions.
- 🔍 Skill Gap Analysis: Identify missing technical skills.
- 📚 Personalized Learning Plan: Generate career learning roadmaps.
- 🌐 Job Search: Search for job and internship opportunities.
- ✉️ Application Message Generator: Generate professional application messages.
- 🤖 AI Career Assistant: Ask career-related questions using RAG.
- 🗄️ Vector Database: Store and retrieve relevant information using ChromaDB.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend development |
| Streamlit | Web application interface |
| LangChain | LLM integration and RAG workflows |
| Llama 3.2 | Local language model |
| Ollama | Run LLM locally |
| ChromaDB | Vector database |
| RAG | Document retrieval and AI responses |
| DuckDuckGo Search | Web search |
| PyPDF | PDF text extraction |

## 📂 Project Structure

```text
Agentic-AI-Career-Job-Analytics/
│
├── app.py
├── resume_analyzer.py
├── job_matcher.py
├── career_agent.py
├── rag_pipeline.py
├── web_search.py
├── utils.py
├── requirements.txt
├── .gitignore
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/prajudhamane8010/Agentic-AI-Career-Job-Analytics.git
```

### 2. Open the project folder

```bash
cd Agentic-AI-Career-Job-Analytics
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Install and start Ollama

Download Ollama from:

https://ollama.com/

Pull the Llama model:

```bash
ollama pull llama3.2
```

If your project uses a separate embedding model, pull that model too:

```bash
ollama pull nomic-embed-text
```

### 7. Run the application

```bash
streamlit run app.py
```

## 🔄 Project Workflow

1. User uploads a PDF resume.
2. The system extracts resume information and technical skills.
3. User enters a job or internship description.
4. The system compares candidate skills with required skills.
5. Missing skills are identified.
6. The AI generates a personalized learning plan.
7. The application generates professional job application messages.
8. RAG retrieves relevant information from ChromaDB to answer career-related questions.

## 🧠 RAG Architecture

The application uses Retrieval-Augmented Generation (RAG).

- Documents are converted into text.
- Text is divided into smaller chunks.
- Embeddings represent the text numerically.
- ChromaDB stores the vector representations.
- Relevant information is retrieved when a user asks a question.
- The LLM generates an answer using the retrieved context.

## 🎯 Project Objective

The objective is to help students and job seekers:

- Understand their current skills.
- Find suitable job opportunities.
- Identify missing skills.
- Improve their technical knowledge.
- Prepare personalized job applications.

## 🚀 Future Enhancements

- Advanced Agentic AI tool orchestration.
- Semantic resume and job matching.
- Advanced resume parsing.
- Personalized job recommendations.
- Interview preparation assistant.
- User profiles and application tracking.

## 👨‍💻 Author

**Praju Dhamane**

GitHub: https://github.com/prajudhamane8010


