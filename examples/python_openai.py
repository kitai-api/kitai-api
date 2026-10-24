"""One request through the OpenAI SDK.

Install: pip install openai
Run:     KITAI_API_KEY=sk-kitai-... python python_openai.py
"""

import os

from openai import OpenAI

client = OpenAI(
    base_url="https://api.kitai-api.ru/v1",
    api_key=os.environ["KITAI_API_KEY"],
)

answer = client.chat.completions.create(
    model="deepseek-v4-flash",
    messages=[
        {"role": "system", "content": "Answer briefly."},
        {"role": "user", "content": "Compare two delivery tariffs."},
    ],
    temperature=0.3,
    max_tokens=800,
)

print(answer.choices[0].message.content)
print("tokens:", answer.usage.prompt_tokens, "in /", answer.usage.completion_tokens, "out")
