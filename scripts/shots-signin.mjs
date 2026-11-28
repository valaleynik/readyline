import puppeteer from "puppeteer-core";
const b = await puppeteer.launch({ executablePath: "/usr/bin/google-chrome", args: ["--no-sandbox"], headless: "new" });
for (const [w,tag] of [[1280,"desktop"],[390,"phone"]]) {
  const p = await b.newPage(); await p.setViewport({ width: w, height: w<600?844:860 });
  await p.goto("http://localhost:3102/", { waitUntil: "networkidle0" }); await new Promise(r=>setTimeout(r,500));
  await p.screenshot({ path: `/tmp/si/signin-${tag}.png`, fullPage: true });
  const create = await p.$$eval("button", bs => { const x = bs.find(b => /create/i.test(b.textContent)); if (x) { x.click(); return true; } return false; });
  await new Promise(r=>setTimeout(r,300));
  await p.screenshot({ path: `/tmp/si/signup-${tag}.png`, fullPage: true });
  await p.close();
}
await b.close();
