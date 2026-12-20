print("Pinecone index script started!")
import os
from dotenv import load_dotenv
from pinecone import Pinecone, ServerlessSpec

# Load API key from project .env
load_dotenv()

api_key = os.getenv("PINECONE_API_KEY")

if not api_key:
    raise ValueError("PINECONE_API_KEY not found in .env")

# Connect to Pinecone
pc = Pinecone(api_key=api_key)

index_name = "merchandising-rag"

# Check whether the index already exists
existing_indexes = pc.list_indexes().names()

if index_name not in existing_indexes:

    print("Creating Pinecone index...")

    pc.create_index(
        name=index_name,
        dimension=384,
        metric="cosine",
        spec=ServerlessSpec(
            cloud="aws",
            region="us-east-1"
        )
    )

    print("Index created successfully!")

else:
    print("Index already exists.")

# Connect to the index
index = pc.Index(index_name)

# Display index details
print("\nPinecone connection successful!")
print("Index name:", index_name)
print("Index host:", index.describe_index_stats())
