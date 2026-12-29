
# Merchandising Knowledge RAG Advisor

An AI-powered retail merchandising assistant built using Retrieval-Augmented Generation (RAG), LangGraph, Pinecone, Gemini and Streamlit.

The application answers retail questions related to products, promotions, returns and inventory using retrieved information from a retail knowledge base.

## Project Overview

The Merchandising Knowledge RAG Advisor helps users retrieve relevant retail information through a conversational interface.

It combines semantic search with a large language model to generate context-grounded answers and provide source document references.


## Architecture

```text
              User
                |
                v
       Streamlit Chat Interface
                |
                v
       LangGraph Supervisor
                |
       +--------+--------+--------+
       |        |        |        |
       v        v        v        v
    Product  Returns Promotion Inventory
     Agent    Agent    Agent    Agent
       |        |        |        |
       +--------+--------+--------+
                |
                v
        Pinecone Vector DB
                |
                v
         Semantic Retrieval
                |
                v
            Gemini LLM
                |
                v
       Context-Grounded Answer
                |
                v
          Streamlit UI
```

## Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| Frontend | Streamlit |
| Agent Orchestration | LangGraph |
| Vector Database | Pinecone |
| LLM | Google Gemini |
| Embeddings | Sentence Transformers |
| Embedding Model | all-MiniLM-L6-v2 |
| Backend API | FastAPI |
| Containerization | Docker |
| CI/CD | GitHub Actions |
| Source Control | Git and GitHub |
| Cloud Hosting | Streamlit Community Cloud |

## Project Features

- Retail document ingestion and preprocessing.
- Text cleaning and document chunking.
- Semantic embeddings generation.
- Pinecone vector indexing and retrieval.
- LangGraph supervisor and specialist agents.
- Gemini-powered answer generation.
- Source document references.
- Application logging and error handling.
- Response-time monitoring.
- Success and failure rate tracking.
- Docker image creation and publishing.
- GitHub Actions automated Docker build and push.

## Agent Responsibilities

| Agent | Responsibility |
|---|---|
| Product Agent | Product catalogue questions |
| Returns Agent | Return policies |
| Promotion Agent | Promotion and discount policies |
| Inventory Agent | Inventory procedures |

The supervisor identifies the appropriate route and delegates the question to a specialist agent.

## Monitoring

The application includes a lightweight monitoring dashboard.

Metrics tracked:

- Total requests
- Average response time
- Fastest response
- Slowest response
- Success rate
- Failure rate

Structured logs capture request status, response time, retrieval activity and generation failures.

Current dashboard metrics are maintained in Streamlit session state and are not persistent across restarts.

## Error Handling

The application handles:

- Missing API credentials.
- Pinecone retrieval failures.
- Gemini generation failures.
- Empty retrieval results.
- Unexpected generation errors.

Technical details are recorded in application logs, while controlled error messages are returned to the user.

## Project Structure

merchandising-knowledge-rag-advisor/
|
|-- api/
|-- config/
|-- data/
|   |-- raw/
|   |-- processed/
|-- monitoring/
|-- notebooks/
|-- pipelines/
|-- src/
|   |-- agents/
|   |-- embeddings/
|   |-- evaluation/
|   |-- generation/
|   |-- ingestion/
|   |-- monitoring/
|   |-- retrieval/
|-- tests/
|-- .github/
|   |-- workflows/
|-- app.py
|-- Dockerfile
|-- requirements.txt
|-- start.sh
|-- README.md

## Local Setup

### 1. Clone the repository

git clone https://github.com/ik-GH/Merchandising-Knowledge-RAG-Advisor.git

cd Merchandising-Knowledge-RAG-Advisor

### 2. Create a virtual environment

python -m venv venv

### 3. Activate the environment

Windows PowerShell:

.\venv\Scripts\Activate.ps1

### 4. Install dependencies

pip install -r requirements.txt

### 5. Configure environment variables

Create a .env file in the project root:

PINECONE_API_KEY=your_pinecone_api_key
GEMINI_API_KEY=your_gemini_api_key

Never commit API keys to GitHub.

### 6. Run the application

streamlit run app.py

Open:

http://localhost:8501

## Cloud Deployment

The Streamlit application is deployed using Streamlit Community Cloud.

Deployment configuration:

- Repository: ik-GH/Merchandising-Knowledge-RAG-Advisor
- Branch: main
- Main file: app.py

API credentials are configured using Streamlit Cloud Secrets.

## Docker

The project includes a Dockerfile for containerizing the application.

Docker Hub image:

khadeer1/merchandising-rag-advisor

## CI/CD Pipeline

GitHub Actions automates the Docker image publishing workflow.

Pipeline:

GitHub Push
    |
    v
GitHub Actions Trigger
    |
    v
Checkout Repository
    |
    v
Configure Docker Buildx
    |
    v
Authenticate with Docker Hub
    |
    v
Build Docker Image
    |
    v
Push Image to Docker Hub

The current workflow builds and pushes Docker images. It does not automatically deploy the image to Streamlit Community Cloud.

## Future Improvements

- Persistent monitoring and historical metrics.
- More comprehensive automated tests.
- Improved supervisor routing and agent evaluation.
- Retrieval relevance evaluation.
- Retry and timeout policies for external APIs.
- Production-grade deployment and observability.

## Author

Developed as an end-to-end retail AI and Agentic RAG project.
