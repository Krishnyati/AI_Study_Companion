import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)


def generate_questions(text, question_type, difficulty, num_questions):

    prompt = f"""
You are an expert teacher.

Study the following content and generate {num_questions} {difficulty} level {question_type}.

Rules:
- Questions should be exam-oriented.
- Do not include answers.
- Number every question.
- Avoid duplicate questions.
- Focus on the most important topics.

Content:

{text}
"""

    try:

        response = client.models.generate_content(
            model="gemini-3.6-flash",
            contents=prompt
        )

        return response.text

    except Exception as e:

        return str(e)