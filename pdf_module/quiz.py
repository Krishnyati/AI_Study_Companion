import json
from chatbot.gemini import ask_ai


def generate_quiz(pdf_text):

    prompt = f"""
Generate exactly 10 multiple choice questions.

Return ONLY JSON.

Example:

[
  {{
    "question":"What is Python?",
    "options": {{
      "A":"Language",
      "B":"Animal",
      "C":"Browser",
      "D":"Database"
    }},
    "answer":"A"
  }}
]

If the PDF contains only assignment questions, create quiz questions using those topics.

PDF:

{pdf_text}
"""

    response = ask_ai(prompt)

    # Remove markdown if Gemini returns ```json
    response = response.strip()

    if response.startswith("```json"):
        response = response.replace("```json", "", 1)

    if response.startswith("```"):
        response = response.replace("```", "", 1)

    if response.endswith("```"):
        response = response[:-3]

    response = response.strip()

    print(response)   # <-- Debug: prints Gemini's response in the terminal

    try:
        return json.loads(response)

    except Exception as e:
        print("Quiz JSON Error:", e)
        print(response)
        return None