import os
from groq import Groq


client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


def ai_analyze(claims, links, score):

    prompt = f"""
You are an AI news verification assistant.

Claims:
{claims}

Evidence Links:
{links}

The credibility score calculated by the system is: {score} out of 100.

Your task:
1. Explain why the score is this value.
2. Discuss evidence quality and source reliability.
3. Provide reasoning only.

IMPORTANT:
- Do NOT generate a new score.
- Use the provided score only.
"""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=0.2
    )

    return response.choices[0].message.content