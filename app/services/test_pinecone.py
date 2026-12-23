from embedding_services import generate_embeddings
from vector_services import store_vectors

texts = [
    "Employees are entitled to 20 days of annual leave.",
    "The company provides health insurance to employees.",
    "Employees must follow company security policies."
]

# Generate embeddings
embeddings = generate_embeddings(texts)

# Store vectors in Pinecone
store_vectors(
    chunks=texts,
    embeddings=embeddings,
    document_name="test_document"
)

print("Pinecone storage test completed!")
