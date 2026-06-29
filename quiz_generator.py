from groq import Groq
from dotenv import load_dotenv
import os
import json
import re

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

client = Groq(api_key=api_key)

def generate_quiz(topic):
    prompt = f"""
Generate exactly 5 multiple choice questions about "{topic}".

Return ONLY a JSON array.

Example:

[
  {{
    "question": "What is AI?",
    "options": {{
      "A": "Option A",
      "B": "Option B",
      "C": "Option C",
      "D": "Option D"
    }},
    "answer": "B"
  }}
]

Do not include explanations.
Do not include markdown.
Do not include any text before or after the JSON.
"""

    try:
        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[
                {
                    "role": "system",
                    "content": "You are a quiz generator that returns valid JSON only."
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0.3,
            max_tokens=1500
        )

        result = response.choices[0].message.content.strip()

        print("\nMODEL RESPONSE:\n")
        print(result)

        # Remove markdown blocks if present
        result = result.replace("```json", "")
        result = result.replace("```", "").strip()

        # Extract JSON array
        match = re.search(r'\[.*\]', result, re.DOTALL)

        if match:
            result = match.group(0)

        quiz = json.loads(result)

        return quiz

    except Exception as e:
        print("\n========== ERROR ==========")
        print(type(e).__name__)
        print(str(e))
        print("===========================\n")
        return None