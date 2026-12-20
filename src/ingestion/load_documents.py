
from pathlib import Path
import pymupdf
import pandas as pd

# Input directory
DATA_DIR = Path("data/raw")

# Output directory
OUTPUT_DIR = Path("data/processed")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

documents = []


# 1. Load PDF documents
for pdf_file in DATA_DIR.glob("*.pdf"):

    pdf = pymupdf.open(pdf_file)

    text = ""

    for page in pdf:
        text += page.get_text() + "\n"

    documents.append({
        "source": pdf_file.name,
        "file_type": "PDF",
        "content": text.strip()
    })

    print(f"Loaded PDF: {pdf_file.name}")

    pdf.close()


# 2. Load product catalogue CSV
csv_file = DATA_DIR / "product_catalogue.csv"

df = pd.read_csv(csv_file)

for _, row in df.iterrows():

    content = (
        f"Product: {row['product_name']}\n"
        f"SKU: {row['sku']}\n"
        f"Category: {row['category']}\n"
        f"Brand: {row['brand']}\n"
        f"Price: {row['price']}\n"
        f"Discount: {row['discount_percent']}%\n"
        f"Stock: {row['stock_quantity']}\n"
        f"Description: {row['description']}"
    )

    documents.append({
        "source": "product_catalogue.csv",
        "file_type": "CSV",
        "content": content
    })


print("\nTotal documents loaded:", len(documents))


# 3. Save extracted content
output_file = OUTPUT_DIR / "loaded_documents.csv"

output_df = pd.DataFrame(documents)

output_df.to_csv(output_file, index=False)

print("Saved extracted documents:", output_file)

print("\nSample extracted content:")
print(documents[0]["content"])
