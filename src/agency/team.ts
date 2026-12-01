/**
 * What a manager should do about the team. Pure functions over learner summaries,
 * so the dashboard, the sample dashboard and the tests all read the same rules.
 */
import type { Blueprint } from "../engine/types";
import type { LearnerSummary } from "./summary";

const DAY = 86_400_000;

/** Pass chance at or above this means "ready to book". */
export const READY = 0.8;
/** An exam this close with a weak or unknown pass chance needs the manager now. */
export const SOON_DAYS = 14;
export const INACTIVE_DAYS = 7;
/** Joined this many days ago with no answers. */
export const SLOW_START_DAYS = 3;
/** Accuracy needs this many answers before it is shown. */
export const MIN_SECTION = 10;
export const MIN_TOPIC_TEAM = 15;

export type Stage = "not_started" | "studying" | "ready" | "passed" | "failed";

export const STAGES: { id: Stage; label: string }[] = [
  { id: "not_started", label: "Not started" },
  { id: "studying", label: "Studying" },
  { id: "ready", label: "Ready to book" },
  { id: "passed", label: "Passed" },
  { id: "failed", label: "Didn't pass" },
];

export function stage(l: LearnerSummary): Stage {
  if (l.result) return l.result.passed ? "passed" : "failed";
  if (l.answers === 0) return "not_started";
  if (l.passChance !== null && l.passChance >= READY) return "ready";
  return "studying";
}

export interface Flag {
  kind: "failed" | "exam_soon" | "inactive" | "behind" | "not_started" | "past_target" | "mock_below" | "no_date" | "ready";
  /** 1 act now, 2 this week, 3 keep an eye on it; 0 good news */
  level: 0 | 1 | 2 | 3;
  text: string;
}

const days = (ms: number) => Math.floor(ms / DAY);
const pct = (x: number) => `${Math.round(x * 100)}%`;
export const shortDate = (t: number) => new Date(t).toLocaleDateString("en-US", { month: "short", day: "numeric" });

/** The exam date that counts: the learner's own booking, else the agency's target. */
export const deadline = (l: LearnerSummary): number | null => l.examAt ?? l.targetAt;

export function flags(l: LearnerSummary, now: number, passPercent: number): Flag[] {
  const out: Flag[] = [];
  const st = stage(l);
  if (st === "passed") return out;
  if (st === "failed") {
    out.push({ kind: "failed", level: 1, text: `Didn't pass on ${shortDate(l.result!.takenAt)}. Help them pick a retake date and focus on their weakest sections.` });
    return out;
  }
  const idle = l.lastActive === null ? null : days(now - l.lastActive);
  const joined = days(now - Date.parse(l.joinedAt));
  const examIn = l.examAt !== null ? (l.daysLeft ?? days(l.examAt - now)) : null;

  if (examIn !== null && examIn >= 0 && examIn <= SOON_DAYS && (l.passChance === null || l.passChance < 0.7)) {
    out.push({
      kind: "exam_soon",
      level: 1,
      text:
        l.passChance === null
          ? `Exam in ${examIn} ${examIn === 1 ? "day" : "days"}, and not enough practice yet to estimate a pass chance.`
          : `Exam in ${examIn} ${examIn === 1 ? "day" : "days"} with a pass chance of about ${pct(l.passChance)}. Consider moving the date.`,
    });
  }
  if (l.answers === 0 && joined >= SLOW_START_DAYS) {
    out.push({ kind: "not_started", level: 2, text: `Joined ${joined} days ago and hasn't started.` });
  }
  if (idle !== null && idle >= INACTIVE_DAYS) {
    out.push({ kind: "inactive", level: 2, text: `No studying in ${idle} days.` });
  }
  if (l.planStatus === "behind") {
    out.push({ kind: "behind", level: 2, text: `Behind pace for their ${shortDate(l.examAt!)} exam.` });
  }
  if (l.targetAt !== null && l.examAt === null && l.targetAt < now) {
    out.push({ kind: "past_target", level: 2, text: `Your target date (${shortDate(l.targetAt)}) has passed and no exam is booked.` });
  }
  const mock = l.mocks.at(-1);
  if (mock && mock.score / mock.total < passPercent / 100) {
    out.push({ kind: "mock_below", level: 3, text: `Last mock exam: ${mock.score} of ${mock.total}, below the ${passPercent}% passing line.` });
  }
  if (deadline(l) === null && l.answers > 0) {
    out.push({ kind: "no_date", level: 3, text: "No exam date or target date yet." });
  }
  if (st === "ready" && (examIn === null || examIn > SOON_DAYS)) {
    out.push({
      kind: "ready",
      level: 0,
      text: examIn === null ? `Pass chance about ${pct(l.passChance!)}. Ready to book the exam.` : `Pass chance about ${pct(l.passChance!)}. They could book an earlier date.`,
    });
  }
  return out.sort((a, b) => (a.level || 9) - (b.level || 9));
}

/** Most urgent first; within a level, the nearest exam first. */
export function byUrgency(now: number, passPercent: number) {
  const key = (l: LearnerSummary) => {
    const f = flags(l, now, passPercent).filter((x) => x.level > 0);
    return [f.length ? f[0]!.level : 9, deadline(l) ?? Number.MAX_SAFE_INTEGER] as const;
  };
  return (a: LearnerSummary, b: LearnerSummary) => {
    const [la, da] = key(a);
    const [lb, db] = key(b);
    return la - lb || da - db || (a.email ?? "").localeCompare(b.email ?? "");
  };
}

/** A short, specific email the manager can send as is or edit. */
export function nudge(l: LearnerSummary, f: Flag, agency: string): { subject: string; body: string } {
  const first = (l.email ?? "").split("@")[0]!.split(/[._-]/)[0] ?? "";
  const hi = first ? `Hi ${first[0]!.toUpperCase()}${first.slice(1)},` : "Hi,";
  const lines: Record<Flag["kind"], [string, string]> = {
    failed: ["Your next try at the Life exam", "Sorry the exam didn't go your way. Lots of people pass on the second try. Can we find 15 minutes this week to pick a retake date and go over the sections that felt hardest?"],
    exam_soon: ["Your exam is coming up", "Your Life exam is close. How is studying going? If you'd like more time, moving the date now is much better than rushing. Let me know and we'll figure it out together."],
    inactive: ["Checking in on your exam prep", "I noticed you haven't studied in Readyline for a few days. Even 15 minutes a day keeps what you've learned fresh. Is anything getting in the way?"],
    behind: ["Your study pace", "You're a little behind pace for your exam date. A couple of extra sessions this week would catch you up, or we can talk about moving the date."],
    not_started: ["Getting started with Readyline", "Your Readyline account is set up. The first lesson takes about five minutes, and the app plans the rest from there. Can you start today?"],
    past_target: ["Booking your Life exam", "We'd planned on you taking the Life exam by now. Where are you at? Let's pick a date that works."],
    mock_below: ["Your last mock exam", "Thanks for taking a mock exam. Your score shows a few areas to work on. Readyline's daily review will focus on them. Want to go over it together?"],
    no_date: ["Picking an exam date", "Having a date on the calendar makes studying a lot easier to plan. When do you think you'll be ready to take the Life exam?"],
    ready: ["Time to book your exam", "Great work. Readyline says you're on track to pass. Let's get your exam booked while it's all fresh."],
  };
  const [subject, body] = lines[f.kind];
  return { subject, body: `${hi}\n\n${body}\n\nThanks,\n${agency}` };
}

export const mailto = (to: string | null, m: { subject: string; body: string }) =>
  `mailto:${to ?? ""}?subject=${encodeURIComponent(m.subject)}&body=${encodeURIComponent(m.body)}`;

export interface SectionSpot {
  code: string;
  name: string;
  answered: number;
  accuracy: number | null;
  /** learners with enough answers in this section who are under the passing line */
  below: number;
  measured: number;
}

export interface TopicSpot {
  code: string;
  name: string;
  section: string;
  answered: number;
  accuracy: number;
  learners: number;
}

/** Team accuracy by section and the weakest topics, from the last 30 days of answers. */
export function weakSpots(learners: LearnerSummary[], bp: Blueprint): { sections: SectionSpot[]; topics: TopicSpot[] } {
  const line = bp.passPercent / 100;
  const sections = bp.sections.map((s) => {
    let answered = 0;
    let correct = 0;
    let below = 0;
    let measured = 0;
    for (const l of learners) {
      const x = l.sections.find((y) => y.code === s.code);
      if (!x) continue;
      answered += x.answered;
      correct += x.correct;
      if (x.answered >= MIN_SECTION) {
        measured++;
        if (x.correct / x.answered < line) below++;
      }
    }
    return { code: s.code, name: s.name, answered, accuracy: answered >= MIN_SECTION ? correct / answered : null, below, measured };
  });
  const names = new Map(bp.sections.flatMap((s) => s.topics.map((t) => [t.code, { name: t.name, section: s.code }] as const)));
  const agg = new Map<string, { answered: number; correct: number; learners: number }>();
  for (const l of learners)
    for (const t of l.topics) {
      const a = agg.get(t.code) ?? { answered: 0, correct: 0, learners: 0 };
      a.answered += t.answered;
      a.correct += t.correct;
      a.learners++;
      agg.set(t.code, a);
    }
  const topics = [...agg]
    .filter(([code, a]) => a.answered >= MIN_TOPIC_TEAM && names.has(code))
    .map(([code, a]) => ({ code, ...names.get(code)!, answered: a.answered, accuracy: a.correct / a.answered, learners: a.learners }))
    .filter((t) => t.accuracy < line)
    .sort((a, b) => a.accuracy - b.accuracy)
    .slice(0, 5);
  return { sections, topics };
}

/** The learner's weakest measured section, if it is under the passing line. */
export function weakestSection(l: LearnerSummary, bp: Blueprint): { code: string; name: string; accuracy: number } | null {
  let best: { code: string; name: string; accuracy: number } | null = null;
  for (const x of l.sections) {
    if (x.answered < MIN_SECTION) continue;
    const accuracy = x.correct / x.answered;
    if (accuracy >= bp.passPercent / 100) continue;
    if (!best || accuracy < best.accuracy) best = { code: x.code, name: bp.sections.find((s) => s.code === x.code)?.name ?? x.code, accuracy };
  }
  return best;
}

export interface Pipeline {
  counts: Record<Stage, number>;
  /** of those who reported a result */
  sat: number;
  passed: number;
  studiedThisWeek: number;
}

export function pipeline(learners: LearnerSummary[]): Pipeline {
  const counts = { not_started: 0, studying: 0, ready: 0, passed: 0, failed: 0 } as Record<Stage, number>;
  for (const l of learners) counts[stage(l)]++;
  return {
    counts,
    sat: counts.passed + counts.failed,
    passed: counts.passed,
    studiedThisWeek: learners.filter((l) => l.answersThisWeek > 0).length,
  };
}

const iso = (t: number | null) => (t === null ? "" : new Date(t).toISOString().slice(0, 10));
const cell = (v: string | number) => {
  const s = String(v);
  return /[",\n]/.test(s) ? `"${s.replace(/"/g, '""')}"` : s;
};

/** One row per learner, for the agency's own records. */
export function toCsv(learners: LearnerSummary[], bp: Blueprint, now: number): string {
  const head = [
    "Email",
    "Stage",
    "Joined",
    "Exam date",
    "Target date",
    "Material covered %",
    "Answers",
    "Answers last 7 days",
    "Last active",
    "Pass chance %",
    "Last mock",
    "Result",
    ...bp.sections.map((s) => `Section ${s.code} accuracy % (30 days)`),
    "Needs attention",
  ];
  const label = new Map(STAGES.map((s) => [s.id, s.label]));
  const rows = learners.map((l) => {
    const mock = l.mocks.at(-1);
    return [
      l.email ?? "",
      label.get(stage(l))!,
      l.joinedAt.slice(0, 10),
      iso(l.examAt),
      iso(l.targetAt),
      Math.round((100 * l.factsSeen) / Math.max(1, l.factsTotal)),
      l.answers,
      l.answersThisWeek,
      iso(l.lastActive),
      l.passChance === null ? "" : Math.round(100 * l.passChance),
      mock ? `${mock.score}/${mock.total}` : "",
      l.result ? `${l.result.passed ? "Passed" : "Didn't pass"} ${iso(l.result.takenAt)}` : "",
      ...bp.sections.map((s) => {
        const x = l.sections.find((y) => y.code === s.code);
        return x && x.answered >= MIN_SECTION ? Math.round((100 * x.correct) / x.answered) : "";
      }),
      flags(l, now, bp.passPercent)
        .filter((f) => f.level > 0)
        .map((f) => f.text)
        .join(" "),
    ];
  });
  return [head, ...rows].map((r) => r.map(cell).join(",")).join("\n") + "\n";
}
