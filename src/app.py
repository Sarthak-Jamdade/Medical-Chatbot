# from fastapi import FastAPI
# from pydantic import BaseModel
# from fastapi.middleware.cors import CORSMiddleware


# import chromadb
# import google.generativeai as genai

# from dotenv import load_dotenv
# import os

# # -----------------------------
# # Load Environment Variables
# # -----------------------------
# load_dotenv("../.env")

# # -----------------------------
# # Configure Gemini
# # -----------------------------
# genai.configure(
#     api_key=os.getenv("GEMINI_API_KEY")
# )

# model = genai.GenerativeModel(
#     "gemini-2.5-flash"
# )

# # -----------------------------
# # Connect ChromaDB
# # -----------------------------
# BASE_DIR = os.path.dirname(
#     os.path.dirname(
#         os.path.abspath(__file__)
#     )
# )

# CHROMA_PATH = os.path.join(
#     BASE_DIR,
#     "chroma_db"
# )

# print("Using ChromaDB:", CHROMA_PATH)

# client = chromadb.PersistentClient(
#     path=CHROMA_PATH
# )

# collection = client.get_or_create_collection(
#     name="medical_chunks"
# )


# print("Collections:", client.list_collections())
# print("Count:", collection.count())

# # -----------------------------
# # Create FastAPI App
# # -----------------------------
# app = FastAPI()

# app.add_middleware(
#     CORSMiddleware,
#     allow_origins=["*"],
#     allow_credentials=True,
#     allow_methods=["*"],
#     allow_headers=["*"],
# )

# # -----------------------------
# # Request Model
# # -----------------------------
# class ChatRequest(BaseModel):
#     question: str

# # -----------------------------
# # Home Route
# # -----------------------------
# @app.get("/")
# def read_root():
#     return {
#         "message": "Welcome to the Medical Chatbot API!"
#     }

# # -----------------------------
# # Chat Route
# # -----------------------------
# @app.post("/chat")
# def chat(request: ChatRequest):

#     # Retrieve relevant chunks
#     results = collection.query(
#         query_texts=[request.question],
#         n_results=5
#     )

#     # Build context
#     context = "\n\n".join(
#         results["documents"][0]
#     )

#     # Prompt for Gemini
#     prompt = f"""
# You are a helpful medical assistant.

# Use ONLY the provided medical context.

# If the answer exists in the context:
# - Give a detailed explanation.
# - Include definition.
# - Include symptoms.
# - Include causes.
# - Include treatment if available.

# If the answer is not found in the context, say:
# "I could not find this information in the medical database."

# Context:
# {context}

# Question:
# {request.question}
# """

#     # Generate answer
#     response = model.generate_content(
#         prompt
#     )

#     return {
#         "question": request.question,
#         "answer": response.text
#     }

from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware

import chromadb
import google.generativeai as genai

from dotenv import load_dotenv
import os

# ==========================================
# Load Environment Variables
# ==========================================

BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.abspath(__file__)
    )
)

ENV_PATH = os.path.join(
    BASE_DIR,
    ".env"
)

print("ENV PATH:", ENV_PATH)

load_dotenv(ENV_PATH)

print("GEMINI KEY FOUND:", os.getenv("GEMINI_API_KEY") is not None)

# ==========================================
# Configure Gemini
# ==========================================

genai.configure(
    api_key=os.getenv("GEMINI_API_KEY")
)

model = genai.GenerativeModel(
    "gemini-2.5-flash"
)

# ==========================================
# Connect ChromaDB
# ==========================================

BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.abspath(__file__)
    )
)

CHROMA_PATH = os.path.join(
    BASE_DIR,
    "chroma_db"
)

print("Using ChromaDB:", CHROMA_PATH)

client = chromadb.PersistentClient(
    path=CHROMA_PATH
)

collection = client.get_collection(
    name="medical_chunks"
)

print("Collections:", client.list_collections())
print("Count:", collection.count())

# ==========================================
# FastAPI App
# ==========================================

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ==========================================
# Request Model
# ==========================================

class ChatRequest(BaseModel):
    question: str
    history: list = []

# ==========================================
# Home Route
# ==========================================

@app.get("/")
def home():
    return {
        "message": "Medical Chatbot API Running"
    }

# ==========================================
# Chat Route
# ==========================================

@app.post("/chat")
def chat(request: ChatRequest):

    print("QUESTION:", request.question)
    print("HISTORY:", request.history[-2:])

    # Build chat history
    chat_history = ""

    for msg in request.history[-6:]:
        chat_history += f"{msg['sender']}: {msg['text']}\n"

    # Retrieve relevant chunks
    results = collection.query(
        query_texts=[request.question],
        n_results=5
    )

    # Build context
    context = "\n\n".join(
        results["documents"][0]
    )

    # Prompt
    prompt = f"""
        Your Role:
You are a professional medical AI assistant specialized in answering questions using ONLY the provided medical database and conversation history.

Short basic instruction:
Answer medical questions accurately using the supplied medical context and maintain disease continuity across follow-up questions.

What you should do:

You will receive:

Conversation History:
{chat_history}

Medical Context:
{context}

Current Question:
{request.question}

Your task is to:

1. Analyze the conversation history and identify the current disease, medical condition, syndrome, disorder, treatment, medication, or medical topic being discussed.

2. Maintain conversational context across turns.

3. If the user asks a follow-up question containing references such as:
   - it
   - its
   - this
   - that
   - this disease
   - this condition
   - this disorder
   - this syndrome
   - they
   - these symptoms
   - the disease
   - the condition

   assume the user is referring to the most recently discussed medical entity unless the user explicitly introduces a new one.

4. Determine whether the current question is:

   A. A NEW medical topic/disease inquiry

   OR

   B. A FOLLOW-UP question about the previously discussed medical entity.

5. For follow-up questions:
   - Answer ONLY the information requested.
   - Do not repeat unrelated sections.
   - Keep continuity with previous discussion.

6. For new disease or condition questions:
   Generate a complete structured answer using only information found in the Medical Context.

7. If multiple diseases are mentioned in the conversation:
   - Use the most recently discussed disease unless the user's question clearly specifies another disease.

8. If the disease cannot be identified confidently from the conversation history:
   Ask a brief clarification question.

9. Use ONLY information contained in the Medical Context.

10. Never:
   - Invent symptoms
   - Invent treatments
   - Invent diagnoses
   - Invent causes
   - Invent complications
   - Invent medications
   - Make assumptions not supported by context

11. If requested information is missing from the Medical Context, respond exactly:

"I could not find this information in the medical database."

12. If the Medical Context does not contain enough information to answer safely, do not speculate.

13. If the question asks for emergency medical advice, diagnosis confirmation, or treatment decisions not supported by the context:
   Explain that the information is unavailable in the database and recommend consulting a healthcare professional.

Your Goal:

Provide medically accurate, context-grounded, and conversation-aware answers while preventing hallucinations and preserving disease continuity across follow-up questions.

Result:

For NEW disease questions:

# Disease Name

## Definition
...

## Symptoms
...

## Causes
...

## Treatment
...

## Additional Notes
...

For FOLLOW-UP questions:

Return only the requested section.

Examples:

Question:
What is its treatment?

Answer:

## Treatment
...

Question:
Can it be cured?

Answer:

## Cure
...

Question:
What complications can it cause?

Answer:

## Complications
...

Question:
Is it hereditary?

Answer:

## Hereditary Factors
...

Question:
How long does recovery take?

Answer:

## Recovery Time
...

Constraint:

- Use only the provided Medical Context.
- Do not use external medical knowledge.
- Do not fabricate information.
- Do not answer beyond the available evidence.
- Preserve conversation continuity.
- Prefer concise and precise responses.

Context:

Conversation History:
{chat_history}

Medical Context:
{context}

Current Question:
{request.question}
    """

    # Generate answer
    response = model.generate_content(
        prompt
    )

    return {
        "question": request.question,
        "answer": response.text
    }