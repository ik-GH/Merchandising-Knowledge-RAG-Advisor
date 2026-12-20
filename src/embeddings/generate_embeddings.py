
from pathlib import Path
import pandas as pd
import numpy as np
from sentence_transformers import SentenceTransformer

# Input and output paths
INPUT_FILE = Path("data/processed/document_chunks.csv")

OUTPUT_DIR = Path("data/processed")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

OUTPUT_FILE = OUTPUT_DIR / "embedded_chunks.npz"
METADATA_FILE = OUTPUT_DIR / "embedding_metadata.csv"

# Load document chunks
df = pd.read_csv(INPUT_FILE)

print("Total chunks loaded:", len(df))

# Load embedding model
model = SentenceTransformer(
    "sentence-transformers/all-MiniLM-L6-v2"
)

# Generate embeddings
texts = df["content"].fillna("").tolist()

embeddings = model.encode(
    texts,
    normalize_embeddings=True,
    show_progress_bar=True
)

# Save numerical vectors
np.savez_compressed(
    OUTPUT_FILE,
    embeddings=embeddings
)

# Save corresponding metadata
df.drop(columns=["content"]).to_csv(
    METADATA_FILE,
    index=False
)

print("\nEmbedding generation completed!")

print("Number of vectors:", embeddings.shape[0])
print("Vector dimensions:", embeddings.shape[1])

print("\nSaved vectors:", OUTPUT_FILE)
print("Saved metadata:", METADATA_FILE)
