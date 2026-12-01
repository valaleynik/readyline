/** The free 10-question sample quiz: picked from the live bank at build time, spread across the exam's sections. */
import data from "../data/bank.json";

interface Item { id: string; topic: string; b: number; stem: string; options: string[]; answer: number; explanation: string; factId: string }
interface Section { code: string; name: string; items: number; topics: { code: string; name: string }[] }
interface Bank { blueprint: { scoredItems: number; passPercent: number; sections: Section[] }; items: Item[]; facts: Record<string, { citation: string }> }
const bank = data as unknown as Bank;

export interface QuizQuestion {
  id: string;
  section: string;
  sectionName: string;
  stem: string;
  options: string[];
  answer: number;
  explanation: string;
  citation: string;
}

export const QUIZ_SIZE = 10;

/** Seats per section in proportion to the real exam (largest remainder), at least one each. */
function seats(sections: Section[], size: number): Map<string, number> {
  const total = sections.reduce((n, s) => n + s.items, 0);
  const raw = sections.map((s) => ({ code: s.code, exact: (s.items / total) * size }));
  const out = new Map(raw.map((r) => [r.code, Math.max(1, Math.floor(r.exact))]));
  let left = size - [...out.values()].reduce((a, b) => a + b, 0);
  // Leftover seats go to the sections furthest below their exact share.
  for (const r of [...raw].sort((a, b) => b.exact - out.get(b.code)! - (a.exact - out.get(a.code)!))) {
    if (left <= 0) break;
    out.set(r.code, out.get(r.code)! + 1);
    left--;
  }
  return out;
}

/** Medium-difficulty items first, one per topic, so the sample feels like the real exam rather than the hardest corners. */
export function sampleQuiz(): QuizQuestion[] {
  const sections = bank.blueprint.sections;
  const plan = seats(sections, QUIZ_SIZE);
  const out: QuizQuestion[] = [];
  for (const s of sections) {
    const topicCodes = new Set(s.topics.map((t) => t.code));
    const pool = bank.items
      .filter((i) => topicCodes.has(i.topic))
      .sort((a, b) => Math.abs(a.b) - Math.abs(b.b) || (a.id < b.id ? -1 : 1));
    const usedTopics = new Set<string>();
    const usedFacts = new Set<string>();
    for (const it of pool) {
      if (out.filter((q) => q.section === s.code).length >= plan.get(s.code)!) break;
      if (usedTopics.has(it.topic) || usedFacts.has(it.factId)) continue;
      usedTopics.add(it.topic);
      usedFacts.add(it.factId);
      out.push({
        id: it.id,
        section: s.code,
        sectionName: s.name,
        stem: it.stem,
        options: it.options,
        answer: it.answer,
        explanation: it.explanation,
        citation: bank.facts[it.factId]?.citation ?? "",
      });
    }
  }
  if (out.length !== QUIZ_SIZE) throw new Error(`sample quiz has ${out.length} questions, expected ${QUIZ_SIZE}`);
  return out;
}

export const quizPassPercent = bank.blueprint.passPercent;
export const quizScoredItems = bank.blueprint.scoredItems;
