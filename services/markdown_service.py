import re


def format_response(text: str):

    if not text:
        return text

    # Convert numbered lists
    text = re.sub(r"(\d+\.)", r"\n\1", text)

    # Convert bullets
    text = re.sub(r"•", "-", text)

    # Add spacing after headings
    text = re.sub(r"(\*\*.*?\*\*)", r"\n\1\n", text)

    # Separate long sentences
    text = text.replace(". ", ".\n\n")

    return text.strip()