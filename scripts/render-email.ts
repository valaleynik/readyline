// Writes the lead emails to /tmp/email-<step>.html for a visual check (scripts/shots-email.mjs).
import { readFileSync, writeFileSync } from "node:fs";
import { sampleQuiz } from "../web/lib/quiz";

const bp = JSON.parse(readFileSync("web/data/bank.json", "utf8")).blueprint;
const g = globalThis as Record<string, unknown>;
g.EXAM = { scoredItems: bp.scoredItems, passPercent: bp.passPercent, timeMinutes: bp.timeMinutes, sections: bp.sections.map((s: { code: string; name: string; items: number }) => ({ code: s.code, name: s.name, items: s.items })) };
g.QUIZ = sampleQuiz();
const { compose, render } = await import("../supabase/functions/lead-mail/emails");
const quiz = sampleQuiz();
const answers = quiz.map((q, i) => (i % 3 === 0 ? q.answer : (q.answer + 1) % 4));
const lead = { id: 1, email: "a@example.com", score: 4, total: 10, weak: ["V", "II", "I"], token: "t", step: 0, quiz: quiz.map((q) => q.id), answers };
for (const step of [0, 1, 2, 3]) {
  const { html } = render(compose(lead as never, step), "https://www.readylineprep.com/unsubscribe?u=t", "580 Sayre Dr, Princeton, NJ 08540");
  writeFileSync(`/tmp/email-${step}.html`, html);
}
