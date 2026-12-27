// "Question of the day" social posts (1080x1350) in the site's look.
//   node scripts/render-qotd.mjs [outDir]
import puppeteer from "puppeteer-core";
import { mkdirSync, readFileSync, writeFileSync } from "node:fs";
const root = new URL("..", import.meta.url).pathname;
const out = process.argv[2] ?? "/tmp/qotd";
mkdirSync(out, { recursive: true });
const nm = `${root}node_modules/`;
const logo = readFileSync(`${root}web/public/brand/readyline-logo.svg`, "utf8");
const bank = JSON.parse(readFileSync(`${root}web/data/bank.json`, "utf8"));
// Wording on the graphic: the bank's stem, lightly shortened where marked; options and order are the bank's.
const POSTS = [
  ["II2-82a", "Mark named his former wife as irrevocable beneficiary. To name someone else, he needs:"],
  ["I4-22a", null],
  ["V3-28a", null],
  ["II2-84a", "The insured named no contingent beneficiary, and his only beneficiary died before him. The death benefit goes to:"],
  ["V3-19a", "Within how many days must a New Jersey licensee tell the commissioner about a change of address?"],
  ["III2-53a", "A private pilot is offered coverage with an extra premium for the added risk. His policy is:"],
];
const css = `
@font-face { font-family: Archivo; src: url(file://${nm}@fontsource-variable/archivo/files/archivo-latin-wdth-normal.woff2) format("woff2"); font-weight: 100 900; font-stretch: 62% 125%; }
@font-face { font-family: Atkinson; src: url(file://${nm}@fontsource/atkinson-hyperlegible/files/atkinson-hyperlegible-latin-400-normal.woff2) format("woff2"); font-weight: 400; }
@font-face { font-family: Atkinson; src: url(file://${nm}@fontsource/atkinson-hyperlegible/files/atkinson-hyperlegible-latin-700-normal.woff2) format("woff2"); font-weight: 700; }
* { box-sizing: border-box; margin: 0; }
body { width: 1080px; height: 1350px; overflow: hidden; background: #F5F8F3; color: #12402C; font-family: Atkinson; }
.wrap { height: 100%; padding: 80px 84px 72px; display: flex; flex-direction: column; }
.top { display: flex; justify-content: space-between; align-items: center; }
.logo svg { width: 250px; height: auto; display: block; }
.tag { font: 700 26px Atkinson; color: #48624F; }
.q { margin-top: 80px; font: 800 var(--qs)/1.0 Archivo; font-stretch: 68%; letter-spacing: -0.005em; }
.opts { margin-top: 64px; display: grid; gap: 22px; }
.opt { display: flex; align-items: center; gap: 24px; background: #fff; border: 1.5px solid #BED0C1; border-radius: 16px; padding: 28px 32px; font-size: 42px; line-height: 1.25; }
.opt b { flex: none; width: 64px; height: 64px; border-radius: 50%; border: 3px solid #262B28; display: grid; place-items: center; font: 800 26px Archivo; font-stretch: 85%; color: #262B28; }
.foot { margin-top: auto; display: flex; justify-content: space-between; align-items: end; font-size: 28px; color: #2E5A44; }
.foot strong { font: 800 34px Archivo; font-stretch: 75%; color: #12402C; }
`;
const b = await puppeteer.launch({ executablePath: "/usr/bin/google-chrome", args: ["--no-sandbox", "--allow-file-access-from-files"], headless: "new" });
const p = await b.newPage();
await p.setViewport({ width: 1080, height: 1350 });
let n = 0;
for (const [id, stemOverride] of POSTS) {
  n++;
  const it = bank.items.find((x) => x.id === id);
  const stem = stemOverride ?? it.stem;
  const qs = stem.length > 100 ? 74 : stem.length > 85 ? 82 : stem.length > 70 ? 92 : 104;
  const html = `<!doctype html><html><head><meta charset="utf-8"><style>${css}</style></head><body style="--qs:${qs}px"><div class="wrap">
    <div class="top"><div class="logo">${logo}</div><div class="tag">NJ Life exam question of the day</div></div>
    <div class="q">${stem}</div>
    <div class="opts">${it.options.map((o, i) => `<div class="opt"><b>${"ABCD"[i]}</b><span>${o}</span></div>`).join("")}</div>
    <div class="foot"><span>Comment your answer. We post it tomorrow.</span><strong>readylineprep.com</strong></div>
  </div></body></html>`;
  writeFileSync("/tmp/qotd-page.html", html);
  await p.goto("file:///tmp/qotd-page.html", { waitUntil: "load" });
  await p.evaluateHandle("document.fonts.ready");
  const over = await p.evaluate(() => document.querySelector(".wrap").scrollHeight - 1350);
  await p.screenshot({ path: `${out}/readyline-qotd-${n}.png` });
  console.log(n, id, over > 0 ? `OVERFLOW ${over}` : "ok");
}
await b.close();
