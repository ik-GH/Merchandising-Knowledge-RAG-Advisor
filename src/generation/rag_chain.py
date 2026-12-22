
import os
import streamlit as st

from dotenv import load_dotenv
from pinecone import Pinecone
from sentence_transformers import SentenceTransformer
from google import genai

# Load local environment variables.
# Streamlit Cloud secrets are also supported.
load_dotenv()

pinecone_key = os.getenv("PINECONE_API_KEY")
gemini_key = os.getenv("GEMINI_API_KEY")

if not pinecone_key or not gemini_key:
    raise ValueError("Required API keys are missing!")

# Connect to Pinecone
pc = Pinecone(api_key=pinecone_key)
index = pc.Index("merchandising-rag")

# Cache embedding model to avoid repeated loading
@st.cache_resource
def load_embedding_model():
    return SentenceTransformer(
        "sentence-transformers/all-MiniLM-L6-v2"
    )

embedding_model = load_embedding_model()

# Connect to Gemini
client = genai.Client(api_key=gemini_key)

MODEL_NAME = "gemini-3.5-flash-lite"


def retrieve_context(question):

    query_vector = embedding_model.encode(
        question,
        normalize_embeddings=True
    ).tolist()

    results = index.query(
        vector=query_vector,
        top_k=3,
        include_metadata=True
    )

    contexts = []

    for match in results.matches:
        content = match.metadata.get("content", "")

        if content:
            contexts.append({
                "source": match.metadata.get("source"),
                "content": content,
                "score": match.score
            })

    return contexts


def generate_answer(question):

    contexts = retrieve_context(question)

    if not contexts:
        return "I could not find relevant information in the available documents."

    context_text = "\n\n".join(
        f"Source: {item['source']}\n{item['content']}"
        for item in contexts
    )

    prompt = f"""
You are a helpful retail merchandising assistant.

Answer the user's question using only the provided context.

Rules:
- Do not invent information.
- If the answer is not in the context, say so.
- Keep the answer clear and concise.
- Mention the relevant source document.

Context:
{context_text}

User Question:
{question}

Answer:
"""

    response = client.interactions.create(
        model=MODEL_NAME,
        input=prompt,
        store=False
    )

    return response.output_text
