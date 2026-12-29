
import os
import streamlit as st

from dotenv import load_dotenv
from pinecone import Pinecone
from sentence_transformers import SentenceTransformer
from google import genai

from src.monitoring.app_logger import logger

load_dotenv()

MODEL_NAME = "gemini-3.5-flash-lite"
INDEX_NAME = "merchandising-rag"
EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"


class ConfigurationError(Exception):
    pass


def get_api_keys():
    pinecone_key = os.getenv("PINECONE_API_KEY")
    gemini_key = os.getenv("GEMINI_API_KEY")

    if not pinecone_key or not gemini_key:
        raise ConfigurationError(
            "Required API credentials are missing. "
            "Please check the application configuration."
        )

    return pinecone_key, gemini_key


@st.cache_resource
def load_embedding_model():
    logger.info("Loading embedding model")

    return SentenceTransformer(EMBEDDING_MODEL)


def retrieve_context(question):

    try:
        pinecone_key, _ = get_api_keys()

        pc = Pinecone(api_key=pinecone_key)
        index = pc.Index(INDEX_NAME)

        embedding_model = load_embedding_model()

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
            metadata = match.metadata or {}
            content = metadata.get("content", "")

            if content:
                contexts.append({
                    "source": metadata.get("source"),
                    "content": content,
                    "score": match.score
                })

        logger.info(
            "Pinecone retrieval completed | results=%d",
            len(contexts)
        )

        return contexts

    except ConfigurationError:
        raise

    except Exception:
        logger.exception("Pinecone retrieval failed")

        raise RuntimeError(
            "Unable to retrieve information from the knowledge base."
        ) from None


def generate_answer(question):

    try:
        _, gemini_key = get_api_keys()

        contexts = retrieve_context(question)

        if not contexts:
            logger.warning("No relevant documents retrieved")

            return (
                "I could not find relevant information "
                "in the available documents."
            )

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

        client = genai.Client(api_key=gemini_key)

        response = client.interactions.create(
            model=MODEL_NAME,
            input=prompt,
            store=False
        )

        if not response.output_text:
            logger.warning("Gemini returned an empty response")

            return "The AI service returned an empty response. Please try again."

        logger.info("Gemini answer generated successfully")

        return response.output_text

    except ConfigurationError:
        raise

    except RuntimeError:
        raise

    except Exception:
        logger.exception("Gemini answer generation failed")

        raise RuntimeError(
            "Unable to generate an answer using the AI service."
        ) from None
