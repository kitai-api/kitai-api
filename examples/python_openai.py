"""One request through the OpenAI SDK.

Install: pip install openai
Run after injecting KITAI_API_KEY: python python_openai.py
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

answer = client.chat.completions.create(
    model=os.environ.get("KITAI_MODEL", "deepseek-v4-flash"),
    messages=[
        {"role": "system", "content": "Answer briefly."},
        {"role": "user", "content": "Compare two delivery tariffs."},
    ],
    temperature=0.3,
    max_tokens=800,
)

print(answer.choices[0].message.content)
print("tokens:", answer.usage.prompt_tokens, "in /", answer.usage.completion_tokens, "out")
