// One request through the OpenAI SDK.
// Install: npm install openai
// Run:     KITAI_API_KEY=sk-kitai-... node node_openai.mjs

import OpenAI from "openai";

const client = new OpenAI({
  baseURL: "https://api.kitai-api.ru/v1",
  apiKey: process.env.KITAI_API_KEY,
});

const answer = await client.chat.completions.create({
  model: "deepseek-v4-flash",
  messages: [{ role: "user", content: "Hello" }],
});

console.log(answer.choices[0].message.content);
console.log("tokens:", answer.usage.prompt_tokens, "in /", answer.usage.completion_tokens, "out");
