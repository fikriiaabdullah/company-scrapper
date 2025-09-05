def clean_text(text: str) -> str:
    if not text:
        return None
    return text.strip().replace("\n", " ").replace("\r", " ")
