"use client";
/**
 * The Learn tab and the lesson player. Lessons are data (src/learn/schema.ts); this file draws
 * every block type. Bank checks are logged as answer events with context "learn", so they move
 * the learner exactly like a study session. Finishing a lesson records its facts as taught.
 */
import { track } from "./marketing/track";
import { useMemo, useRef, useState, type ReactNode } from "react";
import type { Bank } from "../../src/engine/bank";
import { replay } from "../../src/engine";
import type { AnswerEvent, LearnerState } from "../../src/engine/types";
import type { DisplayItem, ExportedBank } from "../../src/content/export";
import { lessonMinutes, type Block, type ChatLine, type Lesson, type Prompt } from "../../src/learn/schema";
import {
  MASTERY_LABEL,
  chapterRings,
  mastery,
  taughtFacts,
  type LessonRecord,
  type Mastery,
} from "../../src/learn/progress";
import type { StudySettings } from "../../src/session/plan";

/* ------------------------------------------------------------------ steps */

type Step =
  | { kind: "block"; block: Block; i: number }
  | { kind: "numbersQuiz"; block: Extract<Block, { type: "numbers" }>; i: number };

export function lessonSteps(l: Lesson): Step[] {
  return l.blocks.flatMap((b, i): Step[] =>
    b.type === "numbers" ? [{ kind: "block", block: b, i }, { kind: "numbersQuiz", block: b, i }] : [{ kind: "block", block: b, i }],
  );
}

/** answer keys a step needs before Next unlocks */
export function gateKeys(s: Step): string[] {
  if (s.kind === "numbersQuiz") return s.block.rows.map((_, k) => `b${s.i}n${k}`);
  const b = s.block;
  if (b.type === "chat" && b.ask) return [`b${s.i}`];
  if (b.type === "predict" || b.type === "check") return [`b${s.i}`];
  if (b.type === "cases") return b.cases.map((_, j) => `b${s.i}c${j}`);
  return [];
}

/* ------------------------------------------------------------------ Learn tab */

export function LearnTab({
  data,
  bank,
  state,
  events,
  settings,
  onOpen,
}: {
  data: ExportedBank;
  bank: Bank;
  state: LearnerState;
  events: AnswerEvent[];
  settings: StudySettings;
  onOpen: (id: string) => void;
}) {
  const now = Date.now();
  const taught = taughtFacts(settings);
  const rings = chapterRings(state, bank, taught, now);
  const lessons = data.lessons ?? [];
  const records = settings.lessons ?? {};
  // suggested next: an unfinished lesson in the chapter with the most exam weight left unmastered
  const need = new Map(rings.map((r) => [r.code, r.examItems * (1 - r.fill)]));
  const chapterOf = (topic: string) => topic.split(".")[0]!;
  const open = lessons.filter((l) => !records[l.id]?.doneAt);
  // nothing finished yet: start at the beginning (lessons are in chapter order). After that, go to the
  // chapter with the most exam weight left unmastered, and take its earliest unfinished lesson.
  const anyDone = lessons.some((l) => records[l.id]?.doneAt);
  const bestChapter = [...new Set(open.map((l) => chapterOf(l.topic)))].sort((a, b) => (need.get(b) ?? 0) - (need.get(a) ?? 0))[0];
  const suggested = anyDone ? open.find((l) => chapterOf(l.topic) === bestChapter) : open[0];
  const inProgress = open.find((l) => records[l.id] && !records[l.id]!.doneAt);
  const feature = inProgress ?? suggested;
  const weakest = [...rings].sort((a, b) => b.examItems * (1 - b.fill) - a.examItems * (1 - a.fill))[0];
  void events;

  const doneCount = lessons.filter((l) => records[l.id]?.doneAt).length;
  const minutesLeft = open.reduce((m, l) => m + lessonMinutes(l), 0);
  const left = minutesLeft >= 90 ? `about ${Math.round(minutesLeft / 60)} hours` : `about ${minutesLeft} minutes`;
  const openChapter = feature ? chapterOf(feature.topic) : bank.blueprint.sections[0]?.code;

  return (
    <div className="lt">
      <header className="lt-head">
        <h1 className="lt__title">Learn the material</h1>
        <p className="lt-head__sum">
          {doneCount === 0
            ? `${lessons.length} short lessons, ${left} in all. Take them in any order.`
            : doneCount === lessons.length
              ? `All ${lessons.length} lessons done. Your daily reviews keep them fresh.`
              : `${doneCount} of ${lessons.length} lessons done, ${left} to go.`}
        </p>
        {doneCount > 0 && <div className="lt-head__bar" role="progressbar" aria-label="Lessons done" aria-valuemin={0} aria-valuemax={lessons.length} aria-valuenow={doneCount}>
          <span style={{ width: `${(100 * doneCount) / Math.max(1, lessons.length)}%` }} />
        </div>}
      </header>

      {feature && (
        <section className="lt-next" aria-labelledby="lt-next">
          <p className="rl-overline">{inProgress ? "Pick up where you left off" : doneCount === 0 ? "Start here" : "Suggested next"}</p>
          <h2 id="lt-next" className="lt-next__title">
            {feature.title}
          </h2>
          <p className="lt-next__why">
            {inProgress
              ? `Step ${records[feature.id]!.step + 1} of ${lessonSteps(feature).length}.`
              : weakest && weakest.code === chapterOf(feature.topic) && doneCount > 0
                ? `Chapter ${weakest.code} is your biggest gap right now: ${weakest.examItems} exam questions, ${Math.round(weakest.fill * 100)}% mastered.`
                : `Chapter ${chapterOf(feature.topic)}, ${data.topicNames[feature.topic]}. About ${lessonMinutes(feature)} minutes.`}
          </p>
          <button className="rl-btn rl-btn--primary" onClick={() => onOpen(feature.id)}>
            {inProgress ? "Resume lesson" : "Start lesson"}
          </button>
        </section>
      )}

      <h2 className="lt-chapters">Chapters</h2>
      {bank.blueprint.sections.map((sec) => {
        const ring = rings.find((r) => r.code === sec.code)!;
        const chLessons = lessons.filter((l) => chapterOf(l.topic) === sec.code);
        const chDone = chLessons.filter((l) => records[l.id]?.doneAt).length;
        const soon = sec.topics.filter((t) => !lessons.some((l) => l.topic === t.code));
        return (
          <details key={sec.code} id={`ch-${sec.code}`} className="lt-ch" open={sec.code === openChapter}>
            <summary className="lt-ch__head">
              <span className="lt-ch__ring">
                <RingSvg fill={ring.fill} size={52} stroke={5} />
                <span className="lt-ch__code">{sec.code}</span>
              </span>
              <span className="lt-ch__text">
                <span className="lt-ch__title">{sec.name}</span>
                <span className="lt-ch__counts">
                  <span>{chDone === chLessons.length && chLessons.length > 0 ? "All lessons done" : `${chDone} of ${chLessons.length} lessons done`}</span>
                  <span>{Math.round(ring.fill * 100)}% mastered</span>
                  <span className="lt-ch__q">{sec.items} exam questions</span>
                </span>
              </span>
              <svg className="lt-ch__chev" width="20" height="20" viewBox="0 0 20 20" aria-hidden="true">
                <path d="M5 7.5l5 5 5-5" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" />
              </svg>
            </summary>
            <div className="lt-ch__body">
              {sec.topics
                .filter((t) => lessons.some((l) => l.topic === t.code))
                .map((t) => (
                  <div key={t.code} className="lt-topic">
                    <p className="lt-topic__name">
                      <span className="lt-topic__code">{t.code}</span> {t.name}
                    </p>
                    <ul className="lt-list">
                      {lessons
                        .filter((l) => l.topic === t.code)
                        .map((l) => {
                          const rec = records[l.id];
                          const st = rec?.doneAt ? "done" : rec ? "progress" : "new";
                          return (
                            <li key={l.id}>
                              <button className={`lt-row lt-row--${st}`} onClick={() => onOpen(l.id)}>
                                <StatusIcon st={st} />
                                <span className="lt-row__main">
                                  <span className="lt-row__title">{l.title}</span>
                                  <span className="lt-row__meta">
                                    {st === "progress"
                                      ? `In progress, step ${rec!.step + 1} of ${lessonSteps(l).length}`
                                      : st === "done"
                                        ? `Done. ${lessonMinutes(l)} min to review`
                                        : `${lessonMinutes(l)} min`}
                                  </span>
                                </span>
                                <svg className="lt-row__go" width="16" height="16" viewBox="0 0 16 16" aria-hidden="true">
                                  <path d="M6 3.5l4.5 4.5L6 12.5" fill="none" stroke="currentColor" strokeWidth="1.8" strokeLinecap="round" strokeLinejoin="round" />
                                </svg>
                              </button>
                            </li>
                          );
                        })}
                    </ul>
                  </div>
                ))}
              {soon.length > 0 && (
                <p className="lt-soon">
                  <strong>Coming soon:</strong> {soon.map((t) => t.name).join(", ")}
                </p>
              )}
            </div>
          </details>
        );
      })}
    </div>
  );
}

function StatusIcon({ st }: { st: "done" | "progress" | "new" }) {
  if (st === "done")
    return (
      <svg className="lt-ico lt-ico--done" width="24" height="24" viewBox="0 0 24 24" aria-hidden="true">
        <circle cx="12" cy="12" r="11" />
        <path d="M7 12.5l3.2 3.2L17 9" fill="none" stroke="#fff" strokeWidth="2.2" strokeLinecap="round" strokeLinejoin="round" />
      </svg>
    );
  if (st === "progress")
    return (
      <svg className="lt-ico lt-ico--progress" width="24" height="24" viewBox="0 0 24 24" aria-hidden="true">
        <circle cx="12" cy="12" r="10" fill="none" strokeWidth="2" />
        <path d="M12 2a10 10 0 0 1 0 20z" />
      </svg>
    );
  return (
    <svg className="lt-ico lt-ico--new" width="24" height="24" viewBox="0 0 24 24" aria-hidden="true">
      <circle cx="12" cy="12" r="10" fill="none" strokeWidth="2" />
    </svg>
  );
}

export function RingSvg({ fill, size = 56, stroke = 6 }: { fill: number; size?: number; stroke?: number }) {
  const r = (size - stroke) / 2;
  const c = 2 * Math.PI * r;
  return (
    <svg width={size} height={size} viewBox={`0 0 ${size} ${size}`} aria-hidden="true" className="rl-ring">
      <circle cx={size / 2} cy={size / 2} r={r} fill="none" stroke="var(--neutral-tint)" strokeWidth={stroke} />
      {fill > 0.005 && <circle
        cx={size / 2}
        cy={size / 2}
        r={r}
        fill="none"
        stroke={fill >= 0.999 ? "var(--ontrack-dot)" : "var(--action)"}
        strokeWidth={stroke}
        strokeLinecap="round"
        strokeDasharray={`${c * Math.max(0, Math.min(1, fill))} ${c}`}
        transform={`rotate(-90 ${size / 2} ${size / 2})`}
      />}
    </svg>
  );
}

/* ------------------------------------------------------------------ lesson player */

export function LessonPlayer({
  data,
  bank,
  lesson,
  events,
  settings,
  onSettings,
  onAnswer,
  onExit,
}: {
  data: ExportedBank;
  bank: Bank;
  lesson: Lesson;
  events: AnswerEvent[];
  settings: StudySettings;
  onSettings: (f: (s: StudySettings) => StudySettings) => void;
  /** log a bank answer (context "learn") */
  onAnswer: (item: DisplayItem, correct: boolean) => void;
  onExit: () => void;
}) {
  const steps = useMemo(() => lessonSteps(lesson), [lesson]);
  const items = useMemo(() => new Map(data.items.map((i) => [i.id, i])), [data]);
  const rec: LessonRecord = settings.lessons?.[lesson.id] ?? { id: lesson.id, step: 0, startedAt: Date.now() };
  const step = Math.min(rec.step, steps.length - 1);
  const answers = rec.answers ?? {};
  const top = useRef<HTMLDivElement>(null);

  const save = (patch: Partial<LessonRecord>) =>
    onSettings((s) => {
      const cur = s.lessons?.[lesson.id] ?? { id: lesson.id, step: 0, startedAt: Date.now() };
      return { ...s, lessons: { ...(s.lessons ?? {}), [lesson.id]: { ...cur, ...patch } } };
    });
  const answer = (key: string, choice: number) => {
    if (answers[key] !== undefined) return;
    // merge into the latest saved answers, so two quick taps can't overwrite each other
    onSettings((s) => {
      const cur = s.lessons?.[lesson.id] ?? { id: lesson.id, step: 0, startedAt: Date.now() };
      if (cur.answers?.[key] !== undefined) return s;
      return { ...s, lessons: { ...(s.lessons ?? {}), [lesson.id]: { ...cur, answers: { ...(cur.answers ?? {}), [key]: choice } } } };
    });
  };
  const go = (n: number) => {
    save({ step: n });
    top.current?.scrollIntoView?.({ block: "start" });
  };

  // levels before this lesson: replay what happened before it started
  const before = useMemo(() => {
    const st = replay(
      events.filter((e) => e.at < rec.startedAt),
      bank,
    );
    const taught = taughtFacts({ lessons: Object.fromEntries(Object.entries(settings.lessons ?? {}).filter(([id]) => id !== lesson.id)) });
    return { st, taught };
  }, [events, bank, rec.startedAt, settings.lessons, lesson.id]);

  const s = steps[step]!;
  const need = gateKeys(s);
  const open = need.every((k) => answers[k] !== undefined);
  const last = step === steps.length - 1;
  const misses = events.filter((e) => !e.correct && lesson.facts.includes(bank.items.get(e.itemKey)?.factId ?? "")).length;

  const finish = () => {
    if (!rec?.doneAt) track("lesson_finished", { lesson: lesson.id });
    onSettings((st) => {
      const cur = st.lessons?.[lesson.id] ?? rec;
      return {
        ...st,
        lessons: { ...(st.lessons ?? {}), [lesson.id]: { ...cur, step: 0, doneAt: cur.doneAt ?? Date.now(), facts: lesson.facts } },
      };
    });
    onExit();
  };

  return (
    <div className="ls" ref={top}>
      <div className="ls__bar">
        <button className="ls__close" onClick={onExit} aria-label="Close lesson">
          <svg width="16" height="16" viewBox="0 0 16 16" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" aria-hidden="true">
            <path d="M4 4l8 8M12 4l-8 8" />
          </svg>
        </button>
        <div className="ls__dots" role="progressbar" aria-valuemin={1} aria-valuemax={steps.length} aria-valuenow={step + 1} aria-label="Lesson progress">
          {steps.map((_, i) => (
            <span key={i} className={i <= step ? "on" : ""} />
          ))}
        </div>
      </div>
      <p className="rl-overline ls__meta">
        {data.topicNames[lesson.topic]} · About {lessonMinutes(lesson)} minutes
      </p>

      <div className="ls__step" key={step}>
        <StepView
          step={s}
          lesson={lesson}
          data={data}
          items={items}
          answers={answers}
          answer={answer}
          onBank={onAnswer}
          misses={step === 0 ? misses : 0}
          before={before}
          bank={bank}
          events={events}
          settings={settings}
        />
      </div>

      <div className="ls__nav">
        {step > 0 && (
          <button className="rl-btn rl-btn--secondary" onClick={() => go(step - 1)}>
            Back
          </button>
        )}
        <button
          className="rl-btn rl-btn--primary ls__next"
          aria-disabled={!open}
          onClick={() => (open ? (last ? finish() : go(step + 1)) : undefined)}
        >
          {!open ? "Answer to continue" : last ? "Finish lesson" : step === 0 ? "Start" : "Next"}
        </button>
      </div>
    </div>
  );
}

function StepView({
  step,
  lesson,
  data,
  items,
  answers,
  answer,
  onBank,
  misses,
  before,
  bank,
  events,
  settings,
}: {
  step: Step;
  lesson: Lesson;
  data: ExportedBank;
  items: Map<string, DisplayItem>;
  answers: Record<string, number>;
  answer: (key: string, choice: number) => void;
  onBank: (item: DisplayItem, correct: boolean) => void;
  misses: number;
  before: { st: LearnerState; taught: Record<string, number> };
  bank: Bank;
  events: AnswerEvent[];
  settings: StudySettings;
}) {
  const src = (fs: string[]) => <Sources data={data} facts={fs} />;
  if (step.kind === "numbersQuiz") {
    const b = step.block;
    const opts = b.rows.map((r) => r.value);
    const keys = b.rows.map((_, k) => `b${step.i}n${k}`);
    const done = keys.filter((k) => answers[k] !== undefined);
    const ok = keys.filter((k, idx) => answers[k] === idx).length;
    return (
      <>
        <p className="rl-overline">From memory</p>
        <h2 className="ls__h2">Match each one</h2>
        {b.rows.map((r, k) => (
          <div key={k} className="ls-match">
            <p className="ls-match__q">{r.label}</p>
            <Choices
              id={keys[k]!}
              options={opts}
              answer={k}
              picked={answers[keys[k]!]}
              onPick={(c) => answer(keys[k]!, c)}
              chips
              right="Right."
              wrong={`Not quite: ${r.value}.`}
            />
          </div>
        ))}
        {done.length === keys.length && (
          <p className="ls__score">
            {ok === keys.length
              ? `All ${keys.length} from memory. That's the part most people get wrong.`
              : `${ok} of ${keys.length} from memory. The ones you missed come back in your reviews.`}
          </p>
        )}
      </>
    );
  }

  const b = step.block;
  const key = `b${step.i}`;
  switch (b.type) {
    case "story":
      return (
        <>
          {b.part && <p className="ls__part">{b.part}</p>}
          <h1 className="ls__h1">{b.title}</h1>
          {b.paragraphs.map((p, k) => (
            <p key={k} className="ls__p">
              {p}
            </p>
          ))}
          {misses > 0 && (
            <div className="ls-callout">
              <span className="ls-callout__dot" aria-hidden="true" />
              <p>
                <strong>
                  You&apos;ve missed questions on this {misses === 1 ? "once" : `${misses} times`}.
                </strong>{" "}
                This lesson goes straight at the parts that trip people up.
              </p>
            </div>
          )}
        </>
      );
    case "chat":
      return (
        <>
          {b.part && <p className="rl-overline">{b.part}</p>}
          {b.lines.map((l, k) => (
            <Bubble key={k} line={l} />
          ))}
          {b.ask && <PromptView id={key} p={b.ask} answers={answers} answer={answer} />}
        </>
      );
    case "predict":
      return (
        <>
          {b.part && <p className="rl-overline">{b.part}</p>}
          {b.title && <h2 className="ls__h2">{b.title}</h2>}
          <PromptView id={key} p={b} answers={answers} answer={answer} />
          {src(b.facts)}
        </>
      );
    case "rule":
      return (
        <>
          <p className="rl-overline">The rule</p>
          {b.big && <p className="ls__big">{b.big}</p>}
          {b.title && <h2 className="ls__h2">{b.title}</h2>}
          {b.paragraphs.map((p, k) => (
            <p key={k} className="ls__p">
              {p}
            </p>
          ))}
          {b.timeline && (
            <div className="ls-time">
              <div className="ls-time__labels">
                <span>{b.timeline.start}</span>
                <span>{b.timeline.mark}</span>
                <span>{b.timeline.end}</span>
              </div>
              <div className="ls-time__bar">
                <span style={{ width: `${b.timeline.fill * 100}%` }} />
              </div>
              <p className="ls-time__cap">{b.timeline.caption}</p>
            </div>
          )}
          {src(b.facts)}
        </>
      );
    case "tryit":
      return (
        <>
          <p className="rl-overline">Try it</p>
          <h2 className="ls__h2">{b.title}</h2>
          {b.widget === "grace-calendar" && <GraceCalendar params={b.params} />}
          {b.widget === "index-credit" && <IndexCredit params={b.params} />}
          {b.widget === "loss-protection" && <LossProtection params={b.params} />}
          {src(b.facts)}
        </>
      );
    case "traps":
      return <Traps item={items.get(b.item)!} traps={b.traps} />;
    case "cases":
      return (
        <>
          {b.part && <p className="rl-overline">{b.part}</p>}
          {b.cases.map((c, j) => (
            <div key={j} className="ls-case">
              <PromptView id={`${key}c${j}`} p={c} answers={answers} answer={answer} chips />
              {src(c.facts)}
            </div>
          ))}
        </>
      );
    case "numbers":
      return (
        <>
          {b.part && <p className="rl-overline">{b.part}</p>}
          <h2 className="ls__h2">{b.title}</h2>
          <p className="ls__muted">Study these. On the next step they disappear and you&apos;ll match them from memory.</p>
          <div className="ls-nums">
            {b.rows.map((r, k) => (
              <div key={k} className={`ls-nums__row ${k === 0 ? "ls-nums__row--lead" : ""}`}>
                <span className="ls-nums__v">{r.value}</span>
                <span>{r.label}</span>
              </div>
            ))}
          </div>
          {b.aid && <p className="ls__aid">{b.aid}</p>}
        </>
      );
    case "check": {
      const it = items.get(b.item)!;
      return (
        <>
          <p className="rl-overline">Exam-style question</p>
          <h2 className="ls__h2 ls__h2--q">{it.stem}</h2>
          <Choices
            id={key}
            options={it.options}
            answer={it.answer}
            picked={answers[key]}
            onPick={(c) => {
              if (answers[key] !== undefined) return;
              answer(key, c);
              onBank(it, c === it.answer);
            }}
            right={`Correct. ${it.explanation}`}
            wrong={`Not quite. The answer is ${"ABCD"[it.answer]}. ${it.explanation}`}
          />
          <p className="ls__fine">From the question bank. Your answer counts toward your progress.</p>
        </>
      );
    }
    case "wrapup":
      return <Wrapup b={b} lesson={lesson} data={data} before={before} bank={bank} events={events} settings={settings} />;
  }
}

function Wrapup({
  b,
  lesson,
  data,
  before,
  bank,
  events,
  settings,
}: {
  b: Extract<Block, { type: "wrapup" }>;
  lesson: Lesson;
  data: ExportedBank;
  before: { st: LearnerState; taught: Record<string, number> };
  bank: Bank;
  events: AnswerEvent[];
  settings: StudySettings;
}) {
  const now = Date.now();
  const after = useMemo(() => {
    const st = replay(events, bank);
    const taught = { ...taughtFacts(settings) };
    for (const f of lesson.facts) if (taught[f] === undefined) taught[f] = now;
    return { st, taught };
  }, [events, bank, settings, lesson.facts]); // eslint-disable-line react-hooks/exhaustive-deps
  const chapter = lesson.topic.split(".")[0]!;
  const ring0 = chapterRings(before.st, bank, before.taught, now).find((r) => r.code === chapter);
  const ring1 = chapterRings(after.st, bank, after.taught, now).find((r) => r.code === chapter);
  const rows = lesson.facts
    .filter((f) => bank.factTopic.has(f))
    .map((f) => ({
      f,
      text: data.facts[f]?.statement ?? f,
      a: mastery(before.st, f, before.taught, now),
      z: mastery(after.st, f, after.taught, now),
    }));
  const pct = (x?: number) => `${Math.round((x ?? 0) * 100)}%`;
  return (
    <>
      {b.story && <Bubble line={b.story} />}
      <div className="ls-client">
        <p className="rl-overline">What you&apos;d tell a client</p>
        <p>&ldquo;{b.client}&rdquo;</p>
      </div>
      <div className="ls-gain">
        <p className="ls-gain__title">Added to your reviews</p>
        {rows.map((r) => (
          <div key={r.f} className="ls-gain__row">
            <span className="ls-gain__fact">{r.text}</span>
            <span className="ls-gain__lv">
              <span className="ls-gain__from">{MASTERY_LABEL[r.a as Mastery]}</span> → <strong>{MASTERY_LABEL[r.z as Mastery]}</strong>
            </span>
          </div>
        ))}
        {ring1 && (
          <div className="ls-gain__ring">
            <div className="ls-gain__ringhead">
              <span>
                Chapter {chapter} ring
              </span>
              <span>
                {pct(ring0?.fill)} → {pct(ring1.fill)}
              </span>
            </div>
            <div className="ls-gain__bar">
              <span style={{ width: pct(ring0?.fill) }} />
              <span className="ls-gain__grow" style={{ width: pct(Math.max(0, ring1.fill - (ring0?.fill ?? 0))) }} />
            </div>
          </div>
        )}
      </div>
    </>
  );
}

/* ------------------------------------------------------------------ pieces */

/** one "Where this comes from" box per step, listing every source the step relies on */
function Sources({ data, facts }: { data: ExportedBank; facts: string[] }) {
  const fs = [...new Set(facts)].map((id) => data.facts[id]).filter((f): f is NonNullable<typeof f> => !!f);
  if (!fs.length) return null;
  return (
    <details className="ls-src">
      <summary>Where this comes from{fs.length > 1 ? ` (${fs.length} sources)` : ""}</summary>
      {fs.map((f, k) => (
        <div key={k} className="ls-src__item">
          <p className="ls-src__q">&ldquo;{f.quote}&rdquo;</p>
          <p className="ls-src__c">{f.citation}</p>
        </div>
      ))}
    </details>
  );
}

function Bubble({ line }: { line: ChatLine }) {
  return (
    <div className={`ls-bub ${line.me ? "ls-bub--me" : ""}`}>
      <span className="ls-bub__who">{line.who}</span>
      <p className="ls-bub__text">{line.text}</p>
    </div>
  );
}

function PromptView({
  id,
  p,
  answers,
  answer,
  chips,
}: {
  id: string;
  p: Prompt;
  answers: Record<string, number>;
  answer: (key: string, c: number) => void;
  chips?: boolean;
}) {
  return (
    <>
      {(p.setup ?? []).map((t, k) => (
        <p key={k} className="ls__p">
          {t}
        </p>
      ))}
      <p className="ls__ask">{p.question}</p>
      <Choices id={id} options={p.options} answer={p.answer} picked={answers[id]} onPick={(c) => answer(id, c)} right={p.right} wrong={p.wrong} chips={chips} />
    </>
  );
}

function Choices({
  id,
  options,
  answer,
  picked,
  onPick,
  right,
  wrong,
  chips,
}: {
  id: string;
  options: string[];
  answer: number;
  picked?: number;
  onPick: (c: number) => void;
  right: string;
  wrong: string;
  chips?: boolean;
}) {
  const done = picked !== undefined;
  return (
    <div className="ls-ch">
      <div className={chips ? "ls-chips" : "ls-opts"} role="group" aria-labelledby={undefined} data-q={id}>
        {options.map((o, i) => {
          const ok = done && i === answer;
          const bad = done && i === picked && i !== answer;
          const cls = `${chips ? "ls-chip" : "rl-option"} ${ok ? (chips ? "ls-chip--ok" : "rl-option--correct") : ""} ${bad ? (chips ? "ls-chip--bad" : "rl-option--wrong") : ""}`;
          return (
            <button key={i} className={cls} aria-pressed={picked === i} disabled={done && !ok && !bad} onClick={() => !done && onPick(i)}>
              {!chips && <span className="rl-option__key">{ok ? "✓" : bad ? "✕" : "ABCD"[i]}</span>}
              <span>{o}</span>
            </button>
          );
        })}
      </div>
      {done && (
        <p className={`ls-fb ${picked === answer ? "ls-fb--ok" : "ls-fb--bad"}`} role="status">
          {picked === answer ? right : wrong}
        </p>
      )}
    </div>
  );
}

function Traps({ item, traps }: { item: DisplayItem; traps: { option: number; tag?: string; why: string }[] }) {
  const [i, setI] = useState(0);
  const [flipped, setFlipped] = useState<Record<number, boolean>>({});
  const x0 = useRef(0);
  const t = traps[i]!;
  const move = (d: number) => setI((i + d + traps.length) % traps.length);
  return (
    <>
      <p className="rl-overline">How the exam tries to trick you</p>
      <h2 className="ls__h2">Wrong answers people pick</h2>
      <p className="ls__muted">From the real question. Swipe or use the arrows.</p>
      <div
        className="ls-trap"
        key={i}
        onTouchStart={(e) => (x0.current = e.touches[0]!.clientX)}
        onTouchEnd={(e) => {
          const dx = e.changedTouches[0]!.clientX - x0.current;
          if (Math.abs(dx) > 40) move(dx < 0 ? 1 : -1);
        }}
      >
        <div className="ls-trap__top">
          <span className="rl-overline">
            Wrong answer {i + 1} of {traps.length}
          </span>
          {t.tag && <span className="ls-trap__tag">{t.tag}</span>}
        </div>
        <p className="ls-trap__ans">&ldquo;{item.options[t.option]}&rdquo;</p>
        {flipped[i] ? (
          <div className="ls-trap__why">
            <span aria-hidden="true">✕</span>
            <p>{t.why}</p>
          </div>
        ) : (
          <button className="ls-trap__flip" onClick={() => setFlipped({ ...flipped, [i]: true })}>
            Why is this wrong? Tap to see
          </button>
        )}
      </div>
      <div className="ls-trap__nav">
        <button className="ls-round" onClick={() => move(-1)} aria-label="Previous card">
          ‹
        </button>
        <div className="ls-trap__dots" aria-hidden="true">
          {traps.map((_, k) => (
            <span key={k} className={k === i ? "on" : ""} />
          ))}
        </div>
        <button className="ls-round" onClick={() => move(1)} aria-label="Next card">
          ›
        </button>
      </div>
    </>
  );
}

const money = (n: number) => `$${n.toLocaleString("en-US")}`;

function GraceCalendar({ params }: { params: Record<string, number | string> }) {
  const benefit = Number(params.benefit ?? 250000);
  const [premium, setPremium] = useState(Number(params.premium ?? 1800));
  const [day, setDay] = useState(Number(params.deathDay ?? 20));
  const cells: ReactNode[] = [];
  for (let i = 1; i <= 35; i++) {
    const apr = i > 31;
    const n = apr ? i - 31 : i;
    cells.push(
      <button
        key={i}
        className={`ls-cal__d ${i === 1 ? "due" : ""} ${apr ? "after" : "grace"} ${i === day ? "sel" : ""}`}
        aria-label={`${apr ? "April" : "March"} ${n}`}
        aria-pressed={i === day}
        onClick={() => setDay(i)}
      >
        {n}
      </button>,
    );
  }
  const inGrace = day <= 31;
  return (
    <>
      <div className="ls-cal">
        <div className="ls-cal__head">
          <strong>March</strong>
          <span>Tap the day of death</span>
        </div>
        <div className="ls-cal__grid">
          {"MTWTFSS".split("").map((d, k) => (
            <span key={k} className="ls-cal__wd">
              {d}
            </span>
          ))}
          {cells}
        </div>
        <div className="ls-cal__key">
          <span>
            <i className="grace" /> Grace period
          </span>
          <span>
            <i className="due" /> Premium due
          </span>
          <span>
            <i className="sel" /> Your pick
          </span>
        </div>
      </div>
      <div className="ls-slider">
        <label htmlFor="ls-prem">Annual premium</label>
        <strong>{money(premium)}</strong>
        <input id="ls-prem" type="range" min={600} max={6000} step={100} value={premium} onChange={(e) => setPremium(Number(e.target.value))} />
      </div>
      <div className={`ls-res ${inGrace ? "" : "ls-res--off"}`} aria-live="polite">
        <p className="rl-overline">{inGrace ? "The beneficiary receives" : "Grace period over"}</p>
        <p className="ls-res__big">{inGrace ? money(benefit - premium) : `April ${day - 31}`}</p>
        <p className="ls-res__line">
          {inGrace
            ? `${money(benefit)} minus the ${money(premium)} unpaid premium. ${day === 1 ? "March 1 is the due date itself." : `March ${day} is day ${day - 1} of the 30-day grace period.`}`
            : "The grace period ended. What happens after it is its own lesson: lapse, nonforfeiture and reinstatement."}
        </p>
      </div>
    </>
  );
}

/* Index crediting: each mode uses only a formula stated in the sources. Participation then spread
   (in that order) is the one stated combination; caps are shown on their own. Ranges keep every
   result at or above zero, so the widget never shows a combination the sources don't describe. */
export type CreditMode = "participation" | "cap" | "spread" | "combined";
export function credited(mode: CreditMode, gain: number, participation: number, cap: number, spread: number): number {
  const r = (x: number) => Math.round(x * 100) / 100;
  if (mode === "participation") return r((gain * participation) / 100);
  if (mode === "cap") return r(Math.min(gain, cap));
  if (mode === "spread") return r(Math.max(0, gain - spread));
  return r(Math.max(0, (gain * participation) / 100 - spread));
}

const pctTxt = (x: number) => `${Number.isInteger(x) ? x : x.toFixed(x * 10 === Math.round(x * 10) ? 1 : 2)}%`;

function Slider({ id, label, value, min, max, step, onChange }: { id: string; label: string; value: number; min: number; max: number; step: number; onChange: (v: number) => void }) {
  return (
    <div className="ls-slider">
      <label htmlFor={id}>{label}</label>
      <strong>{pctTxt(value)}</strong>
      <input id={id} type="range" min={min} max={max} step={step} value={value} onChange={(e) => onChange(Number(e.target.value))} />
    </div>
  );
}

function IndexCredit({ params }: { params: Record<string, number | string> }) {
  const [mode, setMode] = useState<CreditMode>("participation");
  const [gain, setGain] = useState(Number(params.gain ?? 10));
  const [part, setPart] = useState(Number(params.participation ?? 75));
  const [cap, setCap] = useState(Number(params.cap ?? 6));
  const [spread, setSpread] = useState(Number(params.spread ?? 3));
  const c = credited(mode, gain, part, cap, spread);
  const how =
    mode === "participation"
      ? `${pctTxt(gain)} gain times ${pctTxt(part)} participation`
      : mode === "cap"
        ? gain > cap
          ? `The gain is above the ${pctTxt(cap)} cap, so the cap is what's credited`
          : `The gain is under the ${pctTxt(cap)} cap, so all of it is credited`
        : mode === "spread"
          ? `${pctTxt(gain)} gain minus the ${pctTxt(spread)} spread`
          : `${pctTxt(gain)} times ${pctTxt(part)} is ${pctTxt(credited("participation", gain, part, cap, spread))}, then minus the ${pctTxt(spread)} spread`;
  const tabs: [CreditMode, string][] = [
    ["participation", "Participation"],
    ["cap", "Cap"],
    ["spread", "Spread"],
    ["combined", "Participation + spread"],
  ];
  return (
    <>
      <div className="ls-tabs" role="tablist" aria-label="Crediting feature">
        {tabs.map(([m, t]) => (
          <button key={m} role="tab" aria-selected={mode === m} className={mode === m ? "on" : ""} onClick={() => setMode(m)}>
            {t}
          </button>
        ))}
      </div>
      <Slider id="ic-gain" label="Index gain this period" value={gain} min={6} max={20} step={0.5} onChange={setGain} />
      {(mode === "participation" || mode === "combined") && <Slider id="ic-part" label="Participation rate" value={part} min={50} max={100} step={5} onChange={setPart} />}
      {mode === "cap" && <Slider id="ic-cap" label="Rate cap" value={cap} min={2} max={15} step={0.5} onChange={setCap} />}
      {(mode === "spread" || mode === "combined") && <Slider id="ic-spread" label="Spread" value={spread} min={0} max={3} step={0.5} onChange={setSpread} />}
      <div className="ls-res" aria-live="polite">
        <p className="rl-overline">Credited</p>
        <p className="ls-res__big">{pctTxt(c)}</p>
        <p className="ls-res__line">{how}.</p>
      </div>
    </>
  );
}

/* Floor vs. buffer for the same index loss. Buffer: the insurer absorbs the first B%, you lose the rest.
   Floor: your loss stops at F%. */
export function lossWith(kind: "buffer" | "floor", indexLoss: number, level: number): number {
  return kind === "buffer" ? Math.max(0, indexLoss - level) : Math.min(indexLoss, level);
}

function LossProtection({ params }: { params: Record<string, number | string> }) {
  const [loss, setLoss] = useState(Number(params.loss ?? 25));
  const [buffer, setBuffer] = useState(Number(params.buffer ?? 10));
  const [floor, setFloor] = useState(Number(params.floor ?? 10));
  const b = lossWith("buffer", loss, buffer);
  const f = lossWith("floor", loss, floor);
  return (
    <>
      <Slider id="lp-loss" label="Index falls by" value={loss} min={0} max={40} step={1} onChange={setLoss} />
      <div className="ls-pair">
        <div className="ls-pair__col">
          <Slider id="lp-buffer" label="Buffer" value={buffer} min={5} max={20} step={1} onChange={setBuffer} />
          <div className="ls-res ls-res--sm" aria-live="polite">
            <p className="rl-overline">With a buffer you lose</p>
            <p className="ls-res__big">{pctTxt(b)}</p>
            <p className="ls-res__line">{b === 0 ? `The buffer absorbs the whole ${pctTxt(loss)}.` : `The buffer absorbs the first ${pctTxt(buffer)}.`}</p>
          </div>
        </div>
        <div className="ls-pair__col">
          <Slider id="lp-floor" label="Floor" value={floor} min={5} max={20} step={1} onChange={setFloor} />
          <div className="ls-res ls-res--sm ls-res--alt" aria-live="polite">
            <p className="rl-overline">With a floor you lose</p>
            <p className="ls-res__big">{pctTxt(f)}</p>
            <p className="ls-res__line">{loss > floor ? `Your loss stops at ${pctTxt(floor)}.` : `Under the ${pctTxt(floor)} floor, you take the whole loss.`}</p>
          </div>
        </div>
      </div>
      <p className="ls__muted">{b < f ? "This drop, the buffer protects more." : b > f ? "This drop, the floor protects more." : "This drop, they come out even."}</p>
    </>
  );
}
