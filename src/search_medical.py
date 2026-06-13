import chromadb

client = chromadb.PersistentClient(
    path = "D:\\ChatBot\\Medical-Chatbot\\chroma_db"
)

collection = client.get_collection(name="medical_chunks")

results = collection.query(
    query_texts=["What is diabetes?"],
    n_results=3
)

print(results["documents"][0])