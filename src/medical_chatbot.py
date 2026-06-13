import chromadb
import google.generativeai as genai

from dotenv import load_dotenv
import os

load_dotenv("../.env")

genai.configure(
    api_key=os.getenv("GEMINI_API_KEY")
)

model = genai.GenerativeModel(
    "gemini-2.5-flash"
)

client = chromadb.PersistentClient(
    path="../chroma_db"
)

collection = client.get_collection(name="medical_chunks")

while True:

    question = input("\nAsk Question: ")

    if question.lower() in ["exit", "quit"]:
        print("Exiting...")
        break

    results = collection.query(
        query_texts=[question],
        n_results=5
    )

    context = "\n\n".join(
        results["documents"][0]
    )

    prompt = f"""
    You are a helpful medical assistant.

    Use ONLY the provided medical context.

    If the answer exists in the context:
    - Give a detailed explanation.
    - Include definition.
    - Include symptoms.
    - Include causes.
    - Include treatment if available.

    If the answer is not found in the context, say:
    "I could not find this information in the medical database."

    Context:
    {context}

    Question:
    {question}
    """

    response = model.generate_content(
        prompt
    )

    print("\nAnswer:\n")
    print(response.text)