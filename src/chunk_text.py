with open("D:\\ChatBot\\Medical-Chatbot\\data\\Medical_text.txt", "r", encoding="utf-8") as f:
    text = f.read()

chunk_size = 1000
chunks = []

for i in range(0, len(text), chunk_size):
    chunk = text[i:i + chunk_size]
    chunks.append(chunk)

print(f"Total number of chunks: {len(chunks)}")

# Optionally, print the first chunk to verify
print(f"First chunk:\n{chunks[0]}")
