from __future__ import annotations

KEYWORDS = {
    "ai",
    "llm",
    "agent",
    "agents",
    "coding",
    "developer",
    "data",
    "tool",
    "inference",
    "gpu",
    "model",
    "openai",
    "anthropic",
    "deepmind",
    "rag",
    "vector",
}


def keyword_hits(text: str) -> int:
    words = {w.strip(".,:;!?()[]{}\"'`").lower() for w in text.split()}
    return len(words & KEYWORDS)
