import puppeteer from "puppeteer-core";
const b = await puppeteer.launch({ executablePath: "/usr/bin/google-chrome", args: ["--no-sandbox"], headless: "new" });
for (const [w,h,tag] of [[1440,900,"desk"],[390,844,"mob"]]) {
  const p = await b.newPage(); await p.setViewport({ width: w, height: h });
  await p.goto("http://localhost:3101/", { waitUntil: "networkidle0" });
  await new Promise(r=>setTimeout(r,1800));
  await p.screenshot({ path: `/tmp/hx-fold-${tag}.png` });
  // scroll through so reveals fire, then full page
  const H = await p.evaluate(()=>document.body.scrollHeight);
  for (let y=0;y<H;y+=300){ await p.evaluate(v=>window.scrollTo(0,v),y); await new Promise(r=>setTimeout(r,60)); }
  await new Promise(r=>setTimeout(r,1200));
  await p.evaluate(()=>window.scrollTo(0,0));
  await p.screenshot({ path: `/tmp/hx-full-${tag}.png`, fullPage: true });
  await p.close();
}
await b.close();
