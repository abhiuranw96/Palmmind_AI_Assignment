# PalmMind AI – Document Ingestion & Conversational RAG Backend

## Project Overview

PalmMind AI is a backend application built using FastAPI that supports document ingestion, semantic search, conversational Retrieval-Augmented Generation (RAG), and interview booking.

Users can upload PDF and TXT documents, extract and split their content into chunks, generate embeddings, and store them in Pinecone for semantic retrieval.

The application also supports multi-turn conversations using Redis chat memory and allows users to book interviews through a conversational interface powered by an LLM.

## Key Features

- **Document Ingestion:** Upload PDF and TXT documents.
- **Text Extraction:** Extract text from uploaded documents.
- **Text Chunking:** Supports Fixed Character and Recursive Character chunking strategies.
- **Embeddings:** Generate document embeddings using Sentence Transformers.
- **Vector Storage:** Store and retrieve document embeddings using Pinecone.
- **Conversational RAG:** Answer document-related questions using retrieved context.
- **General Conversation:** Support normal conversations and general questions.
- **Chat Memory:** Maintain conversation history using Redis.
- **Interview Booking:** Collect interview details conversationally using an LLM.
- **Database Storage:** Store document metadata and interview bookings in SQLite using SQLAlchemy.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| FastAPI | REST API development |
| Sentence Transformers | Text embeddings |
| all-MiniLM-L6-v2 | Embedding model |
| Pinecone | Vector database |
| Groq | LLM integration |
| Redis | Conversational memory |
| SQLite | Relational database |
| SQLAlchemy | Database ORM |
| PyPDF | PDF text extraction |
| LangChain Text Splitters | Text chunking |

## Project Structure

```text
palmind_ai_assignment/
│
├── app/
│   ├── main.py
│   │
│   ├── routes/
│   │   ├── ingestion.py
│   │   └── chat.py
│   │
│   ├── services/
│   │   ├── document_services.py
│   │   ├── embedding_services.py
│   │   ├── vector_services.py
│   │   ├── rag_services.py
│   │   ├── redis_services.py
│   │   └── booking_services.py
│   │
│   └── database/
│       ├── db.py
│       └── models.py
│
├── .env
├── .gitignore
├── requirements.txt
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd palmind_ai_assignment
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root.

Add the following configuration:

```env
GROQ_API_KEY=your_groq_api_key

PINECONE_API_KEY=your_pinecone_api_key
PINECONE_INDEX_NAME=your_pinecone_index_name

REDIS_URL=your_redis_connection_url
```

Replace the placeholder values with your actual credentials.

**Important:** Never upload your `.env` file or expose your API keys publicly.

### 5. Run the application

```bash
uvicorn app.main:app --reload
```

The application will run at:

```text
http://127.0.0.1:8000
```

## API Endpoints

### 1. Document Ingestion API

**Endpoint:** `POST /api/ingest`

Uploads a PDF or TXT document, extracts its text, splits it into chunks, generates embeddings, and stores the vectors in Pinecone.

It also saves document metadata in SQLite.

**Parameters:**
- `file`: PDF or TXT file.
- `chunking_strategy`: `fixed` or `recursive`.

### 2. Conversational RAG API

**Endpoint:** `POST /api/chat`

Accepts a user question and session ID.

**Example request:**

```json
{
    "session_id": "session_001",
    "question": "What is this document about?"
}
```

The API retrieves relevant document chunks from Pinecone, uses the Groq LLM to generate an answer, and maintains conversation history using Redis.

It also supports normal conversations and interview booking.

## Interview Booking Workflow

The conversational booking system collects:

- Candidate name
- Email address
- Interview date
- Interview time

The LLM extracts booking details from the conversation.

If any information is missing, the chatbot asks the user for it.

Once all required details are available and validated, the booking is stored in SQLite.

## API Documentation

FastAPI automatically generates interactive API documentation.

After starting the application, visit:

```text
http://127.0.0.1:8000/docs
```

You can test both API endpoints using Swagger UI.

## Databases Used

**Pinecone**
- Stores document chunk embeddings.
- Performs semantic similarity searches.
- Retrieves relevant document chunks.

**Redis**
- Stores conversational history.
- Maintains multi-turn chat context.
- Uses session IDs to separate conversations.

**SQLite**
- Stores document metadata.
- Stores interview booking information.

## Created by

Developed as part of the PalmMind AI Engineer Internship Assignment.
Name: Abhi Uranw
Qualification: 7th year student at LPU 