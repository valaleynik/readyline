/**
 * Lesson effectiveness: does finishing a lesson make people answer its facts correctly later?
 *
 * For every learner and every fact, we take the FIRST answer to that fact outside a lesson
 * (daily session, baseline or mock). If the learner had finished a lesson covering the fact
 * before that answer, it counts as "taught"; otherwise "untaught". A lesson works when its facts
 * are answered correctly more often taught than untaught. First answers only, so heavy reviewers
 * don't drown out everyone else, and the same facts are compared on both sides.
 */
import type { LessonRecord } from "./progress";

export interface EffectEvent {
  userId: string;
  itemKey: string;
  correct: boolean;
  at: number;
  context?: string;
}

export interface EffectInput {
  events: EffectEvent[];
  /** per learner: their lesson records (study_settings.lessons) */
  lessons: Record<string, Record<string, LessonRecord>>;
  /** item id (without @version) to fact id */
  itemFact: Map<string, string>;
  /** lesson id to its title and facts */
  catalog: { id: string; title: string; facts: string[] }[];
}

export interface LessonEffect {
  id: string;
  title: string;
  started: number;
  finished: number;
  /** in-lesson exam questions answered correctly / answered */
  inLesson: { n: number; correct: number };
  /** first later answers on this lesson's facts after finishing it */
  taught: { n: number; correct: number };
  /** first answers on the same facts by people who hadn't finished a lesson covering them */
  untaught: { n: number; correct: number };
  /** taught minus untaught accuracy, null until both sides have enough answers */
  lift: number | null;
  verdict: "working" | "check" | "rewrite" | "too little data";
}

/** Answers needed on each side before a lesson gets a verdict. */
export const MIN_ANSWERS = 20;

const rate = (x: { n: number; correct: number }) => (x.n ? x.correct / x.n : 0);

export function lessonEffects(input: EffectInput): LessonEffect[] {
  const factOf = (key: string) => input.itemFact.get(key.split("@")[0]!);
  // earliest time each learner finished a lesson covering each fact
  const taughtAt = new Map<string, number>(); // `${user}|${fact}`
  for (const [user, recs] of Object.entries(input.lessons))
    for (const r of Object.values(recs ?? {}))
      if (r.doneAt)
        for (const f of r.facts ?? []) {
          const k = `${user}|${f}`;
          if (!taughtAt.has(k) || r.doneAt < taughtAt.get(k)!) taughtAt.set(k, r.doneAt);
        }

  // first non-lesson answer per learner per fact
  const first = new Map<string, EffectEvent>();
  const inLesson = new Map<string, { n: number; correct: number }>(); // per fact
  for (const e of [...input.events].sort((a, b) => a.at - b.at)) {
    const fact = factOf(e.itemKey);
    if (!fact) continue;
    if (e.context === "learn") {
      const s = inLesson.get(fact) ?? { n: 0, correct: 0 };
      s.n++;
      if (e.correct) s.correct++;
      inLesson.set(fact, s);
      continue;
    }
    const k = `${e.userId}|${fact}`;
    if (!first.has(k)) first.set(k, e);
  }

  const out: LessonEffect[] = [];
  for (const l of input.catalog) {
    const facts = new Set(l.facts);
    let started = 0;
    let finished = 0;
    for (const recs of Object.values(input.lessons)) {
      const r = recs?.[l.id];
      if (r) started++;
      if (r?.doneAt) finished++;
    }
    const taught = { n: 0, correct: 0 };
    const untaught = { n: 0, correct: 0 };
    for (const [k, e] of first) {
      const [user, fact] = k.split("|") as [string, string];
      if (!facts.has(fact)) continue;
      const t = taughtAt.get(`${user}|${fact}`);
      const side = t !== undefined && t <= e.at ? taught : untaught;
      side.n++;
      if (e.correct) side.correct++;
    }
    const il = { n: 0, correct: 0 };
    for (const f of facts) {
      const s = inLesson.get(f);
      if (s) (il.n += s.n), (il.correct += s.correct);
    }
    const enough = taught.n >= MIN_ANSWERS && untaught.n >= MIN_ANSWERS;
    const lift = enough ? rate(taught) - rate(untaught) : null;
    const verdict: LessonEffect["verdict"] =
      lift === null ? "too little data" : lift <= 0 || rate(taught) < 0.6 ? "rewrite" : lift < 0.1 ? "check" : "working";
    out.push({ id: l.id, title: l.title, started, finished, inLesson: il, taught, untaught, lift, verdict });
  }
  const order = { rewrite: 0, check: 1, working: 2, "too little data": 3 };
  return out.sort((a, b) => order[a.verdict] - order[b.verdict] || (a.lift ?? 0) - (b.lift ?? 0) || a.id.localeCompare(b.id));
}

const pct = (x: { n: number; correct: number }) => (x.n ? `${Math.round(rate(x) * 100)}% (${x.n})` : "none");

export function effectReport(rows: LessonEffect[], learners: number, generatedAt: Date): string {
  const lines = [
    `# Lesson effectiveness`,
    ``,
    `Generated ${generatedAt.toISOString().slice(0, 10)} from ${learners} learners. A lesson gets a verdict once both sides have ${MIN_ANSWERS}+ first answers.`,
    ``,
    `- **Taught:** first later answer on the lesson's facts by people who had finished a lesson covering them.`,
    `- **Untaught:** first answer on the same facts by people who hadn't.`,
    `- **Rewrite:** taught is no better than untaught, or under 60% correct. **Check:** less than 10 points better.`,
    ``,
    `| Verdict | Lesson | Finished / started | In-lesson | Taught | Untaught | Lift |`,
    `|---|---|---|---|---|---|---|`,
    ...rows.map(
      (r) =>
        `| ${r.verdict} | ${r.title} (${r.id}) | ${r.finished} / ${r.started} | ${pct(r.inLesson)} | ${pct(r.taught)} | ${pct(r.untaught)} | ${
          r.lift === null ? "" : `${r.lift > 0 ? "+" : ""}${Math.round(r.lift * 100)} pts`
        } |`,
    ),
  ];
  return lines.join("\n") + "\n";
}
