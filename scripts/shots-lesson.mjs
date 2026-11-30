// Screenshot one lesson's step: node scripts/shots-lesson.mjs <outdir> "<title>" <stepIndex> <name>
import puppeteer from "puppeteer-core";
import { mkdirSync } from "node:fs";
const [out, title, stepIdx, name] = process.argv.slice(2); mkdirSync(out, { recursive: true });
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
const b = await puppeteer.launch({ executablePath: "/usr/bin/google-chrome", args: ["--no-sandbox"], headless: "new" });
for (const [w, tag] of [[1280, "desktop"], [390, "phone"]]) {
  const p = await b.newPage(); await p.setViewport({ width: w, height: w < 600 ? 844 : 900 });
  await p.goto("http://localhost:3101/app", { waitUntil: "networkidle0" });
  await p.evaluate(() => { localStorage.clear(); localStorage.setItem("readyline.settings.v1", JSON.stringify({ onboardedAt: 1, baselineSkipped: true })); });
  await p.reload({ waitUntil: "networkidle0" }); await sleep(300);
  await p.evaluate(() => [...document.querySelectorAll("button")].find((x) => x.textContent.trim() === "Learn").click()); await sleep(300);
  if (name === "learn") { await p.screenshot({ path: `${out}/learn-${tag}.png`, fullPage: true }); await p.close(); continue; }
  await p.evaluate((t) => [...document.querySelectorAll(".lt-row")].find((x) => x.textContent.includes(t)).click(), title); await sleep(300);
  for (let i = 0; i < Number(stepIdx); i++) {
    await p.evaluate(() => document.querySelectorAll(".ls-ch").forEach((g) => g.querySelectorAll("button")[0].click()));
    await p.evaluate(() => document.querySelector(".ls__next").click()); await sleep(120);
  }
  await sleep(500); await p.evaluate(() => window.scrollTo(0, 0));
  await p.screenshot({ path: `${out}/${name}-${tag}.png`, fullPage: true }); await p.close();
}
await b.close();
