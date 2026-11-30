// Every step of every lesson, phone width, after answering (shows feedback). Then contact sheets.
import puppeteer from "puppeteer-core";
import { mkdirSync, readFileSync } from "node:fs";
const out = process.argv[2] ?? "/tmp/all"; mkdirSync(out, { recursive: true });
const data = JSON.parse(readFileSync("web/data/bank.json", "utf8"));
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
const b = await puppeteer.launch({ executablePath: "/usr/bin/google-chrome", args: ["--no-sandbox"], headless: "new" });
const problems = [];
const only = process.argv[3]; // optional lesson id prefix, e.g. "VI."
for (const l of data.lessons.filter((x) => !only || x.id.startsWith(only))) {
  const p = await b.newPage(); await p.setViewport({ width: 390, height: 844 });
  p.on("pageerror", (e) => problems.push(`${l.id}: page error ${e.message}`));
  p.on("console", (m) => { if (m.type() === "error") problems.push(`${l.id}: console ${m.text()}`); });
  await p.goto("http://localhost:3101/app", { waitUntil: "networkidle0" });
  await p.evaluate(() => { localStorage.clear(); localStorage.setItem("readyline.settings.v1", JSON.stringify({ onboardedAt: 1, baselineSkipped: true })); });
  await p.reload({ waitUntil: "networkidle0" }); await sleep(250);
  await p.evaluate(() => [...document.querySelectorAll("button")].find((x) => x.textContent.trim() === "Learn").click()); await sleep(250);
  await p.evaluate((t) => [...document.querySelectorAll(".lt-row")].find((x) => x.textContent.includes(t)).click(), l.title); await sleep(300);
  for (let i = 0; ; i++) {
    await p.evaluate(() => document.querySelectorAll(".ls-ch").forEach((g) => g.querySelectorAll("button")[0].click()));
    await p.evaluate(() => { const f = [...document.querySelectorAll("button")].find((x) => x.textContent.startsWith("Why is this wrong")); if (f) f.click(); });
    await sleep(420); await p.evaluate(() => window.scrollTo(0, 0));
    // layout checks: nothing wider than the screen
    const wide = await p.evaluate(() => [...document.querySelectorAll(".ls *")].filter((e) => e.getBoundingClientRect().right > window.innerWidth + 1).map((e) => e.className || e.tagName).slice(0, 3));
    if (wide.length) problems.push(`${l.id} step ${i + 1}: overflows the screen (${wide.join(", ")})`);
    await p.screenshot({ path: `${out}/${l.id}--${String(i + 1).padStart(2, "0")}.png`, fullPage: true });
    const label = await p.evaluate(() => document.querySelector(".ls__next").textContent);
    if (label === "Finish lesson") break;
    if (label === "Answer to continue") { problems.push(`${l.id} step ${i + 1}: stuck`); break; }
    await p.evaluate(() => document.querySelector(".ls__next").click()); await sleep(120);
    if (i > 20) { problems.push(`${l.id}: too many steps`); break; }
  }
  await p.close();
}
await b.close();
console.log(problems.length ? problems.join("\n") : "no problems");
