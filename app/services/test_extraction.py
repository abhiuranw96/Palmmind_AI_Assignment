from document_services import split_text

text = """
Machine learning is a branch of artificial intelligence.
It allows computers to learn patterns from data.

Deep learning is a subset of machine learning.
It uses neural networks to learn complex patterns.

Natural Language Processing helps computers
understand and process human language.
"""

# Fixed-size chunking
fixed_chunks = split_text(text, "fixed")

print("FIXED SIZE CHUNKS")
for i, chunk in enumerate(fixed_chunks):
    print(f"\nChunk {i+1}:")
    print(chunk)


# Recursive chunking
recursive_chunks = split_text(text, "recursive")

print("\nRECURSIVE CHUNKS")
for i, chunk in enumerate(recursive_chunks):
    print(f"\nChunk {i+1}:")
    print(chunk)
