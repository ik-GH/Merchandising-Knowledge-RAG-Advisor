
from sentence_transformers import SentenceTransformer

# Load embedding model
model = SentenceTransformer(
    "sentence-transformers/all-MiniLM-L6-v2"
)

# Sample retail sentences
sentences = [
    "Customers can return products within 30 days.",
    "What is the return period for purchased products?",
    "Wireless headphones cost 2500."
]

# Generate embeddings
embeddings = model.encode(sentences)

print("Embedding generation completed!")

print("\nNumber of sentences:", len(sentences))

print("Embedding shape:", embeddings.shape)

print("\nFirst sentence vector:")
print(embeddings[0])

print("\nVector dimensions:", len(embeddings[0]))
