from pypdf import PdfReader
reader = PdfReader("D:\\ChatBot\\Medical-Chatbot\\data\\Medical_book.pdf")

for i in range(len(reader.pages)):
    page = reader.pages[i]
    text = page.extract_text()
    print(text[0:1000])