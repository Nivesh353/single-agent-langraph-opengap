"""
Word-count tool — count the number of words in a text string.

Ported verbatim from the original LangGraph agent's @tool word_count function.
Uses Python's str.split() which splits on any whitespace and ignores leading/trailing whitespace.
"""

import sys
import json


def word_count(text: str) -> str:
    """Count the number of words in a text string."""
    return str(len(text.split()))


if __name__ == "__main__":
    # OpenGAP tool script entrypoint: read JSON from stdin, write JSON to stdout
    payload = json.load(sys.stdin)
    text = payload.get("text", "")
    result = word_count(text)
    print(json.dumps({"result": result}))
