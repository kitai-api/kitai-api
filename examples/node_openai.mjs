// One request through the OpenAI SDK.
// Install: npm install openai
// Run after injecting KITAI_API_KEY: node node_openai.mjs

import OpenAI from "openai";

const key = process.env.KITAI_API_KEY?.trim();
if (!key || key === "sk-kitai-your-key") {
  console.error("Set KITAI_API_KEY to a real key from https://app.kitai-api.ru");
  process.exit(1);
}

const client = new OpenAI({
  baseURL: "https://api.kitai-api.ru/v1",
  apiKey: key,
});

const answer = await client.chat.completions.create({
  model: process.env.KITAI_MODEL || "deepseek-v4-flash",
  messages: [{ role: "user", content: "Hello" }],
});

console.log(answer.choices[0].message.content);
console.log("tokens:", answer.usage.prompt_tokens, "in /", answer.usage.completion_tokens, "out");
