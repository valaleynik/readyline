import { describe, expect, it } from "vitest";
import bankJson from "../web/data/bank.json";
import type { ExportedBank } from "../src/content/export";
import { bankFrom, learnerSummary, type LearnerSummary } from "../src/agency/summary";
import { flags, nudge, pipeline, stage, toCsv, weakSpots, weakestSection, byUrgency } from "../src/agency/team";
import { sampleAgency } from "../web/lib/agencySample";

const data = bankJson as unknown as ExportedBank;
const bank = bankFrom(data);
const bp = data.blueprint;
const D = 86_400_000;
const now = new Date(2026, 10, 27, 12).getTime();

const base: LearnerSummary = {
  userId: "u", email: "maria.lopez@x.com", joinedAt: new Date(now - 20 * D).toISOString(), examAt: null, daysLeft: null,
  planStatus: "no_date", factsSeen: 0, factsTotal: 300, answers: 0, answersThisWeek: 0, lastActive: null, passChance: null,
  passChanceNeed: 100, mocks: [], result: null, targetAt: null, sections: [], topics: [], daily: Array(14).fill(0),
};

describe("learner summary detail", () => {
  it("counts section and topic accuracy over 30 days and answers per day", () => {
    const item = data.items[0]!;
    const evs = [
      { id: 1, itemKey: item.key, correct: true, at: now - 40 * D },
      { id: 2, itemKey: item.key, correct: true, at: now - 2 * D },
      { id: 3, itemKey: item.key, correct: false, at: now - 2 * D },
      { id: 4, itemKey: item.key, correct: true, at: now - 1000 },
    ];
    const s = learnerSummary(data, bank, { userId: "u", email: null, joinedAt: "2026-10-01", targetAt: now + 9 * D }, evs, {}, [], now);
    const sec = s.sections.find((x) => x.code === bank.topicSection.get(item.topic))!;
    expect(sec).toEqual({ code: sec.code, answered: 3, correct: 2 });
    expect(s.sections.map((x) => x.code)).toEqual(bp.sections.map((x) => x.code));
    expect(s.topics).toEqual([{ code: item.topic, answered: 3, correct: 2 }]);
    expect(s.daily.length).toBe(14);
    expect(s.daily.at(-1)).toBe(1);
    expect(s.daily.at(-3)).toBe(2);
    expect(s.targetAt).toBe(now + 9 * D);
    expect(JSON.stringify(s)).not.toContain(item.key);
  });
});

describe("team rules", () => {
  it("stages", () => {
    expect(stage(base)).toBe("not_started");
    expect(stage({ ...base, answers: 5 })).toBe("studying");
    expect(stage({ ...base, answers: 5, passChance: 0.8 })).toBe("ready");
    expect(stage({ ...base, result: { takenAt: now, passed: false, score: 50 } })).toBe("failed");
  });

  it("flags what needs the manager, most urgent first", () => {
    const soon = { ...base, answers: 300, lastActive: now - 9 * D, examAt: now + 5 * D, daysLeft: 5, planStatus: "behind" as const, passChance: 0.55 };
    const f = flags(soon, now, 70);
    expect(f[0]!.kind).toBe("exam_soon");
    expect(f.map((x) => x.kind)).toEqual(expect.arrayContaining(["inactive", "behind"]));
    expect(flags(base, now, 70)[0]!.kind).toBe("not_started");
    expect(flags({ ...base, joinedAt: new Date(now - D).toISOString() }, now, 70)).toEqual([]);
    expect(flags({ ...base, answers: 10, lastActive: now, targetAt: now - D }, now, 70).map((x) => x.kind)).toContain("past_target");
    expect(flags({ ...base, answers: 900, lastActive: now, passChance: 0.9 }, now, 70).map((x) => x.kind)).toEqual(["no_date", "ready"]);
    expect(flags({ ...base, result: { takenAt: now, passed: true, score: 80 } }, now, 70)).toEqual([]);
    const sorted = [base, { ...soon, userId: "s" }].sort(byUrgency(now, 70));
    expect(sorted[0]!.userId).toBe("s");
  });

  it("writes a personal email for the flag", () => {
    const m = nudge(base, flags(base, now, 70)[0]!, "Acme");
    expect(m.body.startsWith("Hi Maria,")).toBe(true);
    expect(m.body).toContain("Acme");
    expect(m.body).not.toContain("—");
  });

  it("finds team weak spots and each agent's weakest section", () => {
    const sec = bp.sections[1]!;
    const topic = sec.topics[0]!.code;
    const l = (u: string, c: number) => ({ ...base, userId: u, answers: 40, sections: [{ code: sec.code, answered: 20, correct: c }], topics: [{ code: topic, answered: 20, correct: c }] });
    const w = weakSpots([l("a", 10), l("b", 16)], bp);
    const s = w.sections.find((x) => x.code === sec.code)!;
    expect(s.accuracy).toBeCloseTo(26 / 40);
    expect(s.below).toBe(1);
    expect(s.measured).toBe(2);
    expect(w.topics[0]!.code).toBe(topic);
    expect(weakestSection(l("a", 10), bp)!.code).toBe(sec.code);
    expect(weakestSection(l("b", 18), bp)).toBeNull();
  });

  it("exports a spreadsheet with a row per agent", () => {
    const csv = toCsv([base, { ...base, email: 'a,"b"@x.com' }], bp, now);
    const lines = csv.trim().split("\n");
    expect(lines.length).toBe(3);
    expect(lines[0]).toContain("Section I accuracy");
    expect(lines[2]!.startsWith('"a,""b""@x.com"')).toBe(true);
  });

  it("sample team covers every stage and every kind of attention", () => {
    const a = sampleAgency(bp, 300, now);
    const p = pipeline(a.learners);
    for (const n of Object.values(p.counts)) expect(n).toBeGreaterThan(0);
    const kinds = new Set(a.learners.flatMap((l) => flags(l, now, bp.passPercent).map((f) => f.kind)));
    for (const k of ["exam_soon", "inactive", "behind", "not_started", "failed", "ready"]) expect(kinds.has(k as never)).toBe(true);
    expect(weakSpots(a.learners, bp).topics.length).toBeGreaterThan(0);
  });
});
