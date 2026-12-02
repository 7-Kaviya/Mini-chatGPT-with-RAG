# 🤖 Mini ChatGPT – Local AI Chatbot with RAG
Deployment preview: https://mini-chatgpt-with-rag-fmhja9amjirgfye7y7ycvy.streamlit.app/

A free, locally running ChatGPT-like application built using **Python, Streamlit, Ollama, Llama 3.2 and ChromaDB**.

The application supports conversational AI, streaming responses, persistent chat history, and Retrieval-Augmented Generation (RAG) for asking questions about uploaded PDF documents.

The goal of this project is to understand how modern AI chat applications work by building one from scratch without relying on paid LLM APIs.

---

## 📌 Project Overview

Mini ChatGPT is a locally hosted AI chatbot that uses an open-source language model through Ollama.

It also integrates RAG to retrieve relevant information from uploaded PDF documents and use that information to generate context-aware answers.

### Key Features

- **Local AI Chatbot:** Generate responses using Llama 3.2.
- **Free and Local Inference:** Run the language model using Ollama without a paid API key.
- **Conversation History:** Maintain chat history during conversations.
- **Persistent Memory:** Save and reload conversations using JSON.
- **Streaming Responses:** Display generated answers progressively.
- **PDF Upload:** Upload PDF documents through the Streamlit interface.
- **RAG Integration:** Retrieve relevant document sections to answer questions.
- **Vector Database:** Store and search document embeddings using ChromaDB.
- **Source References:** Display the source PDF and page numbers for retrieved content.

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Streamlit | Frontend and chatbot interface |
| Ollama | Run local language and embedding models |
| Llama 3.2 3B | Generate chatbot responses |
| nomic-embed-text | Generate text embeddings |
| ChromaDB | Store and retrieve vector embeddings |
| PyPDF | Extract text from PDF documents |
| JSON | Store conversation history |
| Git and GitHub | Version control |

---

## 🏗️ System Architecture

### Basic Chatbot Architecture

```text
User
  |
  v
Streamlit Frontend
  |
  v
Python Backend
  |
  v
Ollama
  |
  v
Llama 3.2 3B
  |
  v
Generated Response
  |
  v
Streamlit Interface
```

### RAG Architecture

```text
             PDF Upload
                 |
                 v
          PDF Text Extraction
                 |
                 v
              Chunking
                 |
                 v
              Embedding
                 |
                 v
             ChromaDB
                 |
          User Question
                 |
                 v
        Question Embedding
                 |
                 v
       Similarity Search
                 |
                 v
       Relevant Text Chunks
                 |
                 v
       Llama 3.2 3B Model
                 |
                 v
          Final Answer
```

---

## 📂 Project Structure

```text
Mini-ChatGPT/
│
├── app.py                 # Streamlit application
├── chatbot.py             # Ollama chatbot and response generation
├── memory.py              # Conversation history management
├── rag.py                 # PDF processing and RAG implementation
├── requirements.txt       # Python dependencies
├── README.md              # Project documentation
├── .gitignore             # Files excluded from Git
│
├── chat_history.json      # Saved conversation history
│
└── chroma_db/             # Persistent vector database
```

**Note:** `chat_history.json` and `chroma_db/` are generated locally and should not be committed to GitHub.

---

## 💻 Hardware Requirements

The project is designed to run on a personal computer.

| Component | Configuration |
|---|---|
| Operating System | Windows 11 |
| RAM | 16 GB |
| GPU | AMD GPU |
| Python | Python 3.12 |
| Model | Llama 3.2 3B |

The model can run using CPU resources if compatible GPU acceleration is unavailable. Performance depends on your hardware and available memory.

---

## ⚙️ Installation and Setup

### 1. Install Python

Download and install Python from:

https://www.python.org/downloads/

Verify the installation:

```powershell
python --version
```

### 2. Install Ollama

Download Ollama:

https://ollama.com/download

Verify installation:

```powershell
ollama --version
```

### 3. Download the Language Model

```powershell
ollama pull llama3.2:3b
```

### 4. Download the Embedding Model

```powershell
ollama pull nomic-embed-text
```

### 5. Clone the Repository

```powershell
git clone YOUR_GITHUB_REPOSITORY_URL
```

Navigate into the project folder:

```powershell
cd Mini-ChatGPT
```

### 6. Create a Virtual Environment

```powershell
python -m venv venv
```

Activate it:

```powershell
.\venv\Scripts\Activate.ps1
```

### 7. Install Dependencies

```powershell
pip install -r requirements.txt
```

If `requirements.txt` has not yet been created, use:

```powershell
pip install streamlit ollama pypdf chromadb numpy
```

### 8. Run the Application

```powershell
python -m streamlit run app.py
```

Open the application in your browser:

http://localhost:8501

---

## 📄 How to Use the Application

### Chatbot

1. Start the application.
2. Enter a question in the chat input.
3. Wait for the model to generate its response.
4. Continue the conversation with follow-up questions.
5. Use Clear Chat to remove the current conversation.

### PDF Question Answering

1. Open the PDF Upload section in the sidebar.
2. Upload a PDF document.
3. Click Process PDF.
4. Wait for the document to be extracted, divided into chunks, embedded and indexed.
5. Enter a question about the uploaded document.
6. The application retrieves relevant content from ChromaDB.
7. Llama generates an answer using the retrieved context.
8. Check the displayed source filename and page numbers.

---

## 🧠 Understanding RAG

Retrieval-Augmented Generation (RAG) combines information retrieval with language generation.

Instead of sending an entire document directly to the language model, RAG follows these steps:

1. **Document Loading:** Extract text from the uploaded PDF.
2. **Chunking:** Divide the extracted text into smaller sections.
3. **Embedding:** Convert text chunks into numerical representations.
4. **Vector Storage:** Store embeddings in ChromaDB.
5. **Retrieval:** Find relevant chunks based on the user's question.
6. **Generation:** Send retrieved content to Llama for answer generation.

This helps the chatbot answer questions using information from user-provided documents.

---

## 🔒 Privacy and Cost

- The language model runs locally through Ollama.
- Embeddings are generated locally.
- ChromaDB stores document vectors on the local machine.
- Conversation history is saved in a local JSON file.
- No paid LLM API key is required.
- Downloading models and installing packages requires an internet connection.
- Local hardware, electricity and storage are still required.

**Privacy note:** Uploaded documents and chat history are stored locally in this version. Avoid sharing private information if you later deploy or expose the application to other users without adding appropriate security controls.

---

## ⚠️ Current Limitations

- The application currently uses one shared conversation history file.
- The initial RAG implementation is designed for one PDF filename at a time.
- Scanned PDFs may require OCR.
- Large PDF files may take longer to process.
- The chatbot can still generate incorrect answers.
- Retrieved page references indicate the source of context, but do not guarantee that every answer is correct.
- The current implementation does not provide user authentication.

---

## 🚀 Future Enhancements

| Phase | Planned Enhancement |
|---|---|
| Phase 1 | Basic local chatbot |
| Phase 2 | Improved chatbot interface and chat management |
| Phase 3 | Streaming responses and persistent memory |
| Phase 4 | RAG and PDF question answering |
| Phase 5 | Authentication and deployment |

Additional improvements:

- Multiple chat sessions.
- Support for multiple PDF documents.
- Better document chunking strategies.
- Improved retrieval and reranking.
- OCR support for scanned documents.
- Document citations and answer evaluation.
- User authentication.
- Cloud deployment.

---

## 🎯 Learning Outcomes

Through this project, the following concepts can be learned:

- Large Language Models (LLMs)
- Local model inference
- Prompt engineering
- Conversational AI
- Context management
- Text embeddings
- Vector databases
- Semantic similarity search
- Retrieval-Augmented Generation (RAG)
- PDF processing
- Python application development
- AI application architecture

---

## 👩‍💻 Project Goal

The goal of Mini ChatGPT is to gain practical experience in AI engineering by developing a complete, locally running chatbot and gradually extending it with advanced capabilities such as document retrieval, memory, and deployment.

**Built with Python, Ollama, Streamlit and open-source AI technologies.**
