import puppeteer from "puppeteer-core";
const b = await puppeteer.launch({ executablePath: "/usr/bin/google-chrome", args: ["--no-sandbox"], headless: "new" });
for (const [w, h, tag] of [[1280, 900, "desk"], [390, 844, "mob"]]) {
  const p = await b.newPage();
  await p.setViewport({ width: w, height: h, deviceScaleFactor: 1 });
  await p.goto("http://localhost:3101/quiz?utm_source=facebook&utm_medium=paid", { waitUntil: "networkidle0" });
  await p.screenshot({ path: `/tmp/quiz-intro-${tag}.png` });
  await p.click(".ws-quiz .ws-btn--go");
  for (let i = 0; i < 10; i++) {
    await p.waitForSelector(".ws-q__opt");
    const opts = await p.$$(".ws-q__opt");
    await opts[i % opts.length].click();
    if (i === 2) await p.screenshot({ path: `/tmp/quiz-q-${tag}.png` });
    await p.click(".ws-quiz__nav .ws-btn--go");
  }
  await p.waitForSelector(".ws-quiz__gate");
  await p.screenshot({ path: `/tmp/quiz-result-${tag}.png`, fullPage: true });
  const src = await p.evaluate(() => localStorage.getItem("readyline.source.v1"));
  console.log(tag, src);
}
await b.close();
