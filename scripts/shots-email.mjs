import puppeteer from "puppeteer-core";
const b = await puppeteer.launch({ executablePath: "/usr/bin/google-chrome", args: ["--no-sandbox"], headless: "new" });
const p = await b.newPage();
for (const [w, tag] of [[390, "mob"], [700, "desk"]]) {
  await p.setViewport({ width: w, height: 900 });
  await p.goto("file:///tmp/email-0.html");
  await p.screenshot({ path: `/tmp/email-${tag}.png`, fullPage: true });
}
await b.close();
