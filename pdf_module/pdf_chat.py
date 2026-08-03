from chatbot.gemini import ask_ai

def ask_pdf(pdf_text, question):

    prompt = f"""
You are an AI Study Assistant.

Answer the question ONLY using the PDF text below.

PDF:
{pdf_text}

Question:
{question}

Answer:
"""

    return ask_ai(prompt)