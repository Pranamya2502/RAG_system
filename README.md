# RAG_system
THIS IS NLP BASED HYBRID RAG SYSTEM 

# 📚 KnowFlow - AI Powered Document Search Assistant

> An AI-powered Retrieval-Augmented Generation (RAG) system that enables users to upload documents, perform intelligent searches using Hybrid Retrieval (TF-IDF + Semantic Search), and receive context-aware AI-generated answers.

---

## 🚀 Project Overview

KnowFlow is a full-stack AI document search assistant built using **FastAPI**, **React**, **SQLite**, **Sentence Transformers**, and **FLAN-T5**.

The system allows users to:

- 📄 Upload PDF, DOCX, and TXT documents
- 🔍 Perform Keyword, Semantic, and Hybrid Search
- 🤖 Generate AI-powered answers using Retrieval-Augmented Generation (RAG)
- 📊 View Analytics Dashboard
- ⚡ Retrieve answers with optimized hybrid ranking

---

# 🏗️ Project Architecture

```
                   User
                     │
                     ▼
            React Frontend (Vite)
                     │
             REST API Requests
                     │
                     ▼
             FastAPI Backend
                     │
      ┌──────────────┼──────────────┐
      │              │              │
      ▼              ▼              ▼
 Document      Search Engine      Analytics
 Processing      (Hybrid)         Dashboard
      │              │
      ▼              ▼
 TF-IDF Index   Sentence Embeddings
      │              │
      └───────Hybrid Ranking────────┘
                     │
                     ▼
          Relevant Context Extraction
                     │
                     ▼
            FLAN-T5 Text Generation
                     │
                     ▼
             AI Generated Answer
```

---

# ✨ Features

## 📂 Document Management

- Upload PDF
- Upload DOCX
- Upload TXT
- Automatic text extraction
- Language detection
- Word count calculation

---

## 🔍 Search Modes

### TF-IDF Search

Traditional keyword-based document retrieval.

### Semantic Search

Sentence Transformer embeddings using

```
all-MiniLM-L6-v2
```

for semantic similarity.

### Hybrid Search

Combines

- TF-IDF
- Semantic Search

using weighted ranking for better retrieval.

---

## 🤖 AI Answer Generation

Retrieval-Augmented Generation (RAG)

Pipeline:

```
Question

↓

Hybrid Retrieval

↓

Paragraph Ranking

↓

Relevant Context

↓

FLAN-T5

↓

Natural Language Answer
```

The system only answers using uploaded documents.

---

## 📊 Analytics Dashboard

Displays

- Total Documents
- Total Searches
- Average Response Time
- Search Type Distribution
- Precision Chart
- Response Time Chart
- Score Distribution

---

## 🎨 Modern Frontend

- Responsive Design
- Clean Dashboard
- Search Workspace
- Upload Workspace
- Analytics Page
- Interactive Charts
- Beautiful UI Components

---

# 🛠️ Tech Stack

## Frontend

- React
- Vite
- React Router
- Axios
- Recharts
- Lucide React
- CSS3

---

## Backend

- FastAPI
- SQLAlchemy
- SQLite
- Pydantic

---

## AI / NLP

- Sentence Transformers
- FLAN-T5
- HuggingFace Transformers
- Scikit-learn
- NLTK
- spaCy

---

## Database

SQLite

---

# 📁 Folder Structure

```
KnowFlow/

│
├── backend/
│   ├── app/
│   │   ├── api/
│   │   ├── db/
│   │   ├── models/
│   │   ├── services/
│   │   ├── utils/
│   │   └── main.py
│   │
│   ├── storage/
│   └── requirements.txt
│
├── frontend/
│   ├── src/
│   ├── public/
│   ├── package.json
│   └── vite.config.js
│
├── docs/
├── notebooks/
├── docker-compose.yml
└── README.md
```

---

# ⚙️ Installation

## Clone Repository

```bash
git clone https://github.com/Pranamya2502/RAG_system.git

cd RAG_system
```

---

# Backend Setup

Create Virtual Environment

```bash
python -m venv venv
```

Activate

Windows

```bash
venv\Scripts\activate
```

Install Dependencies

```bash
pip install -r backend/requirements.txt
```

Run Backend

```bash
cd backend

uvicorn app.main:app --reload
```

Backend

```
http://localhost:8000
```

---

# Frontend Setup

```bash
cd frontend
```

Install packages

```bash
npm install
```

Run

```bash
npm run dev
```

Frontend

```
http://localhost:5173
```

---

# API Endpoints

## Upload

```
POST /upload
```

Uploads documents.

---

## Search

### TF-IDF

```
POST /search/tfidf
```

---

### Semantic

```
POST /search/semantic
```

---

### Hybrid

```
POST /search/hybrid
```

---

## RAG

```
POST /rag/query
```

Returns

```json
{
  "query": "...",
  "answer": "...",
  "sources": []
}
```

---

## Analytics

```
GET /analytics/dashboard
```

---

# AI Pipeline

```
Upload PDF

↓

Extract Text

↓

Preprocessing

↓

Store in SQLite

↓

Generate Embeddings

↓

Build TF-IDF Index

↓

Hybrid Retrieval

↓

Paragraph Ranking

↓

Context Extraction

↓

FLAN-T5

↓

AI Generated Answer
```

---

# Performance Optimizations

- Hybrid Retrieval
- Semantic Embeddings
- TF-IDF Ranking
- Paragraph Ranking
- Context Length Control
- Faster Search Response
- Analytics Logging

---

# Future Improvements

- Vector Database (FAISS / ChromaDB)
- Document Chunking
- OCR Support
- Multi-language Search
- Authentication
- User Accounts
- Chat History
- Dark Mode
- Streaming AI Responses
- PDF Highlighting

---

# Screenshots

### Home Page

![alt text](<Screenshot 2026-07-07 185054.png>)

### Upload Workspace

![alt text](<Screenshot 2026-07-07 185530.png>)

### Search Workspace

![alt text](<Screenshot 2026-07-07 185511.png>)

---

# Author

**Pranamya G**

Computer Science (Data Science)

RNS Institute of Technology
