#Count Characters in a String

with open("D:\\ChatBot\\Medical-Chatbot\\data\\Medical_text.txt", "r", encoding="utf-8") as f:
    text = f.read()
    character_count = len(text)
print(f"Total number of characters in the text: {character_count}")


