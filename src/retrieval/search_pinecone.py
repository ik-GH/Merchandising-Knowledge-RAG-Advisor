
import os
from dotenv import load_dotenv
from pinecone import Pinecone
from sentence_transformers import SentenceTransformer

load_dotenv()

# Connect to Pinecone
api_key = os.getenv("PINECONE_API_KEY")

if not api_key:
    raise ValueError("Pinecone API key not found!")

pc = Pinecone(api_key=api_key)
index = pc.Index("merchandising-rag")

# Load embedding model
model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")

# User question
query = "What is the return period for purchased products?"

print("User question:", query)

# Generate query embedding
query_embedding = model.encode(
    query,
    normalize_embeddings=True
).tolist()

# Retrieve relevant chunks
results = index.query(
    vector=query_embedding,
    top_k=3,
    include_metadata=True
)

print("\nRetrieved policy information:\n")

for i, match in enumerate(results.matches, start=1):

    print(f"\nResult {i}")
    print("Source:", match.metadata.get("source"))
    print("Similarity:", round(match.score, 4))

    print("\nRetrieved text:")
    print(match.metadata.get("content"))

    print("-" * 60)
