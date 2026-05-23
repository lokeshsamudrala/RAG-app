# 🧠 RAG App — Retrieval-Augmented Generation from Scratch

> A minimal, production-inspired RAG pipeline built **without LangChain** — pure Python, real tools, real understanding.

---

## 📌 What is this?

This project implements a **Retrieval-Augmented Generation (RAG)** system from scratch using:

- 📄 **PyMuPDF** — PDF parsing
- ✂️ **Custom chunking** — sliding window text splitting
- 🔢 **OpenAI Embeddings** — semantic vector representation
- 🗄️ **ChromaDB** — local vector store
- 🤖 **Anthropic Claude** — context-aware answer generation

The system answers questions grounded in your document — and says **"I don't know"** when the answer isn't there.

---

## 🏗️ Architecture

```
PDF Document
     │
     ▼
┌─────────────┐
│  PyMuPDF    │  ← Extract raw text page by page
└─────────────┘
     │
     ▼
┌─────────────┐
│   Chunker   │  ← Split text into overlapping 500-char chunks
└─────────────┘
     │
     ▼
┌──────────────────────┐
│  OpenAI Embeddings   │  ← Convert chunks → vectors
└──────────────────────┘
     │
     ▼
┌─────────────┐
│   ChromaDB  │  ← Store & retrieve vectors locally
└─────────────┘
     │
     ▼
┌──────────────────────────────┐
│  Claude (Anthropic)          │  ← Generate answer from context
│  + System Prompt Guardrails  │
└──────────────────────────────┘
     │
     ▼
   Answer
```

---

## ✅ Prerequisites

Make sure you have the following before running this project:

| Requirement | Version |
|-------------|---------|
| Python | `3.9+` |
| OpenAI API Key | [Get one here](https://platform.openai.com/api-keys) |
| Anthropic API Key | [Get one here](https://console.anthropic.com/) |

---

## 📦 Installation

**1. Clone the repository**

```bash
git clone https://github.com/your-username/rag-app.git
cd rag-app
```

**2. Create a virtual environment**

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

**3. Install dependencies**

```bash
pip install pymupdf openai anthropic chromadb python-dotenv
```

**4. Set up environment variables**

Create a `.env` file in the root directory:

```env
OPENAI_API_KEY=your_openai_key_here
ANTHROPIC_API_KEY=your_anthropic_key_here
```

---

## 🚀 Usage

**1. Add your PDF**

Place your PDF in the project root and update the `path` variable in `rag.py`:

```python
path = "/your/path/to/document.pdf"
```

**2. Run the app**

```bash
python rag.py
```

**3. Ask a question**

Inside `rag.py`, update the query at the bottom:

```python
print(query("What is Lokesh's experience?"))
```

---

## 🧪 Example Output

**In-context question:**
```
Q: What is Lokesh's experience?
A: Lokesh Samudrala is an AI Software Engineer with x years of experience,
   having worked at companies like XYZ and XYZ...
```

**Out-of-context question:**
```
Q: What is Surya's experience?
A: I don't know.
```

---

## 📁 Project Structure

```
rag-app/
├── rag.py               # Main RAG pipeline
├── .env                 # API keys (never commit this!)
├── .gitignore           # Excludes .env and other sensitive files
├── requirements.txt     # Python dependencies
└── README.md            # You are here
```

---

## 🔒 .gitignore

Make sure your `.gitignore` includes:

```
.env
__pycache__/
*.pyc
venv/
```

---

## 🛣️ Roadmap

- [x] PDF loading with PyMuPDF
- [x] Text chunking (sliding window)
- [x] OpenAI embeddings
- [x] ChromaDB vector storage
- [x] Claude generation with guardrails
- [x] Out-of-context handling
- [ ] Persistent ChromaDB storage
- [ ] Smarter semantic chunking
- [ ] Multi-PDF support
- [ ] Simple CLI or UI interface

---

## 🙋 Author

**Lokesh Samudrala** — AI Software Engineer  
Built as a hands-on learning project to understand RAG internals without relying on frameworks like LangChain.

---

## 📄 License

MIT License — free to use, modify, and share.