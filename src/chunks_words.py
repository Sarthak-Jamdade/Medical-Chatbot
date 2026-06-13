with open("D:\\ChatBot\\Medical-Chatbot\\data\\Medical_text.txt", "r", encoding="utf-8") as f:
    text = f.read()

words = text.split()

chunk_size = 300
chunks = []

for i in range(0, len(words), chunk_size):
    chunk = " ".join(words[i:i + chunk_size])
    chunks.append(chunk)
print(f"Total number of chunks: {len(chunks)}")

# Optionally, print the first chunk to verify
print(f"First chunk:\n{chunks[0]}")

#Save the chunks to a file
with open("D:\\ChatBot\\Medical-Chatbot\\data\\Medical_chunks.txt", "w", encoding="utf-8") as f:
    for index, chunk in enumerate(chunks):
        f.write(f"CHUNK{index}: {chunk}\n")
print("All chunks have been saved to Medical_chunks.txt")

