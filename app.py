
import os
import streamlit as st
from src.monitoring.metrics import calculate_metrics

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
import time
from src.monitoring.app_logger import logger

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []
if "response_times" not in st.session_state:
    st.session_state.response_times = []
if "total_requests" not in st.session_state:
    st.session_state.total_requests = 0

if "failed_requests" not in st.session_state:
    st.session_state.failed_requests = 0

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
      start_time = time.perf_counter()
    st.session_state.total_requests += 1

    try:
        logger.info("Chat request started")

        answer = run_agentic_workflow(question)

        elapsed_time = time.perf_counter() - start_time
        st.session_state.response_times.append(elapsed_time)

        logger.info(
            "Chat request completed | status=success | response_time=%.2f seconds",
            elapsed_time
        )

    except Exception:
        elapsed_time = time.perf_counter() - start_time
        st.session_state.failed_requests += 1

        logger.exception(
            "Chat request failed | response_time=%.2f seconds",
            elapsed_time
        )

        answer = "Unable to generate an answer. Please try again."

    st.markdown(answer)
    st.caption(f"Response time: {elapsed_time:.2f} seconds")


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
st.divider()
st.subheader("Application Monitoring")

metrics = calculate_metrics(
    st.session_state.response_times,
    st.session_state.total_requests,
    st.session_state.failed_requests
)

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Requests",
    metrics["total_requests"]
)

col2.metric(
    "Average Response",
    f'{metrics["average_response_time"]} sec'
)

col3.metric(
    "Fastest Response",
    f'{metrics["min_response_time"]} sec'
)

col4.metric(
    "Slowest Response",
    f'{metrics["max_response_time"]} sec'
)

col5, col6 = st.columns(2)

col5.metric(
    "Success Rate",
    f'{metrics["success_rate"]}%'
)

col6.metric(
    "Failure Rate",
    f'{metrics["failure_rate"]}%'
)