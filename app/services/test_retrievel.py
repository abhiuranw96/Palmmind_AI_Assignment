from app.services.embedding_services import generate_embeddings
from app.services.vector_services import search_vectors

question = "What is the company's leave policy?"

# Generate question embedding
query_embedding = generate_embeddings([question])[0]

# Search Pinecone
results = search_vectors(query_embedding)
print("Retrieved Documents:")
for i, chunk in enumerate(results):
    print(f"\nChunk {i+1}:")
    print(chunk)
    
