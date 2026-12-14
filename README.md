# 📄 QueryDocs– Intelligent PDF Chatbot

An AI-powered PDF Chatbot built using **Retrieval-Augmented Generation (RAG)** that allows users to upload PDF documents and ask questions based on their content. The application retrieves relevant information from the uploaded documents and generates context-aware answers using a Large Language Model (LLM).

## 🚀 Project Overview

The PDF Chatbot makes it easier to interact with lengthy PDF documents without manually searching through pages.

Users can upload a PDF, ask questions in natural language, and receive relevant answers based on the document's content.

The project implements a RAG pipeline to improve answer relevance by retrieving relevant document chunks before generating responses.

## ✨ Features

- **PDF Upload:** Upload PDF documents through an interactive Streamlit interface.
- **Text Extraction:** Extract text from PDF documents.
- **Text Chunking:** Split extracted text into smaller chunks for efficient retrieval.
- **Text Embeddings:** Convert text chunks into vector representations using Ollama embeddings.
- **Vector Storage:** Store and manage document embeddings using ChromaDB.
- **Semantic Search:** Retrieve the top 3 most relevant document chunks based on user queries.
- **AI-Powered Responses:** Generate context-aware answers using Llama 3.2.
- **Source References:** Display relevant source pages to help users identify where the information was retrieved.

## 🛠️ Technologies Used

| Technology       | Purpose                               |
| ---------------- | ------------------------------------- |
| Python           | Core programming language             |
| Streamlit        | User interface                        |
| LangChain        | RAG pipeline and LLM integration      |
| ChromaDB         | Vector database                       |
| Ollama           | Run LLMs and embedding models locally |
| Llama 3.2        | Answer generation                     |
| Nomic Embed Text | Text embeddings                       |
| PyPDF            | PDF processing                        |

## ⚙️ RAG Architecture

The application follows these steps:

1. **Document Upload:** User uploads a PDF document.
2. **Text Extraction:** Extract text using PyPDFLoader.
3. **Text Splitting:** Split the extracted text into chunks using RecursiveCharacterTextSplitter.
4. **Embedding Generation:** Generate embeddings using the Nomic Embed Text model.
5. **Vector Storage:** Store embeddings in ChromaDB.
6. **Retrieval:** Retrieve the top 3 relevant chunks based on the user's question.
7. **Response Generation:** Pass the retrieved context and question to Llama 3.2.
8. **Answer Display:** Display the generated answer through Streamlit along with source page references.

## 📂 Project Structure

```text
PDF-Chatbot/
│
├── app.py
├── requirements.txt
├── README.md
└── .gitignore
```

## 💻 Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/PDF-Chatbot.git
```

### 2. Navigate to the Project Directory

```bash
cd PDF-Chatbot
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

For Windows:

```bash
venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Install Ollama Models

Make sure Ollama is installed and running.

Pull the Llama 3.2 model:

```bash
ollama pull llama3.2
```

Pull the Nomic embedding model:

```bash
ollama pull nomic-embed-text
```

### 7. Run the Application

```bash
streamlit run app.py
```

The application will open in your browser.

## 🔮 Future Enhancements

- Support for multiple PDF uploads.
- Maintain conversation history for follow-up questions.
- Improve document retrieval accuracy.
- Add support for different document formats.

## 👨‍💻 Author

**Shashank Gopisetty**

B.Tech – Computer Science and Engineering (AI & ML)

GitHub: # 📄 QueryDocs– Intelligent PDF Chatbot

An AI-powered PDF Chatbot built using **Retrieval-Augmented Generation (RAG)** that allows users to upload PDF documents and ask questions based on their content. The application retrieves relevant information from the uploaded documents and generates context-aware answers using a Large Language Model (LLM).

## 🚀 Project Overview

The PDF Chatbot makes it easier to interact with lengthy PDF documents without manually searching through pages.

Users can upload a PDF, ask questions in natural language, and receive relevant answers based on the document's content.

The project implements a RAG pipeline to improve answer relevance by retrieving relevant document chunks before generating responses.

## ✨ Features

- **PDF Upload:** Upload PDF documents through an interactive Streamlit interface.
- **Text Extraction:** Extract text from PDF documents.
- **Text Chunking:** Split extracted text into smaller chunks for efficient retrieval.
- **Text Embeddings:** Convert text chunks into vector representations using Ollama embeddings.
- **Vector Storage:** Store and manage document embeddings using ChromaDB.
- **Semantic Search:** Retrieve the top 3 most relevant document chunks based on user queries.
- **AI-Powered Responses:** Generate context-aware answers using Llama 3.2.
- **Source References:** Display relevant source pages to help users identify where the information was retrieved.

## 🛠️ Technologies Used

| Technology       | Purpose                               |
| ---------------- | ------------------------------------- |
| Python           | Core programming language             |
| Streamlit        | User interface                        |
| LangChain        | RAG pipeline and LLM integration      |
| ChromaDB         | Vector database                       |
| Ollama           | Run LLMs and embedding models locally |
| Llama 3.2        | Answer generation                     |
| Nomic Embed Text | Text embeddings                       |
| PyPDF            | PDF processing                        |

## ⚙️ RAG Architecture

The application follows these steps:

1. **Document Upload:** User uploads a PDF document.
2. **Text Extraction:** Extract text using PyPDFLoader.
3. **Text Splitting:** Split the extracted text into chunks using RecursiveCharacterTextSplitter.
4. **Embedding Generation:** Generate embeddings using the Nomic Embed Text model.
5. **Vector Storage:** Store embeddings in ChromaDB.
6. **Retrieval:** Retrieve the top 3 relevant chunks based on the user's question.
7. **Response Generation:** Pass the retrieved context and question to Llama 3.2.
8. **Answer Display:** Display the generated answer through Streamlit along with source page references.

## 📂 Project Structure

```text
PDF-Chatbot/
│
├── app.py
├── requirements.txt
├── README.md
└── .gitignore
```

## 💻 Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/PDF-Chatbot.git
```

### 2. Navigate to the Project Directory

```bash
cd PDF-Chatbot
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

For Windows:

```bash
venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Install Ollama Models

Make sure Ollama is installed and running.

Pull the Llama 3.2 model:

```bash
ollama pull llama3.2
```

Pull the Nomic embedding model:

```bash
ollama pull nomic-embed-text
```

### 7. Run the Application

```bash
streamlit run app.py
```

The application will open in your browser.

## 🔮 Future Enhancements

- Support for multiple PDF uploads.
- Maintain conversation history for follow-up questions.
- Improve document retrieval accuracy.
- Add support for different document formats.

## 👨‍💻 Author

**Shashank Gopisetty**

B.Tech – Computer Science and Engineering (AI & ML)

GitHub: https://github.com/ShashankGopisetty](https://github.com/ShashankGopisetty

---

⭐ If you find this project interesting, feel free to explore the repository!
---

⭐ If you find this project interesting, feel free to explore the repository!
