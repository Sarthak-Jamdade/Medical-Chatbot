with open("D:\\ChatBot\\Medical-Chatbot\\data\\Medical_chunks.txt", "r", encoding="utf-8") as f:
    text = f.read()

chunks = text.split("CHUNK")[1:]

print("Total Chunks:", len(chunks))

print("First Chunk:\n", chunks[0][:300])