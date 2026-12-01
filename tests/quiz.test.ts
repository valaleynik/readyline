import { describe, expect, it } from "vitest";
import { QUIZ_SIZE, sampleQuiz } from "../web/lib/quiz";
import bank from "../web/data/bank.json";

describe("sample quiz", () => {
  it("has ten distinct questions covering every exam section", () => {
    const q = sampleQuiz();
    expect(q).toHaveLength(QUIZ_SIZE);
    expect(new Set(q.map((x) => x.id)).size).toBe(QUIZ_SIZE);
    const sections = (bank as { blueprint: { sections: { code: string }[] } }).blueprint.sections.map((s) => s.code);
    for (const s of sections) expect(q.some((x) => x.section === s)).toBe(true);
    for (const x of q) {
      expect(x.answer).toBeGreaterThanOrEqual(0);
      expect(x.answer).toBeLessThan(x.options.length);
      expect(x.citation).not.toBe("");
    }
  });
  it("is the same on every build", () => {
    expect(sampleQuiz().map((x) => x.id)).toEqual(sampleQuiz().map((x) => x.id));
  });
});
