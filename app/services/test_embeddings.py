from embedding_services import generate_embeddings

texts = [
    "Machine learning is a branch of artificial intelligence.",
    "Deep learning uses neural networks.",
    "Python is a programming language."
]

embeddings = generate_embeddings(texts)

print("Number of embeddings:", len(embeddings))
print("Dimensions:", len(embeddings[0]))
