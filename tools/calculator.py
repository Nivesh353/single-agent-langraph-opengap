"""
Calculator tool — evaluate a basic math expression.

Ported verbatim from the original LangGraph agent's @tool calculator function.
Runs eval() in a sandboxed environment with no builtins to prevent code injection.
"""

import sys
import json


def calculator(expression: str) -> str:
    """Evaluate a basic math expression. Example: '2 + 2 * 10'"""
    try:
        return str(eval(expression, {"__builtins__": {}}))
    except Exception as e:
        return f"Error: {e}"


if __name__ == "__main__":
    # OpenGAP tool script entrypoint: read JSON from stdin, write JSON to stdout
    payload = json.load(sys.stdin)
    expression = payload.get("expression", "")
    result = calculator(expression)
    print(json.dumps({"result": result}))
