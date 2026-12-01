// The Learn tab, fresh and with some lessons done, desktop and phone (local-only build on :3101).
import puppeteer from "puppeteer-core";
import { mkdirSync, readFileSync } from "node:fs";
const out = process.argv[2] ?? "/tmp/learn";
mkdirSync(out, { recursive: true });
const bank = JSON.parse(readFileSync("web/data/bank.json", "utf8"));
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
const done = {};
for (const l of bank.lessons.slice(0, 9)) done[l.id] = { doneAt: Date.now() - 86_400_000, facts: l.facts };
done[bank.lessons[9].id] = { step: 3, facts: [] };
const b = await puppeteer.launch({ executablePath: "/usr/bin/google-chrome", args: ["--no-sandbox"], headless: "new" });
for (const [w, tag] of [[1280, "desktop"], [390, "phone"]]) {
  for (const [name, lessons] of [["fresh", {}], ["progress", done]]) {
    const p = await b.newPage();
    await p.setViewport({ width: w, height: w < 600 ? 844 : 900 });
    await p.goto("http://localhost:3101/app", { waitUntil: "networkidle0" });
    await p.evaluate((l) => {
      localStorage.clear();
      localStorage.setItem("readyline.settings.v1", JSON.stringify({ onboardedAt: 1, baselineSkipped: true, lessons: l }));
    }, lessons);
    await p.reload({ waitUntil: "networkidle0" });
    await sleep(300);
    await p.evaluate(() => [...document.querySelectorAll("button")].find((x) => x.textContent.trim() === "Learn").click());
    await sleep(400);
    await p.screenshot({ path: `${out}/learn-${name}-${tag}.png`, fullPage: true });
    if (process.argv[3] === "fold") await p.screenshot({ path: `${out}/learn-${name}-${tag}-fold.png` });
    await p.close();
  }
}
await b.close();
