import puppeteer from "puppeteer-core";
const pages = process.argv.slice(2).length ? process.argv.slice(2) : ["/", "/nj-life-exam", "/for-agencies", "/quiz", "/study-toolkit", "/privacy", "/app"];
const b = await puppeteer.launch({ executablePath: "/usr/bin/google-chrome", args: ["--no-sandbox"], headless: "new" });
for (const [w, h, tag] of [[1440, 900, "desk"], [390, 844, "mob"]]) {
  const p = await b.newPage();
  await p.setViewport({ width: w, height: h });
  for (const path of pages) {
    await p.goto(`http://localhost:3101${path}`, { waitUntil: "networkidle0" });
    const name = path === "/" ? "home" : path.slice(1).replace(/\//g, "-");
    await p.screenshot({ path: `/tmp/site-${name}-${tag}.png`, fullPage: true });
  }
}
await b.close();
