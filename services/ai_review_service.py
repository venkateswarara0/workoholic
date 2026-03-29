from services.groq_service import ask_groq

def generate_ai_review(title, domain, description):
    prompt = f"""
    Review this submitted work.

    Title: {title}
    Domain: {domain}
    Description: {description}

    Give:
    1. A score out of 10
    2. Short feedback
    3. 3 improvement suggestions

    Keep it clear and practical.
    """

    return ask_groq(prompt)