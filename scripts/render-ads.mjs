// Renders the ad artboards (design canvas files in /home/claude/ads/project) to PNGs in web/public/ads/.
import puppeteer from "puppeteer-core";
import { readFileSync, writeFileSync } from "node:fs";
const src = process.argv[2] ?? "/home/claude/ads/project";
const brand = new URL("../web/public/brand/", import.meta.url).pathname;
const blobs = {
  "/_blob/630b9788ac72bf7098c687dd3cae87c7": `file://${brand}readyline-logo.svg`,
  "/_blob/1ede35959d0ba6d962096d3995b9b062": `file://${brand}readyline-logo-dark.svg`,
};
const nm = new URL("../node_modules/", import.meta.url).pathname;
const fonts = `@font-face{font-family:Archivo;src:url(file://${nm}@fontsource-variable/archivo/files/archivo-latin-wdth-normal.woff2) format("woff2");font-weight:100 900;font-stretch:62% 125%}
@font-face{font-family:"Atkinson Hyperlegible";src:url(file://${nm}@fontsource/atkinson-hyperlegible/files/atkinson-hyperlegible-latin-400-normal.woff2) format("woff2");font-weight:400}
@font-face{font-family:"Atkinson Hyperlegible";src:url(file://${nm}@fontsource/atkinson-hyperlegible/files/atkinson-hyperlegible-latin-700-normal.woff2) format("woff2");font-weight:700}`;
const boards = {
  "Main.dc.html": "question-feed", "Ready-feed.dc.html": "ready-feed", "Law-feed.dc.html": "law-feed", "Agency-feed.dc.html": "agency-feed",
  "Question-story.dc.html": "question-story", "Ready-story.dc.html": "ready-story", "Law-story.dc.html": "law-story", "Agency-story.dc.html": "agency-story",
};
const b = await puppeteer.launch({ executablePath: "/usr/bin/google-chrome", args: ["--no-sandbox", "--allow-file-access-from-files"], headless: "new" });
const p = await b.newPage();
for (const [file, name] of Object.entries(boards)) {
  let s = readFileSync(`${src}/${file}`, "utf8");
  const body = s.slice(s.indexOf("<x-dc>") + 6, s.indexOf("</x-dc>")).replace(/<helmet>[\s\S]*?<\/helmet>/, "");
  let html = `<!doctype html><html><head><meta charset="utf-8"><style>body{margin:0}${fonts}</style></head><body>${body}</body></html>`;
  for (const [k, v] of Object.entries(blobs)) html = html.split(k).join(v);
  writeFileSync(`/tmp/ad-${name}.html`, html);
  const h = name.endsWith("story") ? 1920 : 1350;
  await p.setViewport({ width: 1080, height: h, deviceScaleFactor: 1 });
  await p.goto(`file:///tmp/ad-${name}.html`, { waitUntil: "load" });
  await p.evaluateHandle("document.fonts.ready");
  const over = await p.evaluate(() => { const r = document.body.firstElementChild; return r.scrollHeight - r.clientHeight; });
  await p.screenshot({ path: `web/public/ads/${name}.png`, clip: { x: 0, y: 0, width: 1080, height: h } });
  console.log(name, over > 0 ? `OVERFLOW ${over}px` : "ok");
}
await b.close();
