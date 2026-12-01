/** The free NJ Life Study Toolkit: every number and rule comes from a verified fact in the live bank. */
import data from "../data/bank.json";

interface Bank {
  blueprint: { scoredItems: number; passPercent: number; timeMinutes: number; sections: { code: string; name: string; items: number }[] };
  facts: Record<string, { statement: string; citation: string }>;
}
const bank = data as unknown as Bank;

export interface KeyFact { statement: string; citation: string }
export interface KeyGroup { title: string; facts: KeyFact[] }

/** Key numbers people are tested on, grouped the way they come up on the exam. */
const GROUPS: { title: string; ids: string[] }[] = [
  { title: "Buying and delivering a policy", ids: ["III3-01", "III1-35", "V6-05", "III1-06"] },
  { title: "Keeping a policy in force", ids: ["II2-01", "II2-04", "II2-14", "VI2-01"] },
  { title: "Cash values, loans and nonforfeiture", ids: ["II2-22", "II2-10", "II2-20", "II2-21"] },
  { title: "Claims and lawsuits", ids: ["II2-17", "II2-24"] },
  { title: "Group life", ids: ["VI2-03", "IV2-01"] },
  { title: "Taxes, retirement and Social Security", ids: ["IV3-01", "IV3-02", "IV5-01", "IV5-03"] },
  { title: "Your license", ids: ["V3-07", "V3-16", "V3-19", "V3-25"] },
  { title: "Guaranty association limits", ids: ["V5-04", "V5-05", "V5-06"] },
];

export function keyNumbers(): KeyGroup[] {
  return GROUPS.map((g) => ({
    title: g.title,
    facts: g.ids.map((id) => {
      const f = bank.facts[id];
      if (!f) throw new Error(`toolkit fact ${id} is missing from the live bank`);
      return { statement: f.statement, citation: f.citation };
    }),
  }));
}

/** A 14-day plan: study days per section in proportion to its share of the exam, then review and mock exams. */
export function studyPlan(): { days: string; focus: string }[] {
  const sections = [...bank.blueprint.sections];
  const total = sections.reduce((n, s) => n + s.items, 0);
  const studyDays = 10;
  const raw = sections.map((s) => ({ s, exact: (s.items / total) * studyDays }));
  const days = new Map(raw.map((r) => [r.s.code, Math.max(1, Math.floor(r.exact))]));
  let left = studyDays - [...days.values()].reduce((a, b) => a + b, 0);
  for (const r of [...raw].sort((a, b) => b.exact - days.get(b.s.code)! - (a.exact - days.get(a.s.code)!))) {
    if (left <= 0) break;
    days.set(r.s.code, days.get(r.s.code)! + 1);
    left--;
  }
  const plan: { days: string; focus: string }[] = [];
  let day = 1;
  for (const s of sections) {
    const n = days.get(s.code)!;
    plan.push({ days: n === 1 ? `Day ${day}` : `Days ${day}-${day + n - 1}`, focus: `${s.name} (${s.items} exam questions)` });
    day += n;
  }
  plan.push({ days: `Day ${day}`, focus: "Full mock exam, then review every question you missed" });
  plan.push({ days: `Day ${day + 1}`, focus: "Your two weakest sections from the mock" });
  plan.push({ days: `Day ${day + 2}`, focus: "Second full mock exam" });
  plan.push({ days: `Day ${day + 3}`, focus: "Light review of key numbers. Book the exam only if both mocks cleared the passing line" });
  return plan;
}

export const toolkitBlueprint = bank.blueprint;
