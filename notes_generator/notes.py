import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)


def generate_notes(text, note_type):

    prompts = {

        "Short Notes": f"""
Create concise study notes from the following content.

Requirements:
- Maximum 300 words
- Include headings
- Focus on important concepts
- Easy to revise

Content:
{text}
""",

        "Detailed Notes": f"""
Create detailed study notes.

Requirements:
- Explain every important concept
- Use headings and subheadings
- Include examples where needed
- Student-friendly language

Content:
{text}
""",

        "Bullet Notes": f"""
Convert the following content into bullet-point notes.

Requirements:
- No long paragraphs
- Easy to memorize
- Cover all important concepts

Content:
{text}
""",

        "Revision Notes": f"""
Create last-minute revision notes.

Requirements:
- Only important points
- Highlight definitions
- Highlight formulas (if any)
- Highlight facts
- Use bullet points

Content:
{text}
""",

        "One Page Summary": f"""
Summarize the following content into one page.

Requirements:
- Exam-oriented
- Only important concepts
- Well organized

Content:
{text}
"""
    }

    try:

        response = client.models.generate_content(
            model="gemini-3.6-flash",
            contents=prompts[note_type]
        )

        return response.text

    except Exception as e:

        return str(e)