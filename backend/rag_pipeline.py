from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings
import google.generativeai as genai
from dotenv import load_dotenv
import os

load_dotenv()
print("API KEY =", os.getenv("AIzaSyD92s4KB-rfbTI76OnJv1aop7KQVA7u_vg"))

# Configure Gemini
genai.configure(api_key=os.getenv("AIzaSyD92s4KB-rfbTI76OnJv1aop7KQVA7u_vg"))

# Embedding model
embedding_model = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

# Store vector DB globally
vectorstore = None


def process_logs(log_text):

    global vectorstore

    # Convert logs into chunks
    texts = [log_text]

    # Create FAISS vector DB
    vectorstore = FAISS.from_texts(
        texts,
        embedding_model
    )

    return "Logs processed successfully!"


def ask_question(question):

    global vectorstore

    if vectorstore is None:
        return "Please upload logs first."

    # Retrieve relevant logs
    docs = vectorstore.similarity_search(question, k=2)

    context = "\n".join([doc.page_content for doc in docs])

    # Gemini model
    model = genai.GenerativeModel("models/gemini-2.5-flash")

    prompt = f"""
    You are an AI DevOps Engineer.

    Analyze the following CI/CD logs.

    Logs:
    {context}

    User Question:
    {question}

    Give:
    1. Root cause
    2. Explanation
    3. Fix suggestion
    """

    response = model.generate_content(prompt)

    return response.text