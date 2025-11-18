def detect_language(text):
    hinglish_keywords = ["hai", "kya", "ka", "ki", "hota", "karna", "milta", "kyu", "nahi"]
    words = text.lower().split()
    score = sum(1 for w in words if w in hinglish_keywords)
    return "hinglish" if score >= 2 else "english"
