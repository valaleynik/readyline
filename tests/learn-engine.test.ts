import { describe, expect, it } from "vitest";
import { loadLiveBank } from "../src/content/bank";
import { applyAnswer, initState, replay, type AnswerEvent, type LearnerState } from "../src/engine";
import { TAUGHT_GAP_MS, nextItem } from "../src/engine/scheduler";
import { dueFacts, newFactsSince, sessionPick, startOfDay } from "../src/session/daily";
import { studyPlan } from "../src/session/plan";
import { today } from "../src/session/today";
import { chapterRings, mastery, startOfWeek, studyDaysThisWeek, taughtFacts } from "../src/learn/progress";

const { bank } = loadLiveBank();
const H = 3_600_000;
const day = new Date(2026, 10, 27, 9).getTime();
const grace = ["II2-01", "II2-02", "II2-03", "II2-50", "VI2-01", "II2-20", "II2-14"];
const itemFor = (factId: string) => [...bank.byFact.get(factId)!][0]!;

function sit(state: LearnerState, events: AnswerEvent[], start: Parameters<typeof sessionPick>[3], at0: number, n: number) {
  const picks: string[] = [];
  for (let i = 0; i < n; i++) {
    const at = at0 + i * 30_000;
    const p = sessionPick(state, bank, events, start, at, "t", 12);
    if (!p) break;
    picks.push(`${p.factId}:${p.reason}`);
    const ev: AnswerEvent = { id: events.length + 1, itemKey: p.item.key, correct: true, at, context: "session" };
    events.push(ev);
    state = applyAnswer(state, bank, ev);
  }
  return { state, picks };
}

describe("lessons and the study engine", () => {
  it("a lesson answer moves the learner exactly like a session answer", () => {
    const keys = grace.map((f) => itemFor(f).key);
    const mk = (context: AnswerEvent["context"]) =>
      keys.map((itemKey, i) => ({ id: i + 1, itemKey, correct: i % 3 !== 0, at: day + i * 60_000, confidence: "sure" as const, context }));
    const a = replay(mk("session"), bank);
    const b = replay(mk("learn"), bank);
    expect(b).toEqual(a);
    expect(b.answers).toBe(keys.length);
  });

  it("facts taught today are not served as new, and they use up today's new-fact quota", () => {
    const taught = Object.fromEntries(
      [...bank.factTopic.keys()].slice(0, 12).map((f) => [f, day - H]),
    ) as Record<string, number>;
    const start = { startAnswers: 0, startedAt: day, dayStartedAt: startOfDay(day), taught };
    const { picks } = sit(initState(bank), [], start, day, 60);
    expect(picks.filter((p) => p.endsWith("new_material"))).toEqual([]);
    expect(picks.some((p) => Object.keys(taught).includes(p.split(":")[0]!))).toBe(false);
    // the same learner without lessons would get 12 new facts
    const { picks: plain } = sit(initState(bank), [], { startAnswers: 0, startedAt: day, dayStartedAt: startOfDay(day) }, day, 60);
    expect(plain.filter((p) => p.endsWith("new_material")).length).toBe(12);
  });

  it("a taught fact comes back as a review after the gap, never sooner", () => {
    const taught = { "II2-01": day };
    const st = initState(bank);
    const soon = nextItem(st, bank, "review", day + TAUGHT_GAP_MS - 60_000, undefined, "t", taught);
    expect(soon).toBeNull();
    const later = nextItem(st, bank, "review", day + TAUGHT_GAP_MS + 60_000, undefined, "t", taught);
    expect(later?.factId).toBe("II2-01");
    expect(later?.reason).toBe("due_review");
    expect(dueFacts(st, bank, day + TAUGHT_GAP_MS + 1, taught)).toEqual(["II2-01"]);
  });

  it("a fact taught and then answered the same day counts once toward the quota", () => {
    const taught = { "II2-01": day, "II2-02": day };
    const ev: AnswerEvent[] = [{ id: 1, itemKey: itemFor("II2-01").key, correct: true, at: day + 60_000, context: "learn" }];
    expect(newFactsSince(ev, bank, startOfDay(day), taught).size).toBe(2);
    // taught yesterday: not new today, even when first answered today
    const old = { "II2-01": day - 30 * H };
    expect(newFactsSince(ev, bank, startOfDay(day), old).size).toBe(0);
  });

  it("home's today numbers include lessons", () => {
    const settings = { lessons: { g: { id: "g", step: 11, startedAt: day - 2 * H, doneAt: day - H, facts: grace } } };
    const t = today(initState(bank), bank, [], settings, day, "t");
    expect(t.newLeft).toBe(12 - grace.length);
    expect(studyPlan(initState(bank), bank, settings, day).factsSeen).toBe(grace.length);
  });

  it("taught facts keep the earliest finish time when lessons overlap", () => {
    const t = taughtFacts({ lessons: { a: { id: "a", step: 0, startedAt: 0, doneAt: 5, facts: ["X"] }, b: { id: "b", step: 0, startedAt: 0, doneAt: 3, facts: ["X", "Y"] }, c: { id: "c", step: 2, startedAt: 0, facts: ["Z"] } } });
    expect(t).toEqual({ X: 3, Y: 3 });
  });
});

describe("mastery, rings and the weekly goal", () => {
  it("levels climb only by answering, and a miss drops back to Learning", () => {
    let st = initState(bank);
    expect(mastery(st, "II2-01", {}, day)).toBe("new");
    expect(mastery(st, "II2-01", { "II2-01": day }, day)).toBe("seen");
    const key = itemFor("II2-01").key;
    let t = day;
    const levels: string[] = [];
    for (let i = 0; i < 6; i++) {
      st = applyAnswer(st, bank, { id: i + 1, itemKey: key, correct: true, at: t, confidence: "sure", context: "session" });
      levels.push(mastery(st, "II2-01", {}, t));
      t += Math.max(1, st.facts["II2-01"]!.stability) * 86_400_000 * 0.9;
    }
    expect(levels[levels.length - 1]).toBe("ready");
    expect(levels).toContain("solid");
    st = applyAnswer(st, bank, { id: 99, itemKey: key, correct: false, at: t, context: "session" });
    expect(mastery(st, "II2-01", {}, t)).toBe("learning");
  });

  it("rings cover every chapter and fill from 0 to 1", () => {
    const empty = chapterRings(initState(bank), bank, {}, day);
    expect(empty.map((r) => r.code)).toEqual(bank.blueprint.sections.map((s) => s.code));
    expect(empty.every((r) => r.fill === 0)).toBe(true);
    expect(empty.reduce((x, r) => x + r.facts, 0)).toBe(bank.factTopic.size);
    const taught = Object.fromEntries(grace.map((f) => [f, day]));
    const ii = chapterRings(initState(bank), bank, taught, day).find((r) => r.code === "II")!;
    expect(ii.counts.seen).toBe(grace.filter((f) => f.startsWith("II")).length);
    expect(ii.fill).toBeGreaterThan(0);
    expect(ii.fill).toBeLessThan(0.2);
  });

  it("the weekly goal counts distinct study days since Monday", () => {
    const wed = new Date(2026, 10, 25, 20).getTime(); // a Wednesday
    expect(new Date(startOfWeek(wed)).getDay()).toBe(1);
    const at = (d: number, h: number) => new Date(2026, 10, d, h).getTime();
    const ev = [at(22, 9), at(23, 9), at(23, 21), at(25, 8)].map((t, i) => ({ id: i + 1, itemKey: "x", correct: true, at: t }));
    // Sunday the 22nd belongs to the previous week
    expect(studyDaysThisWeek(ev, wed)).toBe(2);
  });
});

import { credited, lossWith } from "../web/components/Learn";
describe("lesson calculators match the sources' own worked examples", () => {
  it("index crediting", () => {
    expect(credited("participation", 10, 75, 0, 0)).toBe(7.5); // I4-20: 75% of 10% is 7.5%
    expect(credited("combined", 10, 75, 0, 3)).toBe(4.5); // I4-23: (10% x 75% = 7.5%; 7.5% - 3% = 4.5%)
    expect(credited("participation", 10, 80, 0, 0)).toBe(8); // I4-20a
    expect(credited("cap", 11, 100, 6, 0)).toBe(6); // I4-21a
    expect(credited("spread", 8, 100, 0, 2.5)).toBe(5.5); // I4-22a
    expect(credited("combined", 12, 50, 0, 1)).toBe(5); // I4-23a
  });
  it("floor and buffer", () => {
    expect(lossWith("buffer", 15, 10)).toBe(5); // I4-25a
    expect(lossWith("buffer", 5, 10)).toBe(0);
    expect(lossWith("floor", 25, 10)).toBe(10);
    expect(lossWith("floor", 5, 10)).toBe(5);
  });
});
