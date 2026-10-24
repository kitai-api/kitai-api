import { chromium } from "playwright";
import { mkdirSync } from "node:fs";

const DURATION_S = 61.5;

mkdirSync("out", { recursive: true });

const browser = await chromium.launch({
  args: ["--force-color-profile=srgb", "--font-render-hinting=none"],
});

const context = await browser.newContext({
  viewport: { width: 1920, height: 1080 },
  deviceScaleFactor: 1,
  colorScheme: "dark",
  recordVideo: { dir: "out", size: { width: 1920, height: 1080 } },
});

const page = await context.newPage();
await page.goto(new URL("index.html", import.meta.url).href);
await page.waitForTimeout(DURATION_S * 1000);

await context.close();
await browser.close();
