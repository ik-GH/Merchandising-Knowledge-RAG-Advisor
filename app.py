
import streamlit as st
import requests

# Page configuration
st.set_page_config(
    page_title="Merchandising Knowledge RAG Advisor",
    page_icon="🛍️",
    layout="centered"
)

# Application title
st.title("🛍️ Merchandising Knowledge RAG Advisor")

st.caption(
    "AI-powered assistant for retail products, promotions, "
    "returns and inventory policies."
)

# FastAPI endpoint
API_URL = "http://127.0.0.1:8000/chat"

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

    # Display user question
    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.markdown(question)

    # Call FastAPI
    with st.chat_message("assistant"):

        with st.spinner("Searching knowledge base and generating answer..."):

            try:
                response = requests.post(
                    API_URL,
                    json={"question": question},
                    timeout=120
                )

                response.raise_for_status()

                answer = response.json()["answer"]

            except requests.exceptions.RequestException as e:
                answer = f"Unable to connect to the RAG API: {e}"

            except (KeyError, ValueError):
                answer = "The API returned an unexpected response."

            st.markdown(answer)

    # Save assistant response
    st.session_state.messages.append({
        "role": "assistant",
        "content": answer
    })

# Sidebar
with st.sidebar:
    st.header("About")
    st.write(
        "This assistant uses document retrieval, "
        "Pinecone and Gemini to answer retail questions."
    )

    st.divider()

    if st.button("Clear conversation"):
        st.session_state.messages = []
        st.rerun()
