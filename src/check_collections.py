import chromadb

client = chromadb.PersistentClient(
    path="../chroma_db"
)

collections = client.list_collections()

print("Collections:", collections)

collection = client.get_collection(
    name="medical_chunks"
)

print("Count:", collection.count())