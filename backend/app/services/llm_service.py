

import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("GROQ_API_KEY not found in .env file")

client = Groq(api_key=api_key)


def generate_answer(prompt: str) -> str:
    try:
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {
                    "role": "system",
                    "content": (
                        "You are a multilingual AI technical documentation "
                        "assistant. Answer accurately in the language "
                        "requested by the user. Support English, Telugu, "
                        "Hindi, Tamil, Kannada and Malayalam. Use simple "
                        "language and preserve technical terms and code."
                    )
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0.3,
            max_tokens=1500
        )

        return response.choices[0].message.content or ""

    except Exception as e:
        return f"Groq API Error: {str(e)}"
