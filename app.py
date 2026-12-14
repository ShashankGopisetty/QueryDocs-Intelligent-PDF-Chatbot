
import streamlit as st
import tempfile
import os
import uuid

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_ollama import OllamaEmbeddings, ChatOllama
from langchain_chroma import Chroma
from langchain_core.prompts import ChatPromptTemplate


# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="PDF AI Assistant",
    page_icon="📚",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==========================================
# 2. CUSTOM CSS - WHITE THEME
# ==========================================

st.markdown("""
<style>

/* Force light color scheme */
html, body, [data-testid="stAppViewContainer"] {
    color-scheme: light !important;
    background-color: #FFFFFF !important;
}

/* Main application */
.stApp {
    background-color: #FFFFFF !important;
    color: #1F2937 !important;
}

/* Main content area */
[data-testid="stMain"] {
    background-color: #FFFFFF !important;
}

.block-container {
    max-width: 1100px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

/* Header */
header[data-testid="stHeader"] {
    background-color: #FFFFFF !important;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #FFFFFF !important;
    border-right: 1px solid #E5E7EB;
}

[data-testid="stSidebar"] > div {
    background-color: #FFFFFF !important;
}

/* General text */
.stApp h1,
.stApp h2,
.stApp h3,
.stApp p,
.stApp label,
.stApp span,
.stApp li {
    color: #1F2937;
}

/* Main title */
.main-title {
    text-align: center;
    font-size: 38px;
    font-weight: 750;
    color: #111827 !important;
    margin-bottom: 5px;
}

.subtitle {
    text-align: center;
    color: #6B7280 !important;
    font-size: 15px;
    margin-bottom: 35px;
}

/* Sidebar title */
.sidebar-title {
    font-size: 25px;
    font-weight: 700;
    color: #111827 !important;
}

.sidebar-description {
    font-size: 13px;
    color: #6B7280 !important;
}

/* Chat messages */
[data-testid="stChatMessage"] {
    background-color: #F8FAFC !important;
    border: 1px solid #E5E7EB !important;
    border-radius: 15px;
    padding: 15px;
    margin-bottom: 12px;
}

[data-testid="stChatMessage"] p,
[data-testid="stChatMessage"] span {
    color: #1F2937 !important;
}

/* Chat input */
[data-testid="stChatInput"] {
    background-color: #FFFFFF !important;
}

[data-testid="stChatInput"] > div {
    background-color: #FFFFFF !important;
    border: 1px solid #D1D5DB !important;
    border-radius: 14px !important;
}

[data-testid="stChatInput"] textarea {
    background-color: #FFFFFF !important;
    color: #111827 !important;
}

[data-testid="stChatInput"] textarea::placeholder {
    color: #9CA3AF !important;
}

/* File uploader */
[data-testid="stFileUploader"] {
    background-color: #F9FAFB !important;
    border: 1px solid #E5E7EB;
    border-radius: 12px;
    padding: 12px;
}

[data-testid="stFileUploader"] section {
    background-color: #F9FAFB !important;
}

[data-testid="stFileUploader"] * {
    color: #1F2937 !important;
}

/* Buttons */
.stButton button {
    width: 100%;
    border-radius: 10px;
    border: none;
    background-color: #6366F1 !important;
    color: #FFFFFF !important;
    font-weight: 600;
    padding: 10px;
}

.stButton button:hover {
    background-color: #4F46E5 !important;
    color: #FFFFFF !important;
}

/* Information cards */
.info-card {
    background-color: #F9FAFB;
    border: 1px solid #E5E7EB;
    border-radius: 15px;
    padding: 20px;
    min-height: 125px;
}

.info-card h3 {
    color: #111827 !important;
    font-size: 17px;
}

.info-card p {
    color: #6B7280 !important;
    font-size: 13px;
}

/* Document information */
.document-card {
    background-color: #F9FAFB;
    border: 1px solid #E5E7EB;
    border-radius: 12px;
    padding: 15px;
    margin-top: 10px;
    overflow-wrap: anywhere;
}

.document-card * {
    color: #1F2937 !important;
}

.status-text {
    color: #16A34A !important;
    font-size: 13px;
}

/* Dividers */
hr {
    border-color: #E5E7EB !important;
}

/* Alerts */
[data-testid="stAlert"] {
    background-color: #F9FAFB !important;
}

/* Expander */
[data-testid="stExpander"] {
    background-color: #FFFFFF !important;
    border: 1px solid #E5E7EB !important;
    border-radius: 10px;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# 3. SESSION STATE
# ==========================================

if "vectorstore" not in st.session_state:
    st.session_state.vectorstore = None

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

if "file_name" not in st.session_state:
    st.session_state.file_name = None

if "page_count" not in st.session_state:
    st.session_state.page_count = 0

if "chunk_count" not in st.session_state:
    st.session_state.chunk_count = 0


# ==========================================
# 4. INITIALIZE OLLAMA MODELS
# ==========================================

@st.cache_resource
def load_models():

    embeddings = OllamaEmbeddings(
        model="nomic-embed-text"
    )

    llm = ChatOllama(
        model="llama3.2",
        temperature=0
    )

    return embeddings, llm


# ==========================================
# 5. SIDEBAR
# ==========================================

with st.sidebar:

    st.markdown(
        '<div class="sidebar-title">📚 PDF Assistant</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="sidebar-description">'
        'Your intelligent document assistant'
        '</div>',
        unsafe_allow_html=True
    )

    st.divider()

    st.subheader("📂 Upload Document")

    uploaded_file = st.file_uploader(
        "Choose your PDF file",
        type=["pdf"]
    )

    if uploaded_file is not None:

        if st.button("⚡ Process PDF"):

            temp_path = None

            try:

                with st.spinner("Processing your document..."):

                    # Initialize models
                    embeddings, llm = load_models()

                    # Save uploaded PDF temporarily
                    with tempfile.NamedTemporaryFile(
                        delete=False,
                        suffix=".pdf"
                    ) as temp_file:

                        temp_file.write(uploaded_file.getvalue())
                        temp_path = temp_file.name

                    # Load PDF
                    loader = PyPDFLoader(temp_path)
                    documents = loader.load()

                    if not documents:
                        raise ValueError("No pages found in PDF.")

                    # Split PDF into chunks
                    text_splitter = RecursiveCharacterTextSplitter(
                        chunk_size=1200,
                        chunk_overlap=250,
                        length_function=len,
                        separators=[
                            "\n\n",
                            "\n",
                            ". ",
                            " ",
                            ""
                        ]
                    )

                    chunks = text_splitter.split_documents(documents)

                    if not chunks:
                        raise ValueError(
                            "No extractable text found in PDF."
                        )

                    # Create embeddings and vector database
                    vectorstore = Chroma.from_documents(
                        documents=chunks,
                        embedding=embeddings,
                        collection_name="pdf_" + uuid.uuid4().hex
                    )

                    # Store processed data
                    st.session_state.vectorstore = vectorstore
                    st.session_state.file_name = uploaded_file.name
                    st.session_state.page_count = len(documents)
                    st.session_state.chunk_count = len(chunks)
                    st.session_state.chat_history = []

                st.success("PDF processed successfully!")

            except Exception as e:

                st.error(f"Processing error: {e}")

            finally:

                if temp_path and os.path.exists(temp_path):
                    os.remove(temp_path)

    st.divider()

    st.subheader("📄 Document Information")

    if st.session_state.vectorstore is not None:

        st.markdown(
            f"""
            <div class="document-card">
                <b>📘 {st.session_state.file_name}</b>
                <br><br>
                <span class="status-text">
                    ● Ready for questions
                </span>
                <br><br>
                <small>Pages: {st.session_state.page_count}</small>
                <br>
                <small>Chunks: {st.session_state.chunk_count}</small>
            </div>
            """,
            unsafe_allow_html=True
        )

    else:

        st.info("Upload and process a PDF to begin.")

    st.divider()

    if st.button("🗑️ Clear Chat"):

        st.session_state.chat_history = []
        st.rerun()

    if st.button("🔄 Reset Document"):

        st.session_state.vectorstore = None
        st.session_state.file_name = None
        st.session_state.chat_history = []
        st.session_state.page_count = 0
        st.session_state.chunk_count = 0
        st.rerun()

    st.divider()

    st.caption("Built with LangChain • Ollama • ChromaDB")


# ==========================================
# 6. MAIN HEADER
# ==========================================

st.markdown(
    '<div class="main-title">'
    '🤖 Chat with your PDF'
    '</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Understand documents, find information and get answers.'
    '</div>',
    unsafe_allow_html=True
)


# ==========================================
# 7. WELCOME SCREEN
# ==========================================

if st.session_state.vectorstore is None:

    st.markdown("### 👋 Welcome to PDF AI Assistant")

    st.write(
        "Upload a PDF document from the sidebar to get started."
    )

    col1, col2, col3 = st.columns(3)

    with col1:

        st.markdown("""
        <div class="info-card">
            <h3>📖 Understand</h3>
            <p>Get explanations of complex PDF content.</p>
        </div>
        """, unsafe_allow_html=True)

    with col2:

        st.markdown("""
        <div class="info-card">
            <h3>🔍 Search</h3>
            <p>Find relevant information from documents.</p>
        </div>
        """, unsafe_allow_html=True)

    with col3:

        st.markdown("""
        <div class="info-card">
            <h3>💬 Ask Questions</h3>
            <p>Chat naturally with your uploaded PDF.</p>
        </div>
        """, unsafe_allow_html=True)

    st.stop()


# ==========================================
# 8. LOAD LLM
# ==========================================

embeddings, llm = load_models()


# ==========================================
# 9. PROMPT TEMPLATE
# ==========================================

prompt = ChatPromptTemplate.from_template("""
You are a precise PDF question-answering assistant.

Answer the user's question using ONLY the information
provided in the retrieved context.

FOLLOW THESE RULES:

1. Do not use outside knowledge.
2. Never invent facts or information.
3. Carefully read all the provided context.
4. Answer the exact question asked.
5. If the answer is partially available, explain only
   what the document actually supports.
6. If the answer is unavailable, clearly say:
   "I could not find this information in the uploaded PDF."
7. Avoid unnecessary explanations.
8. Use bullet points for multiple points.
9. Do not confuse related concepts.

Context:
{context}

Question:
{question}

Answer:
""")


# ==========================================
# 10. DISPLAY CHAT HISTORY
# ==========================================

for message in st.session_state.chat_history:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])

        if message["role"] == "assistant" and message.get("pages"):

            st.caption(
                f"📄 Source pages: {message['pages']}"
            )


# ==========================================
# 11. CHAT INPUT
# ==========================================

question = st.chat_input(
    "Ask anything about your PDF..."
)


# ==========================================
# 12. QUESTION ANSWERING - RAG PIPELINE
# ==========================================

if question:

    # Display user question
    st.session_state.chat_history.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.markdown(question)

    # Generate assistant answer
    with st.chat_message("assistant"):

        with st.spinner("🔍 Searching your document..."):

            try:

                # Create retriever
                retriever = st.session_state.vectorstore.as_retriever(
                    search_type="similarity",
                    search_kwargs={"k": 5}
                )

                # Retrieve relevant chunks
                relevant_docs = retriever.invoke(question)

                # Combine retrieved text
                context = "\n\n".join(
                    doc.page_content
                    for doc in relevant_docs
                )

                if not context.strip():

                    answer = (
                        "I could not find relevant information "
                        "in the uploaded PDF."
                    )

                    pages = []

                else:

                    # Prepare prompt
                    messages = prompt.invoke({
                        "context": context,
                        "question": question
                    })

                    # Generate answer using Llama
                    response = llm.invoke(messages)

                    answer = response.content

                    # Extract source pages
                    pages = sorted(set(
                        doc.metadata.get("page", 0) + 1
                        for doc in relevant_docs
                    ))

                # Display answer
                st.markdown(answer)

                if pages:
                    st.caption(
                        f"📄 Source pages: {pages}"
                    )

                # Save assistant response
                st.session_state.chat_history.append({
                    "role": "assistant",
                    "content": answer,
                    "pages": pages
                })

                # Display retrieved context for debugging
                with st.expander("🔍 View retrieved PDF content"):

                    for index, doc in enumerate(relevant_docs):

                        st.markdown(
                            f"**Chunk {index + 1} | "
                            f"Page {doc.metadata.get('page', 0) + 1}**"
                        )

                        st.write(doc.page_content)
                        st.divider()

            except Exception as e:

                error_message = f"Something went wrong: {e}"

                st.error(error_message)

                st.session_state.chat_history.append({
                    "role": "assistant",
                    "content": error_message,
                    "pages": []
                })
