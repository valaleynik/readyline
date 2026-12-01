/**
 * Fictional agents for the sample dashboard on /for-agencies/sample. Built relative to "now"
 * so dates always look current. Nothing here comes from a real account.
 */
import type { Blueprint } from "../../src/engine/types";
import type { LearnerSummary } from "../../src/agency/summary";
import type { AgencyView } from "./agency";

const DAY = 86_400_000;

interface Spec {
  email: string;
  joined: number; // days ago
  exam?: number; // days from now
  target?: number;
  plan: LearnerSummary["planStatus"];
  seen: number; // share of material
  idle: number | null; // days since last answer
  pace: number; // answers on an active day
  chance: number | null;
  /** accuracy by section, in blueprint order */
  acc: number[];
  mocks?: number[]; // scores out of 83
  result?: { daysAgo: number; passed: boolean; score: number };
}

const SPECS: Spec[] = [
  { email: "maria.lopez@example.com", joined: 30, exam: 9, plan: "on_track", seen: 0.71, idle: 0, pace: 45, chance: 0.52, acc: [0.78, 0.55, 0.74, 0.61, 0.66, 0.72], mocks: [51, 55] },
  { email: "james.okafor@example.com", joined: 26, exam: 33, plan: "on_track", seen: 0.94, idle: 0, pace: 60, chance: 0.88, acc: [0.86, 0.79, 0.84, 0.77, 0.82, 0.85], mocks: [63, 68] },
  { email: "priya.shah@example.com", joined: 21, exam: 24, plan: "behind", seen: 0.38, idle: 1, pace: 18, chance: null, acc: [0.72, 0.58, 0.69, 0.6, 0.64, 0] },
  { email: "tom.brennan@example.com", joined: 24, target: 20, plan: "no_date", seen: 0.29, idle: 11, pace: 25, chance: null, acc: [0.68, 0.52, 0.7, 0, 0.59, 0] },
  { email: "aisha.williams@example.com", joined: 40, plan: "past", seen: 1, idle: 3, pace: 40, chance: 0.84, acc: [0.88, 0.81, 0.86, 0.8, 0.83, 0.87], mocks: [66, 70], result: { daysAgo: 3, passed: true, score: 74 } },
  { email: "kevin.nguyen@example.com", joined: 5, target: 45, plan: "no_date", seen: 0, idle: null, pace: 0, chance: null, acc: [0, 0, 0, 0, 0, 0] },
  { email: "dana.russo@example.com", joined: 35, plan: "past", seen: 0.83, idle: 6, pace: 30, chance: 0.63, acc: [0.7, 0.57, 0.71, 0.58, 0.6, 0.66], mocks: [54], result: { daysAgo: 6, passed: false, score: 55 } },
  { email: "luis.martinez@example.com", joined: 16, exam: 41, plan: "on_track", seen: 0.55, idle: 0, pace: 35, chance: 0.71, acc: [0.8, 0.63, 0.77, 0.66, 0.7, 0.74], mocks: [58] },
];

export function sampleAgency(bp: Blueprint, factsTotal: number, now = Date.now()): AgencyView {
  const today = new Date(now);
  today.setHours(12, 0, 0, 0);
  const t0 = today.getTime();
  const learners: LearnerSummary[] = SPECS.map((s, i) => {
    const daily = Array.from({ length: 14 }, (_, d) => {
      const back = 13 - d;
      if (s.idle === null || back < s.idle || back > s.joined) return 0;
      // a believable week: a day or two off, lighter weekends
      const off = (back * 7 + i * 3) % 5 === 0;
      return off ? 0 : Math.round(s.pace * (0.6 + (((back + i) * 37) % 9) / 10));
    });
    const week = daily.slice(-7).reduce((a, b) => a + b, 0);
    const answers = s.idle === null ? 0 : Math.round(s.pace * s.joined * 0.8);
    const sections = bp.sections.map((sec, j) => {
      const answered = s.acc[j] ? Math.round(answers * 0.3 * (sec.items / bp.scoredItems)) + 12 : 0;
      return { code: sec.code, answered, correct: Math.round(answered * (s.acc[j] ?? 0)) };
    });
    const topics = bp.sections.flatMap((sec, j) =>
      sec.topics.map((t, k) => {
        const answered = Math.round((sections[j]!.answered / sec.topics.length) * (1 + ((k % 3) - 1) * 0.2));
        const skew = ((k * 13 + i * 7) % 11) / 100 - 0.05;
        return { code: t.code, answered, correct: Math.round(answered * Math.max(0, Math.min(1, (s.acc[j] ?? 0) + skew))) };
      }),
    ).filter((t) => t.answered > 0);
    return {
      userId: `sample-${i}`,
      email: s.email,
      joinedAt: new Date(t0 - s.joined * DAY).toISOString(),
      examAt: s.exam !== undefined ? t0 + s.exam * DAY : s.result ? t0 - s.result.daysAgo * DAY : null,
      daysLeft: s.exam ?? (s.result ? -s.result.daysAgo : null),
      planStatus: s.plan,
      factsSeen: Math.round(s.seen * factsTotal),
      factsTotal,
      answers,
      answersThisWeek: week,
      lastActive: s.idle === null ? null : t0 - s.idle * DAY,
      passChance: s.chance,
      passChanceNeed: s.chance === null ? 120 : null,
      mocks: (s.mocks ?? []).map((score, k, all) => ({ at: t0 - (all.length - k) * 5 * DAY, score, total: bp.scoredItems })),
      result: s.result ? { takenAt: t0 - s.result.daysAgo * DAY, passed: s.result.passed, score: s.result.score } : null,
      targetAt: s.target !== undefined ? t0 + s.target * DAY : null,
      sections,
      topics,
      daily,
    };
  });
  return { id: "sample", name: "Garden State Insurance Group", seats: 10, joinCode: "RDY-SAMP-LE22", learners };
}
