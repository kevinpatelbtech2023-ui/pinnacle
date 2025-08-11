# services/gpt.py
import os
import json
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def generate_questions(resume_text: str):
    shortened_resume = resume_text[:1500]

    prompt = f"""
    You are an interviewer. Based on the following resume information,
    generate exactly 5 interview questions in pure JSON format.
    Do NOT include any extra text before or after the JSON.

    Resume Summary:
    {shortened_resume}

    Format:
    [
      {{ "question": "Question text", "difficulty": "easy" }},
      {{ "question": "Question text", "difficulty": "medium" }},
      {{ "question": "Question text", "difficulty": "hard" }}
    ]
    """

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You are a helpful interview question generator."},
            {"role": "user", "content": prompt}
        ],
        temperature=0.7
    )

    raw_output = response.choices[0].message.content.strip()

    # Try to load JSON directly
    try:
        return json.loads(raw_output)
    except json.JSONDecodeError:
        # Attempt to extract JSON between first [ and last ]
        try:
            start = raw_output.index("[")
            end = raw_output.rindex("]") + 1
            json_str = raw_output[start:end]
            return json.loads(json_str)
        except:
            raise ValueError("Could not parse GPT output as JSON.")
