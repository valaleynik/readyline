import { beforeAll, describe, expect, it } from "vitest";
import { readFileSync } from "node:fs";
import { sampleQuiz } from "../web/lib/quiz";

beforeAll(() => {
  const bp = JSON.parse(readFileSync("web/data/bank.json", "utf8")).blueprint;
  (globalThis as Record<string, unknown>).EXAM = {
    scoredItems: bp.scoredItems,
    passPercent: bp.passPercent,
    timeMinutes: bp.timeMinutes,
    sections: bp.sections.map((s: { code: string; name: string; items: number }) => ({ code: s.code, name: s.name, items: s.items })),
  };
  (globalThis as Record<string, unknown>).QUIZ = sampleQuiz();
});

const quiz = sampleQuiz();
const answers = quiz.map((q, i) => (i === 0 ? q.answer : (q.answer + 1) % q.options.length));
const lead = { id: 1, email: "a@example.com", score: 1, total: 10, weak: ["V", "II"], token: "00000000-0000-0000-0000-000000000000", step: 0, quiz: quiz.map((q) => q.id), answers };

describe("quiz follow-up emails", () => {
  it("has one email per step, each with a link and no em dashes", async () => {
    const { compose, render, DELAY_DAYS } = await import("../supabase/functions/lead-mail/emails");
    for (let step = 0; step < DELAY_DAYS.length; step++) {
      const e = compose(lead, step);
      expect(e.subject.length).toBeGreaterThan(5);
      expect(e.lines.some((l) => typeof l !== "string")).toBe(true);
      const { html, text } = render(e, "https://x.test/u", "123 Main St, Princeton, NJ 08540");
      for (const s of [e.subject, html, text]) expect(s).not.toContain("—");
      expect(text).toContain("Unsubscribe: https://x.test/u");
      expect(html).toContain("123 Main St");
      expect(text).toContain("utm_campaign=quiz_followup");
    }
  });

  it("names the weak sections and the real pass mark in the first email", async () => {
    const { compose } = await import("../supabase/functions/lead-mail/emails");
    const bp = JSON.parse(readFileSync("web/data/bank.json", "utf8")).blueprint;
    const { render } = await import("../supabase/functions/lead-mail/emails");
    const lines = render(compose(lead, 0), "https://x.test/u", "addr").text;
    expect(lines).toContain(`${bp.passPercent}%`);
    for (const code of lead.weak) expect(lines).toContain(bp.sections.find((s: { code: string }) => s.code === code).name);
  });

  it("escapes HTML in content", async () => {
    const { render } = await import("../supabase/functions/lead-mail/emails");
    const { html } = render({ subject: "x", lines: ["<b>&"] }, "https://x.test/u?a=1&b=2", "<addr>");
    expect(html).toContain("&lt;b&gt;&amp;");
    expect(html).not.toContain("<addr>");
  });

  it("puts every quiz question, the right answer and its source in the first email, with the toolkit link", async () => {
    const { compose, render } = await import("../supabase/functions/lead-mail/emails");
    const { html, text } = render(compose(lead, 0), "https://x.test/u", "1 Main St, Princeton, NJ 08540");
    expect(text).toContain("/study-toolkit");
    for (const q of quiz) {
      expect(text).toContain(q.stem);
      expect(text).toContain(q.options[q.answer]);
      expect(text).toContain(q.citation);
    }
    expect(text).toContain("You got it:");
    expect((text.match(/Correct answer:/g) ?? []).length).toBe(9);
    expect(html).toContain("Your answer review");
  });

  it("a retake gets the answer review again, without promising the follow-up series", async () => {
    const { compose, render } = await import("../supabase/functions/lead-mail/emails");
    const e = compose({ ...lead, step: 4 }, 0, true);
    expect(e.subject).toBe("Your new answer review");
    const { text } = render(e, "https://x/unsub", "1 Main St");
    expect(text).toContain("again");
    expect(text).toContain(quiz[0].stem);
    expect(text).not.toContain("three more short emails");
  });

  it("skips the review for questions no longer in the quiz", async () => {
    const { review } = await import("../supabase/functions/lead-mail/emails");
    expect(review({ ...lead, quiz: ["gone-1", quiz[2]!.id], answers: [0, quiz[2]!.answer] })).toHaveLength(1);
  });
});

describe("built lead-mail function", () => {
  it("bakes in the same quiz the website shows (rebuild with scripts/build-functions.mjs if this fails)", () => {
    const built = readFileSync("supabase/functions/lead-mail/index.ts", "utf8");
    for (const q of sampleQuiz()) expect(built).toContain(`id: "${q.id}"`);
  });
});
