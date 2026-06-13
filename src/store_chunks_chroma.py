import chromadb

client = chromadb.PersistentClient(
    path = "D:\\ChatBot\\Medical-Chatbot\\chroma_db"
)

collection = client.get_or_create_collection(name="medical_chunks")

print("Collection Name:", collection.name)

#Read Chunk File
with open(
    "D:\\ChatBot\\Medical-Chatbot\\data\\Medical_chunks.txt",
    "r",
    encoding="utf-8"
) as f:
    text = f.read()

# Split chunks
chunks = text.split("CHUNK")[1:]

print("Total Chunks:", len(chunks))

ids = []

for i in range(len(chunks)):
    ids.append(f"chunk_{i}")

collection.add(
    documents=chunks,
    ids=ids
)

print("Chunks Stored Successfully")