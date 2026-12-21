
# RAG Course Assistant

An intelligent assistant that allows students to ask questions about their courses using Retrieval-Augmented Generation (RAG).

## Features

- Import PDF and DOCX documents.
- Extract and clean document text.
- Split documents into chunks.
- Generate multilingual embeddings.
- Store embeddings in ChromaDB.
- Retrieve relevant passages.
- Rerank retrieved results.
- Generate contextual answers using Google Gemini.
- Display answers with document sources.
- Streamlit web interface.

## Technologies

- Python
- Streamlit
- ChromaDB
- Sentence Transformers
- Cross-Encoder
- Google Gemini API
- PyMuPDF
- python-docx

## Project Structure

```text
RAG/
├── data/
│   └── documents/
├── src/
│   ├── chunking.py
│   ├── document_indexer.py
│   ├── document_loader.py
│   ├── embeddings.py
│   ├── generation.py
│   ├── rag_pipeline.py
│   ├── reranking.py
│   ├── retrieval.py
│   └── text_cleaner.py
├── vectorstore/
├── app.py
├── requirements.txt
├── .env.example
└── .gitignore
```

## Installation

Clone the repository:

```bash
git clone YOUR_REPOSITORY_URL
cd RAG
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Configuration

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Replace the example value with your own Gemini API key.

## Run the Application

```bash
streamlit run app.py
```

Open the local URL displayed in your terminal.

## How It Works

1. Documents are loaded and processed.
2. Text is cleaned and divided into chunks.
3. Embeddings are generated.
4. Chunks are stored in ChromaDB.
5. Relevant passages are retrieved for each question.
6. A reranking model selects the most relevant passages.
7. Gemini generates an answer using the retrieved context.
8. The application displays the answer and its sources.

## Security

Never commit your `.env` file or expose your API key.

## Author

Developed as an academic RAG project.
