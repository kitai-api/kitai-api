"""Streaming response.

Install: pip install openai
Run after injecting KITAI_API_KEY: python python_stream.py
"""

import os

from openai import OpenAI

key = os.environ.get("KITAI_API_KEY", "").strip()
if not key or key == "sk-kitai-your-key":
    raise SystemExit("Set KITAI_API_KEY to a real key from https://app.kitai-api.ru")

client = OpenAI(
    base_url="https://api.kitai-api.ru/v1",
    api_key=key,
)

stream = client.chat.completions.create(
    model=os.environ.get("KITAI_MODEL", "deepseek-v4-flash"),
    messages=[{"role": "user", "content": "A short launch plan."}],
    stream=True,
)

for chunk in stream:
    delta = chunk.choices[0].delta.content
    if delta:
        print(delta, end="", flush=True)

print()
