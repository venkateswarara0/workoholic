def classify_app(window_title):
    title = (window_title or "").lower()

    productive_keywords = [
        "leetcode", "geeksforgeeks", "github", "chatgpt", "canva",
        "notion", "docs", "sheets", "shopify", "capcut", "figma",
        "replit", "codepen", "upwork", "fiverr", "linkedin"
    ]

    distracting_keywords = [
        "instagram", "facebook", "youtube", "netflix", "whatsapp",
        "telegram", "twitter", "x.com"
    ]

    for word in productive_keywords:
        if word in title:
            return "productive"

    for word in distracting_keywords:
        if word in title:
            return "distracting"

    return "neutral"