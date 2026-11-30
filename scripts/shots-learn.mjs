// Learn tab and lesson screenshots on the local-only build (:3101).
import puppeteer from "puppeteer-core";
import { mkdirSync } from "node:fs";
const out = process.argv[2] ?? "shots"; mkdirSync(out, { recursive: true });
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
const b = await puppeteer.launch({ executablePath: "/usr/bin/google-chrome", args: ["--no-sandbox"], headless: "new" });
const click = (p, t) => p.evaluate((t) => [...document.querySelectorAll("button")].find((x) => x.textContent.trim().startsWith(t)).click(), t);
const nextStep = (p) => p.evaluate(() => document.querySelector(".ls__next").click());
const answerAll = (p) => p.evaluate(() => document.querySelectorAll(".ls-ch").forEach((g) => g.querySelectorAll("button")[0].click()));
for (const [w, tag] of [[1280, "desktop"], [390, "phone"]]) {
  const p = await b.newPage(); await p.setViewport({ width: w, height: w < 600 ? 844 : 900 });
  await p.goto("http://localhost:3101/app", { waitUntil: "networkidle0" });
  await p.evaluate(() => { localStorage.clear(); localStorage.setItem("readyline.settings.v1", JSON.stringify({ onboardedAt: 1, baselineSkipped: true })); });
  await p.reload({ waitUntil: "networkidle0" }); await sleep(300);
  await click(p, "Learn"); await sleep(300);
  await p.screenshot({ path: `${out}/learn-${tag}.png`, fullPage: true });
  await click(p, "Start lesson"); await sleep(400);
  const shots = { 0: "hook", 1: "chat", 3: "predict", 4: "tryit", 5: "traps", 7: "numbers", 8: "quiz", 11: "wrapup" };
  for (let i = 0; i < 12; i++) {
    if (i === 1 || i === 3 || i === 8) await answerAll(p);
    if (i === 5) await click(p, "Why is this wrong");
    await sleep(450);
    if (shots[i]) { await p.evaluate(() => window.scrollTo(0, 0)); await p.screenshot({ path: `${out}/lesson-${shots[i]}-${tag}.png`, fullPage: true }); }
    if (![1, 3, 8].includes(i)) await answerAll(p);
    await nextStep(p); await sleep(150);
  }
  await sleep(300);
  await p.screenshot({ path: `${out}/learn-after-${tag}.png`, fullPage: true });
  await click(p, "Today"); await sleep(300);
  await p.screenshot({ path: `${out}/home-after-${tag}.png`, fullPage: true });
  await p.close();
}
await b.close(); console.log("done");
