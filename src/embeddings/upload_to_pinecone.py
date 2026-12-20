
from pathlib import Path
import os
import numpy as np
import pandas as pd

from dotenv import load_dotenv
from pinecone import Pinecone

load_dotenv()

VECTOR_FILE = Path("data/processed/embedded_chunks.npz")
CHUNKS_FILE = Path("data/processed/document_chunks.csv")

# Load vectors and original chunk text
embeddings = np.load(VECTOR_FILE)["embeddings"]
metadata_df = pd.read_csv(CHUNKS_FILE)

print("Vectors loaded:", embeddings.shape)
print("Chunks loaded:", len(metadata_df))

# Validate data
if len(embeddings) != len(metadata_df):
    raise ValueError("Vector and metadata counts do not match!")

if metadata_df["chunk_id"].duplicated().any():
    raise ValueError("Duplicate vector IDs found!")

# Connect to Pinecone
api_key = os.getenv("PINECONE_API_KEY")

if not api_key:
    raise ValueError("Pinecone API key not found!")

pc = Pinecone(api_key=api_key)
index = pc.Index("merchandising-rag")

# Prepare records
records = []

for i, row in metadata_df.iterrows():
    records.append({
        "id": row["chunk_id"],
        "values": embeddings[i].tolist(),
        "metadata": {
            "source": row["source"],
            "file_type": row["file_type"],
            "chunk_number": int(row["chunk_number"]),
            "content": str(row["content"])
        }
    })

# Upload in batches
batch_size = 100

for start in range(0, len(records), batch_size):
    batch = records[start:start + batch_size]
    response = index.upsert(vectors=batch)
    print("Uploaded batch:", response.upserted_count)

print("\nVector upload completed!")

# Verify upload
stats = index.describe_index_stats()

print("\nPinecone index statistics:")
print("Total vectors:", stats.total_vector_count)
print("Dimensions:", stats.dimension)
