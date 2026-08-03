from chatbot.gemini import ask_ai
from datetime import date


def generate_study_plan(subject, exam_date, hours):

    today = date.today()

    days_left = (exam_date - today).days

    if days_left <= 0:
        return "❌ Exam date must be after today's date."

    prompt = f"""
You are an expert AI Study Planner.

Today's Date:
{today}

Exam Date:
{exam_date}

Days Remaining:
{days_left}

Subject:
{subject}

Daily Study Hours:
{hours}

Instructions:

1. Create a study plan ONLY for {days_left} days.
2. Do NOT create Month-wise plans.
3. Create a Day-wise schedule.
4. Divide the syllabus equally.
5. Reserve the last 2 days for:
   - Revision
   - Mock Test
6. Keep each day's work achievable within {hours} hour(s).
7. Return the answer as a Markdown table.

Example:

| Day | Topics | Time |
|-----|--------|------|
| Day 1 | Java Basics | 3 Hours |
| Day 2 | Variables & Operators | 3 Hours |

Generate the study plan now.
"""

    return ask_ai(prompt)