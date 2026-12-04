# rag-text-chunker-lite

Lightweight, zero-dependency Python utility to clean raw pasted text (PDF artifacts, broken line wraps, excessive whitespace) and split it into overlapping chunks ready for Retrieval-Augmented Generation (RAG) pipelines and LLM prompts.

> **Prefer a visual, zero-install browser interface?**  
> Try the full interactive version with live token estimation, custom delimiter rules, and instant copy/export on **[AIANDIA RAG Text Cleaner & Chunker](https://www.aiandia.com/en/applications/nettoyeur-chunker-rag-ia/)**.

## Features

- Removes hard line breaks inside paragraphs while preserving real paragraph breaks.
- Normalizes multiple spaces, tabs, and non-breaking spaces.
- Splits text into fixed-size character chunks with configurable overlap.
- Zero external dependencies (standard Python library only).

## Quick Start

    from chunker import clean_text, chunk_text

    raw_text = """
    Retrieval-Augmented Generation (RAG) improves LLM responses
    by grounding outputs in external documents.

    Clean preprocessing prevents broken sentences across chunks.
    """

    cleaned = clean_text(raw_text)
    chunks = chunk_text(cleaned, chunk_size=120, overlap=25)

    for i, chunk in enumerate(chunks, 1):
        print(f"--- Chunk {i} ---")
        print(chunk)

## Full Web Utility & More AI Tools

- **Interactive RAG Cleaner & Chunker:** [https://www.aiandia.com/en/applications/nettoyeur-chunker-rag-ia/](https://www.aiandia.com/en/applications/nettoyeur-chunker-rag-ia/)
- **AIANDIA Web Utilities & Research:** [https://www.aiandia.com/en/](https://www.aiandia.com/en/)

## License

MIT License — This standalone CLI/library snippet is open-source. The full web application and user interface remain proprietary to AIANDIA.
