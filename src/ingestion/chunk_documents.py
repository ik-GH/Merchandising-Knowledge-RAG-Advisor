
from pathlib import Path
import pandas as pd
from langchain_text_splitters import RecursiveCharacterTextSplitter

# Input and output paths
INPUT_FILE = Path("data/processed/cleaned_documents.csv")

OUTPUT_DIR = Path("data/processed")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

OUTPUT_FILE = OUTPUT_DIR / "document_chunks.csv"


# Load cleaned documents
df = pd.read_csv(INPUT_FILE)

print("Documents loaded:", len(df))


# Configure text splitter
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=100,
    separators=["\n\n", "\n", ". ", " ", ""]
)


all_chunks = []


# Split every document into chunks
for document_number, (_, row) in enumerate(df.iterrows()):

    chunks = text_splitter.split_text(
        str(row["content"])
    )

    for chunk_number, chunk in enumerate(chunks):

        all_chunks.append({
            "chunk_id": f"doc_{document_number}_chunk_{chunk_number}",
            "source": row["source"],
            "file_type": row["file_type"],
            "chunk_number": chunk_number,
            "content": chunk
        })


# Convert chunks to DataFrame
chunks_df = pd.DataFrame(all_chunks)


# Save chunks
chunks_df.to_csv(OUTPUT_FILE, index=False)


print("\nChunking completed successfully!")

print("Total chunks generated:", len(chunks_df))

print("\nChunks per source:")
print(chunks_df["source"].value_counts())

print("\nFirst chunk:")
print(chunks_df.iloc[0]["content"])

print("\nSaved to:", OUTPUT_FILE)
