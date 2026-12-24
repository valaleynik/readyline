// The study app's main screens, desktop and phone (local-only build on :3101).
// Usage: node scripts/shots-app.mjs [outDir]
import puppeteer from "puppeteer-core";
import { mkdirSync, readFileSync } from "node:fs";
const out = process.argv[2] ?? "/tmp/app";
mkdirSync(out, { recursive: true });
const bank = JSON.parse(readFileSync("web/data/bank.json", "utf8"));
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
const done = {};
for (const l of bank.lessons.slice(0, 9)) done[l.id] = { doneAt: Date.now() - 86_400_000, facts: l.facts };
const click = (p, t) => p.evaluate((t) => [...document.querySelectorAll("button")].find((x) => x.textContent.trim().startsWith(t))?.click(), t);
const b = await puppeteer.launch({ executablePath: "/usr/bin/google-chrome", args: ["--no-sandbox"], headless: "new" });
for (const [w, tag] of [[1280, "desk"], [390, "mob"]]) {
  const p = await b.newPage();
  await p.setViewport({ width: w, height: w < 600 ? 844 : 900 });
  const fresh = async (settings) => {
    await p.goto("http://localhost:3101/app", { waitUntil: "networkidle0" });
    await p.evaluate((s) => { localStorage.clear(); if (s) localStorage.setItem("readyline.settings.v1", JSON.stringify(s)); }, settings);
    await p.reload({ waitUntil: "networkidle0" });
    await sleep(400);
  };
  await fresh(null);
  await p.screenshot({ path: `${out}/onboarding-${tag}.png`, fullPage: true });
  await fresh({ onboardedAt: 1, baselineSkipped: true, lessons: done });
  await p.screenshot({ path: `${out}/today-${tag}.png`, fullPage: true });
  await click(p, "Learn"); await sleep(400);
  await p.screenshot({ path: `${out}/learn-${tag}.png`, fullPage: true });
  await click(p, "Today"); await sleep(300);
  await click(p, "Start today"); await sleep(400);
  await p.screenshot({ path: `${out}/question-${tag}.png`, fullPage: true });
  await p.$$eval("button.rl-option", (els) => els[0]?.click()); await sleep(100);
  await click(p, "I'm sure"); await sleep(500);
  await p.screenshot({ path: `${out}/feedback-${tag}.png`, fullPage: true });
  await p.close();
}
await b.close();
