import { describe, expect, it } from "vitest";
import { cpSync, mkdtempSync, readFileSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";
import { numbersIn, validateLessons } from "../src/learn/validate";

const ROOT = join(__dirname, "../content");
const LESSON = "exams/nj-life/lessons/II.2-01-grace-period.json";

/** copy the content folder, apply a change to the grace period lesson, and validate the copy */
function withChange(change: (l: any) => void) {
  const dir = mkdtempSync(join(tmpdir(), "lessons-"));
  cpSync(ROOT, dir, { recursive: true });
  const p = join(dir, LESSON);
  const l = JSON.parse(readFileSync(p, "utf8"));
  change(l);
  writeFileSync(p, JSON.stringify(l));
  return validateLessons(dir).findings.filter((f) => f.level === "error").map((f) => f.message);
}

describe("lesson template checks", () => {
  it("the real lessons pass", () => {
    const r = validateLessons(ROOT);
    expect(r.lessons).toBeGreaterThan(0);
    expect(r.findings.filter((f) => f.level === "error")).toEqual([]);
  });

  it("reads numbers the way prose writes them", () => {
    expect(numbersIn("$1,800 at 6% for 30 days, 3 years")).toEqual(["1800", "6", "30", "3"]);
  });

  it("a mistyped rule number fails", () => {
    expect(withChange((l) => (l.blocks[2].big = "29 days"))).toContain("number 29 is not in the lesson's facts or story numbers");
  });

  it("a trap that points at the correct answer fails", () => {
    expect(withChange((l) => (l.blocks[5].traps[0].option = 0)).join()).toMatch(/is the correct answer/);
  });

  it("a block using a fact outside the lesson fails", () => {
    expect(withChange((l) => (l.blocks[2].facts = ["II2-04"])).join()).toMatch(/not in the lesson's facts/);
  });

  it("a check question from another topic fails", () => {
    expect(withChange((l) => (l.blocks.find((b: { type: string }) => b.type === "check").item = "V4-07a")).join()).toMatch(/not in the lesson/);
  });

  it("a fact nobody teaches fails, and so does a missing wrapup", () => {
    const e = withChange((l) => { l.facts.push("II2-04"); l.blocks.pop(); }).join();
    expect(e).toMatch(/II2-04 is listed but no block/);
    expect(e).toMatch(/must end with a wrapup/);
  });

  it("house style: no em dashes", () => {
    expect(withChange((l) => (l.blocks[0].paragraphs[0] += " — really")).join()).toMatch(/em dash/);
  });

  it("an unknown widget fails", () => {
    expect(withChange((l) => (l.blocks.find((b: { type: string }) => b.type === "tryit").widget = "spinner")).join()).toMatch(/unknown widget/);
  });
});
