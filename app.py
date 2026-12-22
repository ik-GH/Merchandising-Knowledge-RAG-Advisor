
import os
import streamlit as st

# Page configuration
st.set_page_config(
    page_title="Merchandising Knowledge RAG Advisor",
    page_icon="🛍️",
    layout="centered"
)

st.title("🛍️ Merchandising Knowledge RAG Advisor")

st.caption(
    "AI-powered assistant for retail products, promotions, "
    "returns and inventory policies."
)

# Load cloud secrets into environment variables.
# Locally, existing .env values remain available.
try:
    if "PINECONE_API_KEY" in st.secrets:
        os.environ["PINECONE_API_KEY"] = st.secrets["PINECONE_API_KEY"]

    if "GEMINI_API_KEY" in st.secrets:
        os.environ["GEMINI_API_KEY"] = st.secrets["GEMINI_API_KEY"]
except Exception:
    pass

# Import after loading secrets
from src.agents.graph import run_agentic_workflow

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# User input
question = st.chat_input("Ask your retail question...")

if question:
    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        with st.spinner("Searching knowledge base and generating answer..."):
            try:
                answer = run_agentic_workflow(question)

            except Exception as e:
                answer = f"Unable to generate an answer. Error: {e}"

            st.markdown(answer)

    st.session_state.messages.append({
        "role": "assistant",
        "content": answer
    })

# Sidebar
with st.sidebar:
    st.header("About")

    st.write(
        "This assistant uses LangGraph agents, "
        "Pinecone vector search and Gemini to answer retail questions."
    )

    st.divider()

    if st.button("Clear conversation"):
        st.session_state.messages = []
        st.rerun()
