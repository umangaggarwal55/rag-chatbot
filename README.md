# 🤖 RAG Chatbot using LangGraph & Pinecone

A Retrieval-Augmented Generation (RAG) chatbot built using **Python**, **LangGraph**, **Pinecone**, **FastAPI**, and **Streamlit**.

This project was developed as part of the **AI Engineer Intern Technical Assessment** for **Appening Infotech**.

The chatbot answers user questions **strictly based on the Agentic AI eBook** by retrieving relevant context from a vector database before generating responses with an LLM. This minimizes hallucinations and ensures that answers are grounded in the provided knowledge base.

---

# 📌 Features

- 📄 PDF ingestion from the Agentic AI eBook
- ✂️ Automatic text chunking
- 🔍 Vector embeddings stored in Pinecone
- 🧠 LangGraph-based RAG workflow
- 🤖 LLM-powered answer generation
- 📚 Retrieves relevant context chunks
- 📊 Returns confidence score
- ⚡ FastAPI backend
- 💻 Streamlit Chat Interface
- 🔐 Environment variables using `.env`

---

# 🛠 Tech Stack

| Category | Technology |
|-----------|------------|
| Language | Python |
| Backend | FastAPI |
| UI | Streamlit |
| Workflow | LangGraph |
| Vector Database | Pinecone |
| LLM | Groq (Llama 3.3 70B Versatile) |
| PDF Processing | PyPDF |
| Environment Variables | python-dotenv |

---

# 📂 Project Structure

```
rag-chatbot/
│
├── images/
│   ├── chat-ui.png
│   ├── context.png
│
├── app.py                 # Streamlit UI
├── main.py                # FastAPI Backend
├── ingest.py              # PDF ingestion & indexing
├── rag_graph.py           # LangGraph workflow
├── requirements.txt
├── .env.example
├── .gitignore
├── README.md
└── LICENSE
```

---

# 🏗 System Architecture

```
                 Agentic AI PDF
                        │
                        ▼
               Text Extraction
                        │
                        ▼
                 Text Chunking
                        │
                        ▼
          Pinecone Vector Database
                        │
             User Question
                        │
                        ▼
               LangGraph Workflow
        ┌───────────────────────────┐
        │ Retrieve Relevant Chunks  │
        └──────────────┬────────────┘
                       │
                       ▼
              Generate Answer (LLM)
                       │
                       ▼
              FastAPI Response
                       │
                       ▼
                 Streamlit UI
```

---

# ⚙️ Installation

## 1. Clone Repository

```bash
git clone https://github.com/your-username/rag-chatbot.git

cd rag-chatbot
```

---

## 2. Create Virtual Environment

### Windows

```bash
python -m venv venv

venv\Scripts\activate
```

### Linux / macOS

```bash
python3 -m venv venv

source venv/bin/activate
```

---

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

# 🔐 Environment Variables

Create a `.env` file in the project root.

Example:

```env
GROQ_API_KEY=your_groq_api_key
PINECONE_API_KEY=your_pinecone_api_key
```

---

# 📥 PDF Ingestion

Run the ingestion script.

```bash
python ingest.py
```

This script will:

- Download the Agentic AI eBook
- Extract text
- Split into chunks
- Generate embeddings
- Store vectors in Pinecone

---

# 🚀 Run FastAPI Backend

```bash
uvicorn main:app --reload
```

Server runs on

```
http://127.0.0.1:8000
```

Health Check

```
GET /
```

---

# 💻 Run Streamlit UI

```bash
streamlit run app.py
```

Open

```
http://localhost:8501
```

---

# 📸 Project Screenshots

## Chat Interface

> Replace this image with your uploaded screenshot.

![Chat Interface](images/chat_ui.png)

The chatbot allows users to ask questions related to the Agentic AI eBook and generates responses grounded in the retrieved document context.

---

## Retrieved Context & Confidence Score

![Retrieved Context](images/context.png)

Each response displays:

- Final Answer
- Retrieved Context Chunks
- Confidence Score

making the generated answer transparent and verifiable.

---

# 🔄 Workflow

1. Download the PDF.
2. Extract text from all pages.
3. Split text into chunks.
4. Store embeddings in Pinecone.
5. Receive user question.
6. Retrieve Top-K relevant chunks.
7. Pass retrieved context to the LLM.
8. Generate grounded response.
9. Return:

   - Final Answer
   - Context Chunks
   - Confidence Score

---

# 📡 API Endpoint

## POST

```
/chat
```

Request

```json
{
    "question":"What is Agentic AI?"
}
```

Response

```json
{
    "answer":"Agentic AI refers to...",
    "context_chunks":[
        "...",
        "..."
    ],
    "confidence":0.48
}
```

---

# 💬 Sample Questions

- What is Agentic AI?
- What is a Multi-Agent System?
- Explain autonomous agents.
- What are the characteristics of Agentic AI?
- What are the benefits of Multi-Agent Systems?
- How does Agentic AI differ from Generative AI?

---

# ✅ Assignment Requirements Covered

| Requirement | Status |
|------------|--------|
| PDF Ingestion | ✅ |
| Text Chunking | ✅ |
| Embeddings | ✅ |
| Pinecone Vector Database | ✅ |
| LangGraph Workflow | ✅ |
| Retrieval-Augmented Generation | ✅ |
| FastAPI Backend | ✅ |
| Streamlit UI | ✅ |
| Context Chunks | ✅ |
| Confidence Score | ✅ |
| GitHub Repository | ✅ |
| README | ✅ |

---

# 📖 Knowledge Base

**Agentic AI eBook**

https://konverge.ai/pdf/Ebook-Agentic-AI.pdf

---

# 🚀 Future Improvements

- Multi-document support
- Conversation memory
- Source page references
- Hybrid search
- Docker deployment
- User authentication
- Unit testing
- Cloud deployment
- Chat history persistence

---

# 👨‍💻 Author

**Umang Aggarwal**

AI Engineer Intern Assessment

Appening Infotech

---

# 📄 License

This project is created solely for educational and interview assessment purposes.
