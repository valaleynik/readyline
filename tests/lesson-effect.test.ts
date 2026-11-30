import { describe, expect, it } from "vitest";
import { lessonEffects, MIN_ANSWERS, type EffectEvent } from "../src/learn/effect";

const itemFact = new Map([["F1a", "F1"], ["F2a", "F2"]]);
const catalog = [{ id: "L1", title: "Lesson one", facts: ["F1", "F2"] }];

function learners(n: number, taughtFirst: boolean, correct: boolean, prefix: string) {
  const events: EffectEvent[] = [];
  const lessons: Record<string, Record<string, { id: string; step: number; startedAt: number; doneAt?: number; facts?: string[] }>> = {};
  for (let i = 0; i < n; i++) {
    const u = `${prefix}${i}`;
    if (taughtFirst) lessons[u] = { L1: { id: "L1", step: 0, startedAt: 1, doneAt: 10, facts: ["F1", "F2"] } };
    else lessons[u] = {};
    events.push({ userId: u, itemKey: "F1a@1", correct, at: 20, context: "session" });
    events.push({ userId: u, itemKey: "F1a@1", correct: !correct, at: 30, context: "session" }); // later answers ignored
    events.push({ userId: u, itemKey: "F2a@2", correct: true, at: 5, context: "learn" });
  }
  return { events, lessons };
}

describe("lesson effectiveness", () => {
  it("compares first later answers by taught vs untaught learners and calls the verdict", () => {
    const a = learners(MIN_ANSWERS, true, true, "t");
    const b = learners(MIN_ANSWERS, false, false, "u");
    const [r] = lessonEffects({ events: [...a.events, ...b.events], lessons: { ...a.lessons, ...b.lessons }, itemFact, catalog });
    expect(r!.taught).toEqual({ n: MIN_ANSWERS, correct: MIN_ANSWERS });
    expect(r!.untaught).toEqual({ n: MIN_ANSWERS, correct: 0 });
    expect(r!.lift).toBe(1);
    expect(r!.verdict).toBe("working");
    expect(r!.finished).toBe(MIN_ANSWERS);
    expect(r!.inLesson.n).toBe(MIN_ANSWERS * 2);
  });

  it("flags a lesson that doesn't beat no lesson, and waits for enough data", () => {
    const a = learners(MIN_ANSWERS, true, false, "t");
    const b = learners(MIN_ANSWERS, false, true, "u");
    expect(lessonEffects({ ...merge(a, b), itemFact, catalog })[0]!.verdict).toBe("rewrite");
    const small = learners(3, true, true, "s");
    expect(lessonEffects({ ...small, itemFact, catalog })[0]!.verdict).toBe("too little data");
  });

  it("an answer before the lesson was finished counts as untaught", () => {
    const { events, lessons } = learners(1, true, true, "x");
    lessons.x0!.L1!.doneAt = 25; // finished after the first answer at 20
    const [r] = lessonEffects({ events, lessons, itemFact, catalog });
    expect(r!.untaught.n).toBe(1);
    expect(r!.taught.n).toBe(0);
  });
});

function merge(a: ReturnType<typeof learners>, b: ReturnType<typeof learners>) {
  return { events: [...a.events, ...b.events], lessons: { ...a.lessons, ...b.lessons } };
}
