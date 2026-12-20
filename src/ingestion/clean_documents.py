
from pathlib import Path
import pandas as pd
import re

# Input and output paths
INPUT_FILE = Path("data/processed/loaded_documents.csv")

OUTPUT_DIR = Path("data/processed")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

OUTPUT_FILE = OUTPUT_DIR / "cleaned_documents.csv"


# Load extracted documents
df = pd.read_csv(INPUT_FILE)

print("Original document count:", len(df))


def clean_text(text):

    # Handle missing values
    if pd.isna(text):
        return ""

    # Normalize whitespace
    text = re.sub(r"\s+", " ", str(text))

    # Remove unnecessary special characters
    text = re.sub(r"[^\w\s.,:;%\-()/]", "", text)

    # Remove leading and trailing spaces
    text = text.strip()

    return text


# Apply cleaning
df["content"] = df["content"].apply(clean_text)


# Remove empty records
df = df[df["content"] != ""]


# Remove duplicate records
df = df.drop_duplicates(
    subset=["source", "content"]
)


# Save cleaned documents
df.to_csv(OUTPUT_FILE, index=False)


print("\nCleaning completed successfully!")

print("Cleaned document count:", len(df))

print("Missing content:", df["content"].isnull().sum())

print("\nSample cleaned document:")
print(df.iloc[0]["content"])

print("\nSaved to:", OUTPUT_FILE)
