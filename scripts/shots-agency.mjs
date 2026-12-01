import puppeteer from "puppeteer-core";
const b = await puppeteer.launch({ executablePath: "/usr/bin/google-chrome", args: ["--no-sandbox"], headless: "new" });
const p = await b.newPage();
for (const [tag, w] of [["desk", 1440], ["mob", 390]]) {
  await p.setViewport({ width: w, height: 900 });
  await p.goto("http://localhost:3101/for-agencies/sample", { waitUntil: "networkidle0" });
  await p.waitForSelector(".ag-table");
  await p.screenshot({ path: `/tmp/ag-${tag}.png`, fullPage: true });
  const rows = await p.$$(".ag-who");
  await rows[0].click();
  await new Promise((r) => setTimeout(r, 200));
  const d = await p.$(".ag-detail");
  await d.screenshot({ path: `/tmp/ag-detail-${tag}.png` });
}
await b.close();
