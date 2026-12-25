// Renders the raster brand kit in the site's look (Archivo condensed + Atkinson, deep green ink):
// favicon PNGs, link previews (OG), and social profile pictures and covers.
//   node scripts/brand-kit.mjs [socialOutDir]
// Site files are written in place; the social kit goes to socialOutDir (default /tmp/readyline-brand).
import puppeteer from "puppeteer-core";
import { mkdirSync, readFileSync, writeFileSync } from "node:fs";
const root = new URL("..", import.meta.url).pathname;
const out = process.argv[2] ?? "/tmp/readyline-brand";
for (const d of ["profile", "covers", "logos"]) mkdirSync(`${out}/${d}`, { recursive: true });
const nm = `${root}node_modules/`;
const logo = readFileSync(`${root}web/public/brand/readyline-logo.svg`, "utf8");
const logoDark = readFileSync(`${root}web/public/brand/readyline-logo-dark.svg`, "utf8");
const icon = readFileSync(`${root}web/public/brand/readyline-app-icon.svg`, "utf8");
const css = `
@font-face { font-family: Archivo; src: url(file://${nm}@fontsource-variable/archivo/files/archivo-latin-wdth-normal.woff2) format("woff2"); font-weight: 100 900; font-stretch: 62% 125%; }
@font-face { font-family: Atkinson; src: url(file://${nm}@fontsource/atkinson-hyperlegible/files/atkinson-hyperlegible-latin-400-normal.woff2) format("woff2"); font-weight: 400; }
@font-face { font-family: Atkinson; src: url(file://${nm}@fontsource/atkinson-hyperlegible/files/atkinson-hyperlegible-latin-700-normal.woff2) format("woff2"); font-weight: 700; }
* { box-sizing: border-box; margin: 0; }
body { width: var(--w); height: var(--h); overflow: hidden; font-family: Atkinson; color: #12402C; }
.paper { background: #F5F8F3; } .ink { background: #12402C; color: #F5F8F3; }
.h { font: 800 var(--hs)/0.86 Archivo; font-stretch: 64%; letter-spacing: -0.01em; }
.logo svg { width: 100%; height: auto; display: block; }
.url { font: 700 26px Atkinson; }
`;
const pages = [
  // [file, w, h, bodyClass, html]
  [`${root}web/app/apple-icon.png`, 180, 180, "", `<div style="width:180px;height:180px">${icon.replace(/width="512" height="512"/, 'width="180" height="180"')}</div>`],
  [`${root}web/app/opengraph-image.png`, 1200, 630, "paper", `
    <div style="padding:64px 72px;height:100%;display:flex;flex-direction:column">
      <div class="logo" style="width:300px">${logo}</div>
      <div class="h" style="--hs:128px;margin-top:auto">Don’t book the exam<br>on a hunch.</div>
      <div style="display:flex;justify-content:space-between;align-items:end;margin-top:34px;font-size:28px;line-height:1.35">
        <span style="max-width:840px;font-size:26px">Prep for the New Jersey Life Producer exam. Free during the beta.</span><span class="url">readylineprep.com</span></div>
    </div>`],
  [`${root}web/app/quiz/opengraph-image.png`, 1200, 630, "ink", `
    <div style="padding:64px 72px;height:100%;display:flex;flex-direction:column">
      <div class="logo" style="width:300px">${logoDark}</div>
      <div class="h" style="--hs:120px;margin-top:auto">How ready are you<br>for the NJ Life exam?</div>
      <div style="display:flex;justify-content:space-between;align-items:end;margin-top:34px;font-size:30px">
        <span>Free 10-question quiz. No account needed.</span><span class="url">readylineprep.com/quiz</span></div>
    </div>`],
  [`${out}/profile/readyline-profile-1080.png`, 1080, 1080, "", `<div style="width:1080px;height:1080px">${icon.replace(/rx="112"/, 'rx="0"').replace(/width="512" height="512"/, 'width="1080" height="1080"')}</div>`],
  [`${out}/covers/facebook-cover-1640x624.png`, 1640, 624, "ink", `
    <div style="position:absolute;left:330px;right:330px;top:0;bottom:0;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center">
      <div class="h" style="--hs:112px">Don’t book the exam<br>on a hunch.</div>
      <div style="margin-top:22px;font-size:30px;line-height:1.35;color:#CFE3D5">Prep for the New Jersey Life Producer exam &nbsp;|&nbsp; readylineprep.com</div>
    </div>`],
  [`${out}/covers/linkedin-company-cover-1128x191.png`, 1128, 191, "ink", `
    <div style="position:absolute;left:300px;right:60px;top:0;bottom:0;display:flex;flex-direction:column;justify-content:center">
      <div class="h" style="--hs:52px">Don’t book the exam on a hunch.</div>
      <div style="margin-top:8px;font-size:18px;color:#CFE3D5">NJ Life Producer exam prep &nbsp;|&nbsp; readylineprep.com</div></div>`],
  [`${out}/logos/readyline-logo-2000.png`, 2000, 620, "paper", `<div class="logo" style="width:1700px;margin:100px 150px">${logo}</div>`],
  [`${out}/logos/readyline-logo-dark-2000.png`, 2000, 620, "ink", `<div class="logo" style="width:1700px;margin:100px 150px">${logoDark}</div>`],
];
const b = await puppeteer.launch({ executablePath: "/usr/bin/google-chrome", args: ["--no-sandbox", "--allow-file-access-from-files"], headless: "new" });
const p = await b.newPage();
for (const [file, w, h, cls, html] of pages) {
  await p.setViewport({ width: w, height: h, deviceScaleFactor: 1 });
  writeFileSync("/tmp/brand-kit-page.html", `<!doctype html><html><head><meta charset="utf-8"><style>${css}</style></head><body class="${cls}" style="--w:${w}px;--h:${h}px;position:relative">${html}</body></html>`);
  await p.goto("file:///tmp/brand-kit-page.html", { waitUntil: "load" });
  await p.evaluateHandle("document.fonts.ready");
  await p.screenshot({ path: file, clip: { x: 0, y: 0, width: w, height: h } });
  console.log(file.replace(root, ""));
}
await b.close();
