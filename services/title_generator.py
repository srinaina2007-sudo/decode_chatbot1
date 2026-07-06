# services/title_generator.py

def generate_title(text):
    """
    Generates a simple chat title from user input.
    (Lightweight version - no API required)
    """

    if not text:
        return "New Chat"

    # Clean text
    text = text.strip()

    # Split into words
    words = text.split()

    # If very short input
    if len(words) <= 6:
        return text

    # Create short title (first 6 words)
    title = " ".join(words[:6])

    return title + "..."