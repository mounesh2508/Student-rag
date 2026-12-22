import re


def clean_text(text: str) -> str:

    # Remove null characters
    text = text.replace("\x00", "")

    # Normalize line endings
    text = text.replace("\r\n", "\n")
    text = text.replace("\r", "\n")

    # Remove trailing spaces from each line
    text = re.sub(r"[ \t]+\n", "\n", text)

    # Replace three or more consecutive newlines with two
    text = re.sub(r"\n{3,}", "\n\n", text)

    # Remove unnecessary spaces at the beginning and end
    text = text.strip()

    return text