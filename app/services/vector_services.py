import os
from dotenv import load_dotenv
from pinecone import Pinecone, ServerlessSpec

load_dotenv()

# Read environment variables
api_key = os.getenv("PINECONE_API_KEY")
index_name = os.getenv("PINECONE_INDEX_NAME")
cloud = os.getenv("PINECONE_CLOUD", "aws")
region = os.getenv("PINECONE_REGION", "us-east-1")

# Check API key
if not api_key:
    raise ValueError("PINECONE_API_KEY is missing")

if not index_name:
    raise ValueError("PINECONE_INDEX_NAME is missing")


# Connect to Pinecone
pc = Pinecone(api_key=api_key)


# Check whether index exists
existing_indexes = [
    index.name for index in pc.indexes.list()
]

if index_name not in existing_indexes:

    print("Creating Pinecone index...")

    pc.create_index(
        name=index_name,
        dimension=384,
        metric="cosine",
        spec=ServerlessSpec(
            cloud=cloud,
            region=region
        )
    )

    print("Pinecone index created successfully!")

else:
    print("Pinecone index already exists!")


# Connect to the index
index = pc.Index(index_name)


# Store embeddings in Pinecone
def store_vectors(
    chunks: list[str],
    embeddings: list[list[float]],
    document_name: str,
    document_id: str
) -> None:

    vectors = []

    for i, embedding in enumerate(embeddings):

        vector = {
            "id": f"{document_id}_{i}",
            "values": embedding,
            "metadata": {
                "text": chunks[i],
                "document_name": document_name,
                "document_id": document_id,
                "chunk_number": i
            }
        }

        vectors.append(vector)

    index.upsert(vectors=vectors)

    print(f"Successfully stored {len(vectors)} vectors!")
    

def search_vectors(
    query_embedding: list[float],
    top_k: int = 3
) -> list[str]:

    results = index.query(
        vector=query_embedding,
        top_k=top_k,
        include_metadata=True
    )

    retrieved_chunks = []

    for match in results.matches:

        if match.metadata and "text" in match.metadata:
            retrieved_chunks.append(match.metadata["text"])

    return retrieved_chunks

