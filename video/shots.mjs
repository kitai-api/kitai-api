import { chromium } from "playwright";
import { mkdirSync } from "node:fs";

const times = [4, 12.5, 36.5, 44, 51.5];
mkdirSync("shots", { recursive: true });

const browser = await chromium.launch({
  args: ["--force-color-profile=srgb", "--font-render-hinting=none"],
});
const context = await browser.newContext({
  viewport: { width: 1920, height: 1080 },
  deviceScaleFactor: 1,
  colorScheme: "dark",
});
const page = await context.newPage();
await page.goto(new URL("index.html", import.meta.url).href);

let last = 0;
for (const t of times) {
  await page.waitForTimeout((t - last) * 1000);
  last = t;
  await page.screenshot({ path: `shots/t${t}.png` });
}

await browser.close();
console.log("shots done");
