
import os
from google import genai

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

# Separate conversation history for each user
conversations = {}

def ask_ai(user_id, question):

    if user_id not in conversations:
        conversations[user_id] = []

    history = conversations[user_id]

    history.append({
        "role": "user",
        "parts": [{"text": question}]
    })

    try:
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=history
        )

        answer = response.text

        history.append({
            "role": "model",
            "parts": [{"text": answer}]
        })

        return answer

    except Exception:
        # Remove the unanswered question if the API fails
        history.pop()
        raise
