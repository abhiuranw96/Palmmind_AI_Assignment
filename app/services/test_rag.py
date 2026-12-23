from app.services.embedding_services import generate_embeddings
from app.services.vector_services import search_vectors
from app.services.rag_services import generate_answer

question = "What is the company's leave policy?"

# Generate embedding
query_embedding = generate_embeddings([question])[0]

# Retrieve relevant chunks
chunks = search_vectors(query_embedding)

# Combine chunks into context
context = "\n\n".join(chunks)

# Generate answer
answer = generate_answer(
    question=question,
    context=context
)
print("AI Answer:")
print(answer)
