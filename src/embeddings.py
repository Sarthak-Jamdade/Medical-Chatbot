from sentence_transformers import SentenceTransformer

sentences = [
    "The patient is experiencing chest pain.",
    "The doctor prescribed medication for the patient.",
    "The nurse provided care to the patient."
]

model = SentenceTransformer('all-MiniLM-L6-v2')
embeddings = model.encode(sentences)

print(embeddings)