import numpy as np
import chromadb

client = chromadb.Client()

collection = client.create_collection(name="medical_chunks")

collection.add (
    documents=[
        "This is the first chunk of medical text.",
        "This is the second chunk of medical text.",
        "This is the third chunk of medical text."
    ],
    ids=["chunk1", "chunk2", "chunk3"],
)

# data = collection.get()

data = collection.get(
    include=["documents", "embeddings"]
)

results = collection.query(
    query_texts=["first chunk"],
    n_results=1
)

print(results)
