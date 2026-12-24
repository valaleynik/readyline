/** Numbers and samples for the public website, read from the same bank the app uses so they never drift. */
import data from "../data/bank.json";
import type { SampleQuestion } from "../components/marketing/HeroQuestion";

interface BankShape {
  blueprint: { scoredItems: number; passPercent: number; timeMinutes: number;
    sections: { code: string; name: string; items: number; topics: { code: string; name: string }[] }[] };
  items: { id: string; stem: string; options: string[]; answer: number; explanation: string; factId: string }[];
  facts: Record<string, { citation: string; quote: string }>;
  lessons: unknown[];
}
const bank = data as unknown as BankShape;

export const SITE_URL = "https://www.readylineprep.com";
export const counts = {
  lessons: bank.lessons.length,
  questions: bank.items.length,
  facts: new Set(bank.items.map((i) => i.factId)).size,
  sources: new Set(Object.values(bank.facts).map((f) => f.citation)).size,
};
export const blueprint = bank.blueprint;

const SAMPLE_LAW =
  "Where the insured and the beneficiary in a policy of life or accident insurance have died and there is no sufficient evidence that they have died otherwise than simultaneously, the proceeds of the policy shall be distributed as if the insured had survived the beneficiary.";

export function sampleQuestion(): SampleQuestion {
  const item = bank.items.find((i) => i.id === "II2-85a");
  if (!item) throw new Error("sample question II2-85a is missing from the bank");
  const fact = bank.facts[item.factId];
  return {
    stem: item.stem,
    options: item.options,
    answer: item.answer,
    explanation: item.explanation,
    citation: fact.citation,
    title: "Uniform Simultaneous Death Law",
    lawText: SAMPLE_LAW.replace(fact.quote, `[[${fact.quote}]]`),
  };
}

/** Inbox for privacy, deletion and support requests. Needs inbound forwarding set up on the domain. */
export const CONTACT_EMAIL = "support@readylineprep.com";
export const LEGAL_UPDATED = "December 1, 2026";

/** A fact's verbatim quote and citation, straight from the bank, for showing a real line of law on the site. */
export function lawQuote(factId: string): { quote: string; citation: string } {
  const fact = bank.facts[factId];
  if (!fact) throw new Error(`fact ${factId} is missing from the bank`);
  return { quote: fact.quote, citation: fact.citation };
}

/** Exam topic names in blueprint order, for the moving topic band. */
export const topicNames: string[] = bank.blueprint.sections.flatMap((s) => s.topics.map((t) => t.name));
