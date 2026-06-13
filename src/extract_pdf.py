from pypdf import PdfReader
reader = PdfReader("D:\\ChatBot\\Medical-Chatbot\\data\\Medical_book.pdf")

all_text = ""
for page in reader.pages:
    text = page.extract_text()
    all_text += text

    if text:
        print(text[0:1000])  # Print the first 1000 characters of each page

with open("D:\\ChatBot\\Medical-Chatbot\\data\\Medical_text.txt", "w", encoding="utf-8") as f:
    f.write(all_text)
print("All text has been extracted and saved to Medical_text.txt")
