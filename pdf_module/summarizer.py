from chatbot.gemini import ask_ai


def summarize_pdf(text):

    prompt = f"""
You are an AI Study Assistant.

Summarize these notes.

Include:

• Important Topics
• Definitions
• Key Concepts
• Revision Notes

Notes:

{text[:12000]}
"""

    return ask_ai(prompt)