def chunk_text(
    text: str,
    chunk_size: int = 1000,
    overlap: int = 200
) -> list[str]:

    if chunk_size <= 0:
        raise ValueError("chunk_size must be positive")

    if overlap < 0 or overlap >= chunk_size:
        raise ValueError("Invalid overlap value")

    chunks = []
    start = 0
    text_length = len(text)

    while start < text_length:

        end = min(start + chunk_size, text_length)

        if end < text_length:

            # Find a natural ending boundary
            boundary = text.rfind("\n", start + chunk_size // 2, end)

            if boundary == -1:
                boundary = text.rfind(" ", start + chunk_size // 2, end)

            if boundary != -1:
                end = boundary

        chunk = text[start:end].strip()

        if chunk:
            chunks.append(chunk)

        if end >= text_length:
            break

        # Calculate the next starting position
        next_start = max(start + 1, end - overlap)

        # Move forward to avoid starting in the middle of a word
        while next_start < end and not text[next_start - 1].isspace():
            next_start += 1

        start = next_start

    return chunks