from groq import Groq
from config import Config

def get_groq_client():
    return Groq(api_key=Config.GROQ_API_KEY)

def ask_groq(prompt):
    try:
        client = get_groq_client()

        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role": "system", "content": "You are a smart productivity and skill coach."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.7
        )

        return response.choices[0].message.content.strip()
    except Exception as e:
        return f"Groq error: {str(e)}"