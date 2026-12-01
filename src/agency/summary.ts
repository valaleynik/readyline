/**
 * What an agency manager sees about one learner. Computed on the server from the learner's
 * own log with the same engine the learner's app uses, so the two can never disagree.
 * No question-level detail leaves this function.
 */
import { Bank } from "../engine/bank";
import { replay } from "../engine/learner";
import type { AnswerEvent } from "../engine/types";
import type { ExportedBank } from "../content/export";
import { mockResult, type MockSettings } from "../session/mock";
import { passChance } from "../session/passchance";
import { studyPlan, type StudyPlan } from "../session/plan";
import { latestResult, type ExamResult } from "../session/results";

export interface LearnerSummary {
  userId: string;
  email: string | null;
  joinedAt: string;
  examAt: number | null;
  daysLeft: number | null;
  planStatus: StudyPlan["status"];
  factsSeen: number;
  factsTotal: number;
  answers: number;
  /** answers in the last 7 days */
  answersThisWeek: number;
  lastActive: number | null;
  /** shown only when the learner's own app would show it */
  passChance: number | null;
  passChanceNeed: number | null;
  mocks: { at: number; score: number; total: number }[];
  result: { takenAt: number; passed: boolean; score: number | null } | null;
  /** the agency's target exam date for this learner (epoch ms), set by a manager */
  targetAt: number | null;
  /** answers and correct answers per exam section over the last 30 days, in blueprint order */
  sections: { code: string; answered: number; correct: number }[];
  /** the same per topic, topics with answers only; lets the dashboard find team-wide weak spots */
  topics: { code: string; answered: number; correct: number }[];
  /** answers per day for the last 14 days, oldest first, today last */
  daily: number[];
}

/** Accuracy figures cover this window so they describe where the learner is now. */
export const RECENT_DAYS = 30;
export const DAILY_DAYS = 14;

const WEEK = 7 * 86_400_000;

export function learnerSummary(
  data: ExportedBank,
  bank: Bank,
  m: { userId: string; email: string | null; joinedAt: string; targetAt?: number | null },
  events: AnswerEvent[],
  settings: MockSettings,
  results: ExamResult[],
  now: number,
): LearnerSummary {
  const state = replay(events, bank);
  const plan = studyPlan(state, bank, settings, now);
  const pc = passChance(events, bank, now, settings.examAt);
  const key = new Map(data.items.map((i) => [i.key, i.answer]));
  const last = latestResult(results);

  const since = now - RECENT_DAYS * 86_400_000;
  const bySection = new Map(bank.blueprint.sections.map((x) => [x.code, { answered: 0, correct: 0 }]));
  const byTopic = new Map<string, { answered: number; correct: number }>();
  for (const e of events) {
    if (e.at < since) continue;
    const topic = bank.items.get(e.itemKey)?.topic;
    if (!topic) continue;
    const sec = bySection.get(bank.topicSection.get(topic) ?? "");
    const t = byTopic.get(topic) ?? { answered: 0, correct: 0 };
    byTopic.set(topic, t);
    for (const x of sec ? [sec, t] : [t]) {
      x.answered++;
      if (e.correct) x.correct++;
    }
  }
  const today0 = new Date(now);
  today0.setHours(0, 0, 0, 0);
  const daily = Array.from({ length: DAILY_DAYS }, () => 0);
  for (const e of events) {
    const d = new Date(e.at);
    d.setHours(0, 0, 0, 0);
    const back = Math.round((today0.getTime() - d.getTime()) / 86_400_000);
    if (back >= 0 && back < DAILY_DAYS) daily[DAILY_DAYS - 1 - back]!++;
  }

  return {
    userId: m.userId,
    email: m.email,
    joinedAt: m.joinedAt,
    examAt: settings.examAt ?? null,
    daysLeft: plan.daysLeft,
    planStatus: plan.status,
    factsSeen: plan.factsSeen,
    factsTotal: plan.factsTotal,
    answers: events.length,
    answersThisWeek: events.filter((e) => now - e.at < WEEK).length,
    lastActive: events.length ? Math.max(...events.map((e) => e.at)) : null,
    passChance: pc.show ? pc.chance : null,
    passChanceNeed: pc.show ? null : pc.needMore,
    mocks: (settings.mocks ?? [])
      .filter((x) => x.submittedAt)
      .map((x) => {
        const r = mockResult(bank, events, x, (k) => key.get(k)!);
        return { at: x.submittedAt!, score: r.correct, total: r.total };
      }),
    result: last ? { takenAt: last.takenAt, passed: last.passed, score: last.score ?? null } : null,
    targetAt: m.targetAt ?? null,
    sections: [...bySection].map(([code, x]) => ({ code, ...x })),
    topics: [...byTopic].map(([code, x]) => ({ code, ...x })).sort((a, b) => (a.code < b.code ? -1 : 1)),
    daily,
  };
}

export const bankFrom = (data: ExportedBank) => new Bank(data.blueprint, data.items);
