"""
Lightweight text cleaner and overlapping chunker for RAG pipelines.
Full interactive browser version: https://www.aiandia.com/en/applications/nettoyeur-chunker-rag-ia/
"""

import re
from typing import List


def clean_text(text: str) -> str:
    """Normalize whitespace, fix mid-sentence line wraps, and preserve paragraph breaks."""
    if not text:
        return ""

    text = text.replace("\r\n", "\n").replace("\r", "\n").replace("\u00a0", " ")
    text = re.sub(r"\n{3,}", "\n\n", text)

    paragraphs = text.split("\n\n")
    cleaned_paragraphs = []
    for para in paragraphs:
        joined = re.sub(r"\s*\n\s*", " ", para).strip()
        joined = re.sub(r"[ \t]{2,}", " ", joined)
        if joined:
            cleaned_paragraphs.append(joined)

    return "\n\n".join(cleaned_paragraphs)


def chunk_text(text: str, chunk_size: int = 1000, overlap: int = 150) -> List[str]:
    """Split text into overlapping character chunks without cutting words when possible."""
    if chunk_size <= 0:
        raise ValueError("chunk_size must be greater than 0")
    if overlap < 0 or overlap >= chunk_size:
        raise ValueError("overlap must be >= 0 and smaller than chunk_size")

    cleaned = clean_text(text)
    if not cleaned:
        return []

    chunks: List[str] = []
    start = 0
    length = len(cleaned)

    while start < length:
        end = min(start + chunk_size, length)

        if end < length:
            last_space = cleaned.rfind(" ", start, end)
            if last_space > start + (chunk_size // 2):
                end = last_space

        chunk = cleaned[start:end].strip()
        if chunk:
            chunks.append(chunk)

        if end >= length:
            break

        start = max(end - overlap, start + 1)

    return chunks


if __name__ == "__main__":
    sample = "First line broken\nacross a PDF page.\n\nSecond paragraph   with   extra spaces."
    print(chunk_text(sample, chunk_size=45, overlap=10))
