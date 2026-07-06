import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

MODEL = "gemini-2.5-flash"


def get_ai_response(messages):

    conversation = []

    for msg in messages:

        if msg["role"] == "system":
            continue

        conversation.append(
            f"{msg['role'].capitalize()}: {msg['content']}"
        )

    prompt = "\n".join(conversation)

    prompt += """

You are My AI.

Always answer exactly like ChatGPT.

Rules:

- Use headings.
- Use bullet points.
- Use numbered lists.
- Use markdown tables whenever useful.
- Never write one giant paragraph.
- Keep explanations clean.
- Use emojis only where helpful.
- Explain step by step.
- Format code inside markdown code blocks.
- If user uploads a PDF, summarize with headings.
- If user uploads CSV or Excel, explain using tables.
- If user uploads an image, describe it clearly.
- Be professional and modern.
"""

    try:

        response = client.models.generate_content(
            model=MODEL,
            contents=prompt
        )

        return response.text

    except Exception as e:

        return f"❌ {e}"