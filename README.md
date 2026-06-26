# 🔮 VRINDA — Personalized Document-based Chat Assistant

> An AI-powered document Q&A system with sub-second retrieval across 200+ page documents.

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=flat-square&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-3.0-000000?style=flat-square&logo=flask&logoColor=white)
![OpenAI](https://img.shields.io/badge/OpenAI-GPT--3.5-412991?style=flat-square&logo=openai&logoColor=white)
![FAISS](https://img.shields.io/badge/FAISS-Vector%20Search-1D9E75?style=flat-square)
![Status](https://img.shields.io/badge/Status-In%20Development-orange?style=flat-square)

---

## ✨ Features

- 📄 Upload **PDF, Word (.docx), or plain text** documents
- 🔍 **FAISS vector search** for sub-second semantic retrieval
- 🤖 **GPT-3.5 powered answers** with automatic fallback for out-of-context queries
- 💬 **Multi-session conversations** — context maintained across turns
- 🌐 Clean **Flask web interface** — no frontend framework needed

---

## 🗂️ Project Structure

```
vrinda/
├── app.py                  # Flask app & routes
├── chat_engine.py          # OpenAI chat + session history
├── document_processor.py   # Text extraction + FAISS indexing
├── templates/
│   └── index.html          # Web UI
├── uploads/                # Uploaded documents (gitignored)
├── requirements.txt
└── .gitignore
```

---

## ⚙️ Setup & Run

### 1. Clone the repo
```bash
git clone https://github.com/sunilkumaryadav/vrinda.git
cd vrinda
```

### 2. Create virtual environment
```bash
python -m venv venv
venv\Scripts\activate        # Windows
# or
source venv/bin/activate     # Mac/Linux
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Set your OpenAI API key
```bash
# Windows
set OPENAI_API_KEY=your_api_key_here

# Mac/Linux
export OPENAI_API_KEY=your_api_key_here
```

### 5. Run the app
```bash
python app.py
```
Visit `http://localhost:5000` in your browser.

---

## 🧠 How It Works

```
User uploads document
        │
        ▼
Text Extraction (PyMuPDF / python-docx)
        │
        ▼
Text Chunking (500 words, 50-word overlap)
        │
        ▼
Sentence Embeddings (all-MiniLM-L6-v2)
        │
        ▼
FAISS Index Built in Memory
        │
User asks question
        │
        ▼
Query Embedded → FAISS Search → Top-3 Chunks
        │
        ▼
GPT-3.5 generates answer using context
        │
        ▼
Answer returned with source reference
```

---

## 🛠️ Tech Stack

| Layer | Technology |
|-------|-----------|
| Backend | Python, Flask |
| AI / LLM | OpenAI GPT-3.5-turbo |
| Vector Search | FAISS (Facebook AI) |
| Embeddings | Sentence-Transformers |
| PDF Parsing | PyMuPDF (fitz) |
| Word Parsing | python-docx |
| Frontend | HTML, CSS, Vanilla JS |
| Database | MySQL (session storage) |

---

## 📌 Status

> 🚧 This project is currently in active development.
> Core pipeline is complete. UI improvements and MySQL session persistence coming soon.

---

## 👤 Author

**Sunil Kumar Yadav**
- 🌐 [GitHub](https://github.com/sunilkumaryadav)
- 💼 [LinkedIn](https://linkedin.com/in/sunil-kumar-yadav-ai)
- 📧 sunilkumaryadau1@gmail.com
