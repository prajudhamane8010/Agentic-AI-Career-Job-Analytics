
from langchain_ollama import OllamaEmbeddings, ChatOllama
from langchain_chroma import Chroma
from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter


# Local embedding model
embeddings = OllamaEmbeddings(
    model="nomic-embed-text"
)

# Local AI model
llm = ChatOllama(
    model="llama3.2:3b",
    temperature=0.3
)

# ChromaDB database
vector_db = Chroma(
    collection_name="career_knowledge",
    embedding_function=embeddings,
    persist_directory="./vectorstore"
)


# Split and store text
def add_to_knowledge_base(text, source="career_data"):

    if not text.strip():
        return 0

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50
    )

    documents = splitter.create_documents(
        [text],
        metadatas=[{"source": source}]
    )

    vector_db.add_documents(documents)

    return len(documents)


# Search relevant information
def retrieve_information(question):

    results = vector_db.similarity_search(
        question,
        k=3
    )

    return results


# Ask questions using RAG
def ask_career_question(question):

    documents = retrieve_information(question)

    if not documents:
        return "No relevant information found."

    context = "\n\n".join(
        [doc.page_content for doc in documents]
    )

    prompt = f"""
    You are an AI Career Assistant.

    Answer the user's question using the
    following retrieved information.

    Retrieved Information:
    {context}

    User Question:
    {question}

    If the answer is not available in the
    retrieved information, clearly say so.
    Do not invent information.
    """

    response = llm.invoke(prompt)

    return response.content
