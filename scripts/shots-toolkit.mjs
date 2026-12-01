import puppeteer from "puppeteer-core";
const b = await puppeteer.launch({ executablePath: "/usr/bin/google-chrome", args: ["--no-sandbox"], headless: "new" });
for (const [w, h, tag] of [[1280, 900, "desk"], [390, 844, "mob"]]) {
  const p = await b.newPage();
  await p.setViewport({ width: w, height: h });
  await p.goto("http://localhost:3101/study-toolkit", { waitUntil: "networkidle0" });
  await p.screenshot({ path: `/tmp/kit-${tag}.png`, fullPage: true });
  await p.goto("http://localhost:3101/quiz", { waitUntil: "networkidle0" });
  await p.click(".ws-quiz .ws-btn--go");
  for (let i = 0; i < 10; i++) { await p.waitForSelector(".ws-q__opt"); await (await p.$$(".ws-q__opt"))[0].click(); await p.click(".ws-quiz__nav .ws-btn--go"); }
  await p.waitForSelector(".ws-quiz__gate");
  const gate = await p.$(".ws-quiz__gate");
  await gate.screenshot({ path: `/tmp/gate-${tag}.png` });
}
await b.close();
