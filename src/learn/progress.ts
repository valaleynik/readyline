/**
 * Learn tab state: lesson records (stored with the learner's settings), mastery levels per fact,
 * chapter rings, and the weekly goal. Everything except the lesson records is derived from the
 * event log and the engine's memory state.
 */
import type { Bank } from "../engine/bank";
import { retrievabilityAt } from "../engine/fsrs";
import type { AnswerEvent, LearnerState } from "../engine/types";
import { startOfDay } from "../session/daily";

export interface LessonRecord {
  id: string;
  /** step the learner is on, for resuming */
  step: number;
  startedAt: number;
  /** set when the lesson is finished */
  doneAt?: number;
  /** the facts the lesson taught, saved at finish so later edits to the lesson can't change history */
  facts?: string[];
  /** in-lesson prompt answers, keyed by prompt id, so a resumed lesson shows what was picked */
  answers?: Record<string, number>;
}

export interface LearnSettings {
  lessons?: Record<string, LessonRecord>;
  /** study days per week the learner aims for */
  weeklyGoal?: number;
}

export const DEFAULT_WEEKLY_GOAL = 4;

/** factId -> when it was first taught by a finished lesson */
export function taughtFacts(settings: LearnSettings): Record<string, number> {
  const out: Record<string, number> = {};
  for (const r of Object.values(settings.lessons ?? {}))
    if (r.doneAt) for (const f of r.facts ?? []) if (out[f] === undefined || r.doneAt < out[f]!) out[f] = r.doneAt;
  return out;
}

export type Mastery = "new" | "seen" | "learning" | "solid" | "ready";
export const MASTERY_LABEL: Record<Mastery, string> = { new: "New", seen: "Seen", learning: "Learning", solid: "Solid", ready: "Exam-ready" };
/** how much each level fills a chapter ring */
export const MASTERY_WEIGHT: Record<Mastery, number> = { new: 0, seen: 0.15, learning: 0.4, solid: 0.75, ready: 1 };

/** memory stability (days) for Solid and Exam-ready */
export const SOLID_DAYS = 3;
export const READY_DAYS = 21;

/**
 * A fact's level, from the engine's memory of it. Earned only by answering: a lesson alone makes a
 * fact Seen. Exam-ready means the memory is strong (half-life of weeks), the last answer was right,
 * and it hasn't faded below the review target right now.
 */
export function mastery(state: LearnerState, factId: string, taught: Record<string, number>, now: number): Mastery {
  const m = state.facts[factId];
  if (!m) return taught[factId] !== undefined ? "seen" : "new";
  if (m.lastCorrect === false || m.stability < SOLID_DAYS) return "learning";
  if (m.stability >= READY_DAYS && retrievabilityAt(m, now) >= 0.9) return "ready";
  return "solid";
}

export interface Ring {
  code: string;
  name: string;
  facts: number;
  /** 0 to 1, weighted by level */
  fill: number;
  counts: Record<Mastery, number>;
  /** exam questions from this chapter */
  examItems: number;
}

export function chapterRings(state: LearnerState, bank: Bank, taught: Record<string, number>, now: number): Ring[] {
  return bank.blueprint.sections.map((sec) => {
    const facts = sec.topics.flatMap((t) => bank.factsByTopic.get(t.code) ?? []);
    const counts: Record<Mastery, number> = { new: 0, seen: 0, learning: 0, solid: 0, ready: 0 };
    let sum = 0;
    for (const f of facts) {
      const lv = mastery(state, f, taught, now);
      counts[lv]++;
      sum += MASTERY_WEIGHT[lv];
    }
    const examItems = sec.items;
    return { code: sec.code, name: sec.name, facts: facts.length, fill: facts.length ? sum / facts.length : 0, counts, examItems };
  });
}

/** Monday 00:00 of the week containing t */
export function startOfWeek(t: number): number {
  const d = new Date(startOfDay(t));
  const back = (d.getDay() + 6) % 7;
  return startOfDay(d.getTime() - back * 86_400_000 + 3_600_000);
}

/** distinct days this week (Monday first) with at least one answer, any context */
export function studyDaysThisWeek(events: AnswerEvent[], now: number): number {
  const from = startOfWeek(now);
  return new Set(events.filter((e) => e.at >= from && e.at <= now).map((e) => startOfDay(e.at))).size;
}
