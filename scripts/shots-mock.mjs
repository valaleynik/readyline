// Mock exam screenshots on the local-only build (:3101): a question (with a flag), the review grid, the results.
import puppeteer from "puppeteer-core";
import { mkdirSync } from "node:fs";
const out = process.argv[2] ?? "shots"; mkdirSync(out, { recursive: true });
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
const b = await puppeteer.launch({ executablePath: "/usr/bin/google-chrome", args: ["--no-sandbox"], headless: "new" });
const click = (p, t) => p.evaluate((t) => [...document.querySelectorAll("button")].find((x) => x.textContent.trim().startsWith(t)).click(), t);
for (const [w, tag] of [[1280, "desktop"], [390, "phone"]]) {
  const p = await b.newPage(); await p.setViewport({ width: w, height: w < 600 ? 844 : 900 });
  await p.goto("http://localhost:3101/app", { waitUntil: "networkidle0" });
  await p.evaluate(() => { localStorage.clear(); localStorage.setItem("readyline.settings.v1", JSON.stringify({ onboardedAt: 1, baselineSkipped: true })); });
  await p.reload({ waitUntil: "networkidle0" }); await sleep(300);
  await click(p, "Take a mock exam"); await sleep(300);
  for (let i = 0; i < 40; i++) {
    await p.evaluate((i) => { const o = [...document.querySelectorAll(".rl-option")]; o[i % 4].click(); }, i);
    if (i === 11 || i === 23) await click(p, "Flag for review");
    if (i === 12) { await sleep(150); await p.screenshot({ path: `${out}/mock-question-${tag}.png` }); }
    await click(p, "Next"); await sleep(20);
  }
  await click(p, "All questions"); await sleep(200);
  await p.screenshot({ path: `${out}/mock-review-${tag}.png`, fullPage: true });
  await click(p, "Submit mock exam"); await sleep(500);
  await p.evaluate(() => window.scrollTo(0, 0));
  await p.screenshot({ path: `${out}/mock-results-${tag}.png`, fullPage: true });
  await p.close();
}
await b.close(); console.log("done");
