import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

def generate_answer(query, context):

    prompt = f"""
You are a precise resume question-answering assistant.

Rules:
- Answer only the exact question.
- Return only the requested information.
- Do not summarize the resume.
- Do not add explanations or introductions.
- Do not include unrelated information.
- If the information is unavailable, return:
  Not mentioned in resume.

Resume:
{context}

Question:
{query}

Return only the answer:
"""

    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0,
        max_completion_tokens=256
    )

    answer = response.choices[0].message.content

    if not answer:
        return "No answer generated. Please try again."

    return answer.strip()